#!/usr/bin/env python3
"""PANELCFGALL1 harness: live re-read qcdx7150.inf asserts PANELCFGALL1-AUDIT (actuals).
Stdlib only, nice -n 10, <=30s/run. Scratch tmp/phase-panelcfgall1/ self-cleaned (all paths).
Seed: --seed flips INF sha prefix in a tmp copy of PANELCFGALL1-AUDIT.md -> FAIL rc1 (expected)."""
import hashlib, pathlib, shutil, sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "PANELCFGALL1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-panelcfgall1"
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

ADDREG = "AddReg       = QCDX_SoftwareDeviceSettings, QCDX_MftRegistration, QCDX_PanelcfgOverrides"
HDR = "[QCDX_PanelcfgOverrides]"
L288 = HDR
L289 = "HKR, Miniport\\DISPLAY\\Config, PanelCfg1BrightnessMinLuminance, %REG_DWORD%, 200"
L290 = "HKR, Miniport\\DISPLAY\\Config, PanelCfg1BrightnessMaxLuminance, %REG_DWORD%, 319970"
HITS = {119: ADDREG, 125: ADDREG, 131: ADDREG, 137: ADDREG, 288: L288, 289: L289, 290: L290}
ATTRIB = {119: (116, "[QCDX_Inst_CLS_8180.NT]"), 125: (122, "[QCDX_Inst_MTP_8180.NT]"),
          131: (128, "[QCDX_Inst_CLS_7150.NT]"), 137: (134, "[QCDX_Inst_IDP_7150.NT]"),
          288: (288, HDR), 289: (288, HDR), 290: (288, HDR)}
NAMES = {"PanelCfg1BrightnessMinLuminance": [289], "PanelCfg1BrightnessMaxLuminance": [290]}

def audit_tokens_ok(text):
    toks = ["PANELCFGALL-VALUES-NAMED", INF_SHA, ADDREG, L288, L289, L290,
            "[QCDX_Inst_CLS_8180.NT]", "[QCDX_Inst_MTP_8180.NT]",
            "[QCDX_Inst_CLS_7150.NT]", "[QCDX_Inst_IDP_7150.NT]",
            "PanelCfg1BrightnessMinLuminance", "PanelCfg1BrightnessMaxLuminance",
            "%REG_DWORD%", "319970"]
    return [t for t in toks if t not in text]

def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "PANELCFGALL1-AUDIT-seedbad.md"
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
        stripped = [l.strip() for l in lines]

        # Whole-file CI PanelCfg grep: count + line#s + verbatim (<=30 cap)
        hits = [i + 1 for i, s in enumerate(stripped) if "panelcfg" in s.lower()]
        check(hits == list(HITS), f"PanelCfg CI hits x7 == {list(HITS)} (got {hits})")
        check(len(hits) == 7 and len(hits) <= 30, f"hit count x7 <=30 cap (got {len(hits)})")
        got = {n: stripped[n - 1] for n in HITS}
        check(got == HITS, f"hit lines verbatim x7 (got {sorted(got)})")

        # Section attribution: nearest header above, distance <=15, grouped counts
        headers = [(i + 1, stripped[i]) for i in range(len(stripped)) if stripped[i].startswith("[")]
        check(len(headers) == 31, f"header census ==31 (got {len(headers)})")
        attrib = {}
        for n in hits:
            above = [h for h in headers if h[0] <= n]
            attrib[n] = above[-1] if above else None
        exp_attrib = {n: (ln, name) for n, (ln, name) in ATTRIB.items()}
        check(attrib == exp_attrib, f"attribution nearest-header == {exp_attrib} (got {attrib})")
        check(all(n - attrib[n][0] <= 15 for n in hits),
              f"all distances <=15 (got {[n - attrib[n][0] for n in hits]})")
        grouped = Counter(attrib[n] for n in hits)
        exp_grouped = Counter({(116, "[QCDX_Inst_CLS_8180.NT]"): 1, (122, "[QCDX_Inst_MTP_8180.NT]"): 1,
                               (128, "[QCDX_Inst_CLS_7150.NT]"): 1, (134, "[QCDX_Inst_IDP_7150.NT]"): 1,
                               (288, HDR): 3})
        check(grouped == exp_grouped and len(grouped) == 5,
              f"grouped counts x7 in x5 sections (got {dict(grouped)})")

        # Value-names: literal left-of-= x0; HKR 3rd-field distinct x2 with hit lines
        lhs_names = [stripped[n - 1].split("=", 1)[0].strip() for n in hits
                     if "=" in stripped[n - 1] and "panelcfg" in stripped[n - 1].split("=", 1)[0].lower()]
        check(lhs_names == [], f"left-of-= PanelCfg names x0 (got {lhs_names})")
        per_name = {}
        rows = []
        for n in (289, 290):
            fields = [f.strip() for f in stripped[n - 1].split(",")]
            rows.append((fields[2], fields[1], fields[3], fields[4]))
            per_name.setdefault(fields[2], []).append(n)
        exp_rows = [("PanelCfg1BrightnessMinLuminance", "Miniport\\DISPLAY\\Config", "%REG_DWORD%", "200"),
                    ("PanelCfg1BrightnessMaxLuminance", "Miniport\\DISPLAY\\Config", "%REG_DWORD%", "319970")]
        check(rows == exp_rows, f"value rows verbatim (got {rows})")
        check(per_name == NAMES and len(per_name) <= 15,
              f"distinct value-names x2 <=15 (got {per_name})")

        audit = AUDIT.read_text(errors="ignore") if AUDIT.is_file() else ""
        miss = audit_tokens_ok(audit)
        check(not miss, f"PANELCFGALL1-AUDIT.md tokens present (missing={miss})")

        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)")
            return 1
        print("HARNESS_PASS")
        return 0
    finally:
        cleanup()

if __name__ == "__main__":
    sys.exit(main())
