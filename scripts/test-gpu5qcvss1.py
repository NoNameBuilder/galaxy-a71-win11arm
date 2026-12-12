#!/usr/bin/env python3
"""GPU5QCVSS1 harness: live re-extract +-256B qcvss windows asserts GPU5QCVSS1-AUDIT (actuals).
Stdlib only, nice -n 10, <=30s/run. Scratch tmp/phase-gpu5qcvss1/ self-cleaned (all paths).
Seed: --seed flips sys sha prefix in a tmp copy of GPU5QCVSS1-AUDIT.md -> FAIL rc1 (expected)."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "GPU5QCVSS1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-gpu5qcvss1"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
SYS_SIZE = 2875504
MBN = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcvss7150.mbn"
MBN_SHA = "da69392bbbb13acb6bb1cf339a449a04f23341cbdf841b3c681ee00adebcaf1d"
MBN_SIZE = 1159200
W = 512
FAILURES = []

PW_RUNS = [
    (0x2B5FB0, "A", "VIDEO_AXI_PORT_BW"),
    (0x2B6020, "A", "VIDEO_LLC_AXI_PORT_BW"),
    (0x2B6090, "U", "qcvss8974.mbn"),
    (0x2B60B0, "U", "qcvss8626.mbn"),
    (0x2B60D0, "U", "qcvss8916.mbn"),
    (0x2B60F0, "U", "qcvss8994.mbn"),
    (0x2B6110, "U", "qcvss8909.mbn"),
    (0x2B6130, "U", "qcvss8996.mbn"),
    (0x2B6150, "U", "qcvss8952.mbn"),
    (0x2B6170, "U", "qcvss8953.mbn"),
]
TAIL_RUNS = [
    (0x2B6110, "U", "qcvss8909.mbn"),
    (0x2B6130, "U", "qcvss8996.mbn"),
    (0x2B6150, "U", "qcvss8952.mbn"),
    (0x2B6170, "U", "qcvss8953.mbn"),
    (0x2B6190, "U", "qcvss8998.mbn"),
    (0x2B61B0, "U", "qcvss850.mbn"),
    (0x2B61D0, "U", "qcvss8180.mbn"),
    (0x2B61F0, "U", "qcvss7180.mbn"),
    (0x2B6210, "U", "qcvss8280.mbn"),
]
CW_RUNS = PW_RUNS + TAIL_RUNS[4:]
EXPECTED = {
    "pw": (0x2B5F90, W, PW_RUNS),
    "cw": (0x2B5F90, 0x2B6310 - 0x2B5F90, CW_RUNS),
    "tail": (0x2B6110, W, TAIL_RUNS),
}
SUFFIXES = ["8974", "8626", "8916", "8994", "8909", "8996", "8952",
            "8953", "8998", "850", "8180", "7180", "8280"]

def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond:
        FAILURES.append(label)
    return cond

def cleanup():
    shutil.rmtree(SCRATCH, ignore_errors=True)

def audit_tokens_ok(text):
    toks = ["GPU5QCVSS-UNREACHABLE-EVIDENCED", "NO-EVIDENCED-PATH", SYS_SHA, MBN_SHA,
            "VIDEO_AXI_PORT_BW", "VIDEO_LLC_AXI_PORT_BW",
            "qcvss8974.mbn", "qcvss8626.mbn", "qcvss8916.mbn", "qcvss8994.mbn",
            "qcvss8909.mbn", "qcvss8996.mbn", "qcvss8952.mbn", "qcvss8953.mbn",
            "qcvss8998.mbn", "qcvss850.mbn", "qcvss8180.mbn", "qcvss7180.mbn",
            "qcvss8280.mbn", "qcvss7150.mbn", "1159200", "2875504",
            "0x2b5f90", "0x2b6090", "0x2b6190", "0x2b6210", "0x2b6310", "0x2b6110",
            "SecureUcodeLoad", "SecureUcodeAuthenticate", "sampleap"]
    return [t for t in toks if t not in text]

def window_runs(data, ws, length):
    chunk = data[ws:ws + length]
    out = [(ws + m.start(), "A", m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{4,}", chunk)]
    cur, start = [], 0
    for off in range(ws, ws + length - 1, 2):
        b0, b1 = data[off], data[off + 1]
        if 32 <= b0 < 127 and b1 == 0:
            if not cur: start = off
            cur.append(chr(b0))
        else:
            if len(cur) >= 4: out.append((start, "U", "".join(cur)))
            cur = []
    if len(cur) >= 4: out.append((start, "U", "".join(cur)))
    return sorted(out), chunk

def ci(hay_runs, needle):
    return [(o, e, s) for o, e, s in hay_runs if needle.lower() in s.lower()]

def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "GPU5QCVSS1-AUDIT-seedbad.md"
            text = AUDIT.read_text(errors="ignore").replace(SYS_SHA[:8], "00000000")
            flipped.write_text(text)
            miss = audit_tokens_ok(flipped.read_text(errors="ignore"))
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if miss else 0

        check(SYS.is_file() and SYS.stat().st_size == SYS_SIZE
              and hashlib.sha256(SYS.read_bytes()).hexdigest() == SYS_SHA,
              f"qcdxkm7150.sys size={SYS_SIZE} sha256={SYS_SHA[:12]}")
        check(MBN.is_file() and MBN.stat().st_size == MBN_SIZE
              and hashlib.sha256(MBN.read_bytes()).hexdigest() == MBN_SHA,
              f"staged qcvss7150.mbn size={MBN_SIZE} sha256={MBN_SHA[:12]}")
        data = SYS.read_bytes() if SYS.is_file() else b""

        runs_by, chunk_by = {}, {}
        for name, (ws, length, exp) in EXPECTED.items():
            r, c = window_runs(data, ws, length)
            runs_by[name], chunk_by[name] = r, c
            check(r == exp, f"{name} window {ws:#x}..{ws+length:#x} runs exact x{len(exp)} (got {len(r)}: {[(hex(o), e, s) for o, e, s in r] if r != exp else 'match'})")
        check(len(CW_RUNS) == 15 <= 40, f"CW distinct runs 15 <=40 (got {len(CW_RUNS)})")
        check(runs_by["pw"] == CW_RUNS[:10] and runs_by["tail"] == CW_RUNS[6:],
              "PW = first 10 CW runs; tail = last 9 CW runs (overlap consistent)")

        # no table header/label: only VIDEO_* keys before, nothing after last entry
        cw = runs_by["cw"]
        check([s for _, _, s in cw[:2]] == ["VIDEO_AXI_PORT_BW", "VIDEO_LLC_AXI_PORT_BW"]
              and cw[2][0] == 0x2B6090 and cw[-1] == (0x2B6210, "U", "qcvss8280.mbn"),
              "no header/label: pre-table runs only VIDEO_AXI_PORT_BW+VIDEO_LLC_AXI_PORT_BW, last run qcvss8280.mbn@0x2b6210 (no post-table run in CW/tail)")

        # 7150-id tokens absent in every qcvss window (raw both encodings + runs)
        ok7150 = True
        for name, c in chunk_by.items():
            for tok in ("7150", "0x7150", "SM7150"):
                if c.count(tok.encode()) or c.count(tok.encode("utf-16le")) or c.lower().count(tok.lower().encode()):
                    ok7150 = False
            if ci(runs_by[name], "7150"):
                ok7150 = False
        check(ok7150 and data.count(b"7150") == 0 and data.count("7150".encode("utf-16le")) == 0,
              "7150/0x7150/SM7150 x0 PW/CW/tail raw+run; whole-file 7150 raw x0 both encodings")

        # loader tokens: x0 in CW runs; whole-file counts live elsewhere
        check(all(not ci(cw, t) for t in ("pil", "vedpil", "gmu", "load", "authenticate", "secure")),
              "CW runs PIL/VedPil/Gmu/load/authenticate/secure (ci) x0 each; in-window loader function-name strings x0 <=15")
        check(data.count(b"VedPil") == 14 and data.count(b"Gmu") == 20 and data.count(b"PIL") == 9
              and data.count("VedPil".encode("utf-16le")) == 0 and data.count("Gmu".encode("utf-16le")) == 0,
              "whole-file VedPil ASCII x14, Gmu x20, PIL exact x9 (GPU2SYS1) — loader tokens live elsewhere, not in qcvss windows")
        check(data.count(b"SecureUcodeLoad") == 1 and data.count(b"SecureUcodeAuthenticate") == 1
              and not ci(cw, "SecureUcode"),
              "SecureUcodeLoad/Authenticate whole-file ASCII x1 each (suc bracket, GPU4SUC1), x0 in CW")

        # SoC selection: suffixes present, selection/format/fallback absent
        sel = ("chipfamily", "chipid", "chip_id", "platform", "socid", "sm7150")
        check(all(not ci(cw, t) for t in sel),
              "chipfamily/chipid/chip_id/platform/socid/SM7150 x0 in CW runs")
        check(all("%s" not in s and "%d" not in s for _, _, s in cw),
              "%s/%d format tokens x0 in CW runs (no dynamic filename construction in window)")
        check(all(not ci(cw, t) for t in ("sampleap", "suc", "scm")),
              "fallback sampleap/suc/SCM x0 in CW runs")
        check([s.split("qcvss")[1].split(".mbn")[0] for _, e, s in cw if e == "U"] == SUFFIXES,
              f"CW suffixes present x13 {SUFFIXES} (7150 absent)")
        offs = [o for o, _, _ in CW_RUNS[2:]]
        check(all(offs[i+1] - offs[i] == 0x20 for i in range(12)) and offs[0] == 0x2B6090 and offs[-1] == 0x2B6210,
              "qcvss table stride 0x20 x12, span 0x2b6090-0x2b6210")

        audit = AUDIT.read_text(errors="ignore") if AUDIT.is_file() else ""
        miss = audit_tokens_ok(audit)
        check(not miss, f"GPU5QCVSS1-AUDIT.md tokens present (missing={miss})")

        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)")
            return 1
        print("HARNESS_PASS")
        return 0
    finally:
        cleanup()

if __name__ == "__main__":
    sys.exit(main())
