#!/usr/bin/env python3
"""QCDXSVC1 harness: live re-read qcdx7150.inf asserts QCDXSVC1-AUDIT (actuals).
Stdlib only, nice -n 10, <=30s/run. Scratch tmp/phase-qcdxsvc1/ self-cleaned (all paths).
Seed: --seed flips INF sha prefix in a tmp copy of QCDXSVC1-AUDIT.md -> FAIL rc1 (expected)."""
import hashlib, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "QCDXSVC1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-qcdxsvc1"
INF = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf"
INF_SHA = "f8c319e4dead69aa015257cf3c17576ddb7834c0c2eb630de45730c241b3e15b"
INF_SIZE = 77110
FAILURES = []

def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond:
        FAILURES.append(label)
    return cond

def cleanup():
    shutil.rmtree(SCRATCH, ignore_errors=True)

def audit_tokens_ok(text):
    toks = ["QCDXSVC-SERVICES-NAMED", INF_SHA,
            "AddService = QCDX, 0x00000002, QCDX_Service,",
            "ServiceBinary = %13%\\qcdxkm7150.sys",
            "Class       = Display",
            "DisplayName   = %ServiceName%",
            "[QCDX_PanelcfgOverrides]",
            "UpperFilters", "LowerFilters", "KmdfService"]
    return [t for t in toks if t not in text]

def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "QCDXSVC1-AUDIT-seedbad.md"
            text = AUDIT.read_text(errors="ignore").replace(INF_SHA[:8], "00000000")
            flipped.write_text(text)
            miss = audit_tokens_ok(flipped.read_text(errors="ignore"))
            detected = bool(miss)
            print(f"SEED FLIP {INF_SHA[:8]}->00000000 in tmp copy: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if detected else "PASS (UNEXPECTED, flip missed)"))
            return 1 if detected else 0

        raw = INF.read_bytes() if INF.is_file() else b""
        check(INF.is_file() and len(raw) == INF_SIZE
              and hashlib.sha256(raw).hexdigest() == INF_SHA,
              f"INF size={INF_SIZE} sha256={INF_SHA[:12]} (MATCH)")
        check(raw[:2] == b"\xff\xfe", "INF UTF-16LE BOM")
        lines = raw.decode("utf-16").splitlines() if raw else []
        check(len(lines) == 369, f"INF decoded lines=369 (got {len(lines)})")
        low = [l.lower() for l in lines]
        stripped = [l.strip() for l in lines]

        for tok, exp_count, exp_lines in [
            ("addservice", 5, [243, 246, 249, 252, 255]),
            ("servicebinary", 1, [262]),
            ("upperfilters", 0, []),
            ("lowerfilters", 0, []),
            ("kmdfservice", 0, []),
            ("display", 6, [16, 258, 274, 277, 289, 290]),
            ("panel", 7, [119, 125, 131, 137, 288, 289, 290]),
            ("proxy", 0, []),
            ("kmda", 0, []),
            ("kmdf", 0, []),
        ]:
            cnt = sum(l.count(tok) for l in low)
            hits = [i + 1 for i, l in enumerate(low) if tok in l]
            check(cnt == exp_count and hits == exp_lines,
                  f"token CI {tok} count={exp_count} lines={exp_lines} (got {cnt}/{hits})")

        exp_svc = {
            242: "[QCDX_Inst.NT.Services]",
            243: "AddService = QCDX, 0x00000002, QCDX_Service,",
            245: "[QCDX_Inst_CLS_8180.NT.Services]",
            246: "AddService = QCDX, 0x00000002, QCDX_Service,",
            248: "[QCDX_Inst_MTP_8180.NT.Services]",
            249: "AddService = QCDX, 0x00000002, QCDX_Service,",
            251: "[QCDX_Inst_CLS_7150.NT.Services]",
            252: "AddService = QCDX, 0x00000002, QCDX_Service,",
            254: "[QCDX_Inst_IDP_7150.NT.Services]",
            255: "AddService = QCDX, 0x00000002, QCDX_Service,",
            257: "[QCDX_Service]",
            262: "ServiceBinary = %13%\\qcdxkm7150.sys",
        }
        got_svc = {n: stripped[n - 1] for n in exp_svc if n <= len(stripped)}
        check(got_svc == exp_svc, f"service hit lines verbatim x12 (got {got_svc})")

        exp_upper = {
            16: "Class       = Display",
            119: "AddReg       = QCDX_SoftwareDeviceSettings, QCDX_MftRegistration, QCDX_PanelcfgOverrides",
            258: "DisplayName   = %ServiceName%",
            274: "; Display Adapter Specific Settings",
            288: "[QCDX_PanelcfgOverrides]",
            289: "HKR, Miniport\\DISPLAY\\Config, PanelCfg1BrightnessMinLuminance, %REG_DWORD%, 200",
            290: "HKR, Miniport\\DISPLAY\\Config, PanelCfg1BrightnessMaxLuminance, %REG_DWORD%, 319970",
        }
        got_upper = {n: stripped[n - 1] for n in exp_upper if n <= len(stripped)}
        # :277 long line checked by prefix/set membership via token assert above; norm compare here
        def norm(s):
            return " ".join(s.split())
        check(all(norm(got_upper.get(n, "")) == norm(v) for n, v in exp_upper.items()),
              f"upper-layer candidate lines verbatim x7 (got {sorted(got_upper)})")
        check("InstalledDisplayDrivers" in stripped[276],
              ":277 InstalledDisplayDrivers present (Display token set member)")

        audit = AUDIT.read_text(errors="ignore") if AUDIT.is_file() else ""
        miss = audit_tokens_ok(audit)
        check(not miss, f"QCDXSVC1-AUDIT.md tokens present (missing={miss})")

        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)")
            return 1
        print("HARNESS_PASS")
        return 0
    finally:
        cleanup()

if __name__ == "__main__":
    sys.exit(main())
