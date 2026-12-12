#!/usr/bin/env python3
"""GPU2SYS1 harness: live re-extract token counts asserts GPU2SYS1-AUDIT (actuals).
Stdlib only, nice -n 10, <=30s/run. Scratch tmp/phase-gpu2sys1/ self-cleaned (all paths).
Seed: --seed flips qcvss7150.mbn sha prefix in a tmp copy of GPU2SYS1-AUDIT.md -> FAIL rc1 (expected)."""
import hashlib, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "GPU2SYS1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-gpu2sys1"
DXKM = ROOT / "vendor" / "drivers" / "Drivers" / "Graphics" / "DXKM"
PILINF = ROOT / "vendor/drivers/Extensions/HexagonLoader/qcpilEXT7150.inf"
BINS = {
    "qcdxkm7150.sys": (2875504, "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"),
    "qcvss7150.mbn": (1159200, "da69392bbbb13acb6bb1cf339a449a04f23341cbdf841b3c681ee00adebcaf1d"),
    "qcdxkmsuc7150.mbn": (14272, "7f0744e28c89aaaa27d02c5314ceb7555d080cdc5a3a1e9183f62285a4734771"),
}
# token -> (ascii_exact, utf16le_exact) actuals from census
SYS_TOKENS = {
    "qcvss": (0, 13), "7150": (0, 0), "715": (0, 0), ".mbn": (1, 18),
    "Gmu": (20, 0), "VedPil": (14, 0), "PIL": (9, 0), "TZ": (38, 0),
    "trustzone": (0, 0), "GFXSUC": (0, 0), ".bin": (0, 1), "\\\\": (2, 0),
    "qcvss7150.mbn": (0, 0), "qcdxkmsuc7150.mbn": (0, 0), "7180": (4, 4),
}
QCVSS_TOKENS = {
    "qcvss": (0, 0), "7150": (0, 0), ".mbn": (0, 0), "Gmu": (0, 0),
    "VedPil": (0, 0), "PIL": (0, 0), "TZ": (8, 0), "trustzone": (0, 0),
    "GFXSUC": (0, 0), ".bin": (0, 0), "\\\\": (20, 1),
}
SUC_TOKENS = {
    "qcvss": (0, 0), "7150": (0, 0), ".mbn": (0, 0), "Gmu": (0, 0),
    "VedPil": (0, 0), "PIL": (0, 0), "TZ": (3, 0), "trustzone": (0, 0),
    "GFXSUC": (0, 0), ".bin": (0, 0), "\\\\": (0, 0),
}
FAILURES = []

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()

def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond:
        FAILURES.append(label)
    return cond

def cleanup():
    shutil.rmtree(SCRATCH, ignore_errors=True)

def audit_tokens_ok(text):
    toks = ["GPU2SYS-NO-FILENAME", "VedPilLoadAndReset", "IOCTL_PIL_TZ_LOAD_IMAGE",
            "Chipfamily not supported", "sampleap.mbn", "qcvss8974.mbn",
            "qcdxkmsuc8280.mbn", "SubsystemLoad\\GFXSUC",
            "ServiceBinary = %13%\\qcdxkm7150.sys"]
    toks += [v[1] for v in BINS.values()]
    return [t for t in toks if t not in text]

def dec(p):
    raw = p.read_bytes()
    return raw.decode("utf-16", errors="ignore") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else raw.decode("utf-8", errors="ignore")

def strings_ascii(data):
    out, cur, start = [], [], 0
    for i, b in enumerate(data):
        if 32 <= b < 127:
            if not cur: start = i
            cur.append(chr(b))
        else:
            if len(cur) >= 4: out.append((start, "".join(cur)))
            cur = []
    if len(cur) >= 4: out.append((start, "".join(cur)))
    return out

def strings_u16(data):
    out, cur, start = [], [], 0
    for i in range(0, len(data) - 1, 2):
        b, b2 = data[i], data[i + 1]
        if 32 <= b < 127 and b2 == 0:
            if not cur: start = i
            cur.append(chr(b))
        else:
            if len(cur) >= 4: out.append((start, "".join(cur)))
            cur = []
    if len(cur) >= 4: out.append((start, "".join(cur)))
    return out

def token_check(data, table, name):
    ok, bad = True, []
    for tok, (wa, wu) in table.items():
        ga, gu = data.count(tok.encode()), data.count(tok.encode("utf-16le"))
        if (ga, gu) != (wa, wu):
            ok = False; bad.append(f"{tok!r} got {(ga,gu)} want {(wa,wu)}")
    check(ok, f"{name} token counts exact (bad={bad})")

