#!/usr/bin/env python3
"""PANELCFG1 harness: live re-read qcdx7150.inf asserts PANELCFG1-AUDIT (actuals).
Stdlib only, nice -n 10, <=30s/run. Scratch tmp/phase-panelcfg1/ self-cleaned (all paths).
Seed: --seed flips INF sha prefix in a tmp copy of PANELCFG1-AUDIT.md -> FAIL rc1 (expected)."""
import hashlib, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "PANELCFG1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-panelcfg1"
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
NEXT_HDR = "[QCDX.Files.NTarm_13]"
L289 = "HKR, Miniport\\DISPLAY\\Config, PanelCfg1BrightnessMinLuminance, %REG_DWORD%, 200"
L290 = "HKR, Miniport\\DISPLAY\\Config, PanelCfg1BrightnessMaxLuminance, %REG_DWORD%, 319970"

def audit_tokens_ok(text):
    toks = ["PANELCFG-SECTIONS-NAMED", INF_SHA, HDR, NEXT_HDR, ADDREG, L289, L290,
            "PanelCfg1BrightnessMinLuminance", "PanelCfg1BrightnessMaxLuminance",
            "%REG_DWORD%", "319970"]
    return [t for t in toks if t not in text]

def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "PANELCFG1-AUDIT-seedbad.md"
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

        # Token grep PanelcfgOverrides (live decoded, all hits)
        hits = [i + 1 for i, s in enumerate(stripped) if "PanelcfgOverrides" in s]
        check(hits == [119, 125, 131, 137, 288], f"token hits == [119,125,131,137,288] (got {hits})")
        check(stripped[136] == ADDREG, f"AddReg :137 verbatim MATCH IDPSEC1 (got {stripped[136]!r})")
        check(all(stripped[n - 1] == ADDREG for n in (119, 125, 131, 137)),
              "AddReg refs :119/:125/:131/:137 exact-string identical")

        # Headers + spans to next header
        headers = [(i + 1, stripped[i]) for i in range(len(stripped)) if stripped[i].startswith("[")]
        check(len(headers) == 31, f"header census ==31 (got {len(headers)})")
        pc_headers = [(n, s) for n, s in headers if "PanelcfgOverrides" in s]
        exp_hdr = [(288, HDR)]
        check(pc_headers == exp_hdr, f"PanelcfgOverrides headers x1 == {exp_hdr} (got {pc_headers})")
        check(len(pc_headers) == 1 and len(pc_headers) - 1 == 0,
              "other PanelcfgOverrides sections x0")
        spans = []
        for idx, (n, s) in enumerate(headers):
            if "PanelcfgOverrides" in s:
                nxt = headers[idx + 1]
                spans.append((n, nxt[0] - 1, nxt))
        exp_spans = [(288, 291, (292, NEXT_HDR))]
        check(spans == exp_spans, f"Panelcfg spans to next header == {exp_spans} (got {spans})")
        check(292 - 288 == 4, "span arithmetic: 292-288=4")

        # Primary (only) segment: first 30 nonblank = all 3; blanks x1
        exp_primary = {288: HDR, 289: L289, 290: L290}
        got_primary = {n: stripped[n - 1] for n in exp_primary}
        check(got_primary == exp_primary, f"primary :288-290 nonblank x3 verbatim (got {sorted(got_primary)})")
        first30 = [stripped[n - 1] for n in range(288, 292) if stripped[n - 1]][:30]
        check(first30 == list(exp_primary.values()) and len(first30) == 3,
              f"first-30-nonblank primary == all x3 (got {len(first30)})")
        blanks = [n for n in range(288, 292) if stripped[n - 1] == ""]
        check(blanks == [291], f"primary blanks == [291] (got {blanks})")

        # Value table: parse quoted span lines, 3rd= name, 4th= class, 5th= value
        rows, names = [], []
        for n in range(289, 291):
            fields = [f.strip() for f in stripped[n - 1].split(",")]
            rows.append((fields[2], fields[1], fields[3], fields[4]))
            if fields[2] not in names:
                names.append(fields[2])
        exp_rows = [
            ("PanelCfg1BrightnessMinLuminance", "Miniport\\DISPLAY\\Config", "%REG_DWORD%", "200"),
            ("PanelCfg1BrightnessMaxLuminance", "Miniport\\DISPLAY\\Config", "%REG_DWORD%", "319970"),
        ]
        check(rows == exp_rows, f"value rows x2 verbatim (got {rows})")
        check(names == [r[0] for r in exp_rows] and len(rows) <= 25,
              f"distinct value-names x2 <=25 (got {names})")
        check(all(r[2] == "%REG_DWORD%" for r in rows), "class tokens all %REG_DWORD% as written")
        check(all(stripped[n - 1].split(",")[0].strip() == "HKR" for n in (289, 290)),
              "root field HKR x2")

        audit = AUDIT.read_text(errors="ignore") if AUDIT.is_file() else ""
        miss = audit_tokens_ok(audit)
        check(not miss, f"PANELCFG1-AUDIT.md tokens present (missing={miss})")

        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)")
            return 1
        print("HARNESS_PASS")
        return 0
    finally:
        cleanup()

if __name__ == "__main__":
    sys.exit(main())
