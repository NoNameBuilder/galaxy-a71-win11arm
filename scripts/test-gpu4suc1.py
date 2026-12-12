#!/usr/bin/env python3
"""GPU4SUC1 harness: live re-extract +-256B windows asserts GPU4SUC1-AUDIT (actuals).
Stdlib only, nice -n 10, <=30s/run. Scratch tmp/phase-gpu4suc1/ self-cleaned (all paths).
Seed: --seed flips sys sha prefix in a tmp copy of GPU4SUC1-AUDIT.md -> FAIL rc1 (expected)."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "GPU4SUC1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-gpu4suc1"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
SYS_SIZE = 2875504
W = 512
FAILURES = []

EXPECTED = {
    "suc": (0x2A3D28, [
        (0x2A3D28, "A", "EnableFallbackToDisableSecureMode"),
        (0x2A3D50, "A", "DisableCPCrashDump"),
        (0x2A3D68, "A", "Preemption"),
        (0x2A3D78, "A", "PreemptionCounter"),
        (0x2A3D90, "A", "UcheClientId"),
        (0x2A3DA0, "A", "ClearPageFaultOnReset"),
        (0x2A3DB8, "A", "ICBID_MASTER_GFX3D"),
        (0x2A3DD0, "A", "ICBID_SLAVE_EBI1"),
        (0x2A3DE8, "U", "GraphicsClientRegisterConfig"),
        (0x2A3E28, "U", "qcdxkmsuc850.mbn"),
        (0x2A3E50, "U", "qcdxkmsuc8180.mbn"),
        (0x2A3E78, "U", "qcdxkmsuc7180.mbn"),
        (0x2A3EA0, "U", "qcdxkmsuc8280.mbn"),
        (0x2A3EC8, "A", "SecureUcodeLoad"),
        (0x2A3ED8, "A", "SecureUcodeAuthenticate"),
        (0x2A3EEE, "U", "e\\Callback\\PEPLTVRGFXRestrict"),
    ]),
    "qcvss": (0x2B5F90, [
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
    ]),
    "sampleap": (0x2A65B0, [
        (0x2A65B0, "A", "SCMInterface in CryptoInitSCM 0x%.8x 0x%.8x "),
        (0x2A65E0, "A", "ActivateInterfaceCb failed for hSCMInterface in CryptoInitSCM"),
        (0x2A6620, "A", "ActivateInterfaceCb failed for hSCMInterface in CryptoInitSCM 0x%.8x 0x%.8x "),
        (0x2A6670, "A", "CryptoInitSCM Failed "),
        (0x2A6688, "A", "CryptoInitSCM Failed  0x%.8x 0x%.8x "),
        (0x2A66B0, "A", "sampleap.mbn"),
        (0x2A66C0, "U", "C:\\Data\\Test\\bin\\sampleap.mbn"),
        (0x2A6700, "A", "Sending IOCTL_SCM_SECURE_APP_START_COMMAND"),
        (0x2A6730, "A", "IOCTL_SCM_SECURE_APP_START_COMMAND failed secLoadRes.status ntStatus "),
        (0x2A6778, "A", "IOCTL_SCM_SECURE_APP_START_COMMAND failed secLoadRes.sta"),
    ]),
}

def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond:
        FAILURES.append(label)
    return cond

def cleanup():
    shutil.rmtree(SCRATCH, ignore_errors=True)

def audit_tokens_ok(text):
    toks = ["GPU4SUC-ROLE-NAMED", "NO-EVIDENCED-PATH", SYS_SHA,
            "SecureUcodeAuthenticate", "SecureUcodeLoad", "GraphicsClientRegisterConfig",
            "EnableFallbackToDisableSecureMode", "qcdxkmsuc850.mbn", "qcdxkmsuc8180.mbn",
            "qcdxkmsuc7180.mbn", "qcdxkmsuc8280.mbn", "qcvss8974.mbn", "qcvss8953.mbn",
            "VIDEO_AXI_PORT_BW", "VIDEO_LLC_AXI_PORT_BW", "sampleap.mbn",
            "C:\\Data\\Test\\bin\\sampleap.mbn", "CryptoInitSCM",
            "IOCTL_SCM_SECURE_APP_START_COMMAND", "0x2a3e28", "0x2b6090", "0x2a66b0",
            "0x2a3ec8", "0x2a3ed8", "7150"]
    return [t for t in toks if t not in text]

def window_runs(data, ws):
    chunk = data[ws:ws + W]
    out = [(ws + m.start(), "A", m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{4,}", chunk)]
    cur, start = [], 0
    for off in range(ws, ws + W - 1, 2):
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
            flipped = SCRATCH / "GPU4SUC1-AUDIT-seedbad.md"
            text = AUDIT.read_text(errors="ignore").replace(SYS_SHA[:8], "00000000")
            flipped.write_text(text)
            miss = audit_tokens_ok(flipped.read_text(errors="ignore"))
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if miss else 0

        check(SYS.is_file() and SYS.stat().st_size == SYS_SIZE
              and hashlib.sha256(SYS.read_bytes()).hexdigest() == SYS_SHA,
              f"qcdxkm7150.sys size={SYS_SIZE} sha256={SYS_SHA[:12]}")
        data = SYS.read_bytes() if SYS.is_file() else b""

        runs_by, chunk_by = {}, {}
        for name, (ws, exp) in EXPECTED.items():
            r, c = window_runs(data, ws)
            runs_by[name], chunk_by[name] = r, c
            check(r == exp, f"{name} window {ws:#x}..{ws+W:#x} runs exact x{len(exp)} (got {len(r)}: {[(hex(o), e, s) for o, e, s in r] if r != exp else 'match'})")
        check(len(runs_by["suc"]) + len(runs_by["qcvss"]) == 26 <= 40,
              f"suc+qcvss runs total 26 <=40 (got {len(runs_by['suc'])}+{len(runs_by['qcvss'])})")
        check(len(runs_by["sampleap"]) == 10 <= 15,
              f"sampleap runs 10 <=15 (got {len(runs_by['sampleap'])})")

        # 7150-id tokens absent in every window (raw both encodings + run strings)
        ok7150 = True
        for name, c in chunk_by.items():
            for tok in ("7150", "0x7150", "SM7150"):
                if c.count(tok.encode()) or c.count(tok.encode("utf-16le")) or c.lower().count(tok.lower().encode()):
                    ok7150 = False
            if ci(runs_by[name], "7150"):
                ok7150 = False
        check(ok7150 and data.count(b"7150") == 0 and data.count("7150".encode("utf-16le")) == 0,
              "7150/0x7150/SM7150 window raw+run x0 all windows; whole-file 7150 raw x0 both encodings")

        # suc-role tokens in suc window
        sr = runs_by["suc"]
        check(ci(sr, "suc") == EXPECTED["suc"][1][9:13],
              f"suc(ci) in suc window = qcdxkmsuc table x4 only (got {ci(sr, 'suc')})")
        check([x for x in sr if x[2] in ("GraphicsClientRegisterConfig", "SecureUcodeLoad", "SecureUcodeAuthenticate")]
              == [(0x2A3DE8, "U", "GraphicsClientRegisterConfig"), (0x2A3EC8, "A", "SecureUcodeLoad"), (0x2A3ED8, "A", "SecureUcodeAuthenticate")],
              "suc bracket tokens GraphicsClientRegisterConfig@0x2a3de8 SecureUcodeLoad@0x2a3ec8 SecureUcodeAuthenticate@0x2a3ed8")
        check(all(not ci(sr, t) for t in ("gmu", "vedpil", "pil", "signed", "verify", "trustzone")),
              "suc window Gmu/VedPil/PIL(ci)/signed/verify/trustzone x0")
        check(len(ci(sr, "auth")) == 1 and ci(sr, "auth")[0][2] == "SecureUcodeAuthenticate"
              and len(ci(sr, "secure")) == 3,
              "suc window auth(ci) x1 (Authenticate), secure(ci) x3")
        check(data.count(b"SecureUcodeLoad") == 1 and data.count(b"SecureUcodeAuthenticate") == 1,
              "SecureUcodeLoad/Authenticate whole-file ASCII x1 each")

        # qcvss + sampleap role tokens
        check(all(not ci(runs_by["qcvss"], t) for t in ("suc", "gmu", "vedpil", "pil", "auth", "secure", "scm")),
              "qcvss window suc/Gmu/VedPil/PIL/auth/secure/SCM x0 (VIDEO_* + filenames only)")
        check(ci(runs_by["sampleap"], "scm") and len(ci(runs_by["sampleap"], "scm")) == 8
              and len(ci(runs_by["sampleap"], "secure")) == 3
              and not ci(runs_by["sampleap"], "suc") and not ci(runs_by["sampleap"], "gmu"),
              "sampleap window SCM runs x8, secure(ci) x3, suc/Gmu x0")

        # SoC-id selection tokens: filename suffixes present, selection/format tokens absent
        sel = ("chipfamily", "chipid", "chip_id", "platform", "socid", "sm7150")
        check(all(not ci(runs_by[n], t) for n in EXPECTED for t in sel),
              "chipfamily/chipid/chip_id/platform/socid/SM7150 x0 all windows")
        check(all("%s" not in s and "%d" not in s for n in EXPECTED for _, _, s in runs_by[n]),
              "%s/%d format tokens x0 all windows (no dynamic filename construction in windows)")
        check([s.split("qcdxkmsuc")[1].split(".mbn")[0] for _, _, s in ci(sr, "suc")] == ["850", "8180", "7180", "8280"],
              "suc suffixes present 850/8180/7180/8280 (7150 absent)")
        check([s.split("qcvss")[1].split(".mbn")[0] for _, e, s in runs_by["qcvss"] if e == "U"]
              == ["8974", "8626", "8916", "8994", "8909", "8996", "8952", "8953"],
              "qcvss window suffixes present first-8 8974..8953 (table extends beyond window, GPU3MBN1)")

        audit = AUDIT.read_text(errors="ignore") if AUDIT.is_file() else ""
        miss = audit_tokens_ok(audit)
        check(not miss, f"GPU4SUC1-AUDIT.md tokens present (missing={miss})")

        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)")
            return 1
        print("HARNESS_PASS")
        return 0
    finally:
        cleanup()

if __name__ == "__main__":
    sys.exit(main())