def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "GPU2SYS1-AUDIT-seedbad.md"
            text = AUDIT.read_text(errors="ignore").replace(BINS["qcvss7150.mbn"][1][:8], "00000000")
            flipped.write_text(text)
            miss = audit_tokens_ok(flipped.read_text(errors="ignore"))
            detected = bool(miss)
            print(f"SEED FLIP {BINS['qcvss7150.mbn'][1][:8]}->00000000 in tmp copy: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if detected else "PASS (UNEXPECTED, flip missed)"))
            return 1 if detected else 0

        datas = {}
        for nm, (sz, want) in BINS.items():
            p = DXKM / nm
            check(p.is_file() and p.stat().st_size == sz and sha(p) == want,
                  f"staged {nm} size={sz} sha256={want[:12]}")
            datas[nm] = p.read_bytes() if p.is_file() else b""

        # filename walk: no other qcvss/GMU-named staged binary
        vd = ROOT / "vendor" / "drivers"
        qcvss_files = sorted(p.name for p in vd.rglob("*qcvss*") if p.is_file())
        gmu_files = sorted(p.name for p in vd.rglob("*[Gg][Mm][Uu]*") if p.is_file())
        check(qcvss_files == ["qcvss7150.mbn"] and gmu_files == [],
              f"filename walk qcvss={qcvss_files} gmu={gmu_files}")

        token_check(datas["qcdxkm7150.sys"], SYS_TOKENS, "qcdxkm7150.sys")
        token_check(datas["qcvss7150.mbn"], QCVSS_TOKENS, "qcvss7150.mbn")
        token_check(datas["qcdxkmsuc7150.mbn"], SUC_TOKENS, "qcdxkmsuc7150.mbn")
        check(datas["qcdxkm7150.sys"].lower().count(b"trustzone") == 0
              and datas["qcdxkm7150.sys"].lower().count(b"gfxsuc") == 0
              and datas["qcdxkm7150.sys"].lower().count(b"ioctl_pil") == 7,
              "sys ci: trustzone=0 GFXSUC=0 IOCTL_PIL=7")

        # strings: tables, formats, load-path tokens
        raw = datas["qcdxkm7150.sys"]
        A, U = strings_ascii(raw), strings_u16(raw)
        u_mbn = [s for _, s in U if ".mbn" in s]
        check(sorted(s for s in u_mbn if s.startswith("qcvss")) == sorted(
            ["qcvss8974.mbn","qcvss8626.mbn","qcvss8916.mbn","qcvss8994.mbn","qcvss8909.mbn",
             "qcvss8996.mbn","qcvss8952.mbn","qcvss8953.mbn","qcvss8998.mbn","qcvss850.mbn",
             "qcvss8180.mbn","qcvss7180.mbn","qcvss8280.mbn"]) and len(u_mbn) == 18,
            f"utf16 .mbn strings=18 qcvss-table x13 (got {len(u_mbn)})")
        check(sorted(s for s in u_mbn if s.startswith("qcdxkmsuc")) ==
              ["qcdxkmsuc7180.mbn","qcdxkmsuc8180.mbn","qcdxkmsuc8280.mbn","qcdxkmsuc850.mbn"],
            "utf16 qcdxkmsuc-table x4, no 7150")
        check(b"sampleap.mbn" in raw and "C:\\Data\\Test\\bin\\sampleap.mbn".encode("utf-16le") in raw
              and [o for o, s in A if s == "sampleap.mbn"] == [0x2a66b0],
              "sampleap.mbn ascii @0x2a66b0 + utf16 path")
        check(not [s for _, s in A + U if "%s" in s and ".mbn" in s]
              and not [s for _, s in A + U if "%s.mbn" in s or "qcvss%s" in s or "%d.mbn" in s],
              "no %s+.mbn / construction format string")
        check(sum(1 for _, s in A if "%s" in s) == 32
              and "\\??\\C:\\Windows\\%s" in [s for _, s in A]
              and "\\SystemRoot\\%s" in [s for _, s in A]
              and "\\??\\C:\\Data\\test\\%s" in [s for _, s in A],
              "generic %s path formats present x32 ascii, 0 utf16 %s")
        check(not [s for _, s in U if "%s" in s], "0 utf16le %s strings")
        check(any(s == "Calling IOCTL_PIL_TZ_LOAD_IMAGE" for _, s in A)
              and any(s == "FATAL:Chipfamily not supported" for _, s in A)
              and any(s == "FATAL:Failed to open Venus image file" for _, s in A)
              and any(s == "GmuPwrStart" for _, s in A),
              "PIL-TZ load + Chipfamily + GmuPwrStart strings present")
        check(not [s for _, s in A + U if "7150" in s or s in ("qcvss", "qcdxkmsuc")],
              "no 7150 string, no bare qcvss/qcdxkmsuc fragment string")

        # INF live tokens
        inf = dec(DXKM / "qcdx7150.inf"); inf_lines = inf.splitlines()
        check(inf.count("qcvss7150.mbn") == 2 and inf.count("qcdxkmsuc7150.mbn") == 2
              and inf_lines[59].strip() == "qcvss7150.mbn              = 0,,"
              and inf_lines[60].strip() == "qcdxkmsuc7150.mbn          = 0,,"
              and inf_lines[261].strip() == "ServiceBinary = %13%\\qcdxkm7150.sys"
              and inf_lines[28].strip() == "QCDX.Files.NTarm_13   = 13"
              and "0x00004000" in inf_lines[309] and "qcvss7150.mbn" in inf_lines[309]
              and "qcdxkmsuc7150.mbn" in inf_lines[310],
              "qcdx7150.inf :60/:61 :262 :29 :310/:311 CopyFiles+ServiceBinary")
        check(inf.count("AddService = QCDX") == 5 and inf.count("CopyFiles") >= 5,
              f"qcdx7150.inf AddService x5 (CopyFiles lines {inf.count('CopyFiles')})")
        pil = dec(PILINF)
        check("SubsystemLoad\\GFXSUC, MemoryAlignment, %REG_DWORD%, 0x00001000" in pil
              and "SubsystemLoad\\GFXSUC, MemoryReservation, %REG_DWORD%, 0x00005000" in pil,
              "qcpilEXT7150.inf GFXSUC :47/:57")

        audit = AUDIT.read_text(errors="ignore") if AUDIT.is_file() else ""
        miss = audit_tokens_ok(audit)
        check(not miss, f"GPU2SYS1-AUDIT.md tokens present (missing={miss})")

        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)")
            return 1
        print("HARNESS_PASS")
        return 0
    finally:
        cleanup()

if __name__ == "__main__":
    sys.exit(main())
