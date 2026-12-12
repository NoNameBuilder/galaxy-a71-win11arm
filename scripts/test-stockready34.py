#!/usr/bin/env python3
"""STOCKREADY34 harness. Stdlib only, `nice -n 10`, fast (text/stat/listdir names only).
Asserts STOCKREADY34-AUDIT.md tokens (RUNBOOK-CURRENT/STALE: 0, SUPPLY-SOURCE-FOUND
form as in STOCK-READY L40 + exact CP/CSC/HOME_CSC, SLOT-ORDER-PROVEN forms as found:
`SLOT-ORDER-PROVEN assignment map, WEBSTOCK1` in L40 and
`WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` in WEBSTOCK1, slot map BL/AP/CP/CSC,
wipe/keep, 2/4 + CP/CSC absent, <=BOOT gates, SPEC-CURRENT @2e7d736 (STOCKSESS31),
RUNBOOK-CURRENT @a2aa749 (STOCKREADY33) / @9f6aa7f (PHONEREADY31), 42 lines)
plus live checks: STOCK-READY 42 lines L40/L10/L37,
WEBSTOCK1/WEBSTOCK2/STOCKZIP1/STOCKSESS31/STOCKREADY33/PHONEREADY31 tokens,
~/Downloads BL/AP stat sizes + CP/CSC filename scans count 0 (no zip reads/hash).
Audit path override STOCKREADY34_AUDIT=<path> (for seed test).
--seed: copy audit to tmp/phase-stockready34/, flip SUPPLY-SOURCE-FOUND ->
SUPPLY-SOURCE-NOT-FOUND, validate copy -> FAIL rc1 expected, copy removed.
Exit 0=PASS 1=FAIL.
"""
import hashlib, os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ["STOCKREADY34_AUDIT"]) if os.environ.get("STOCKREADY34_AUDIT") else ROOT / "STOCKREADY34-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-stockready34"
DL = Path.home() / "Downloads"
BL_NAME = "BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip"
AP_NAME = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
CP_NAME = "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
CSC_NAME = "CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
HOME_CSC_NAME = "HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
SUPPLY_FORM = "Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)"
SLOT_FORM_L40 = "SLOT-ORDER-PROVEN assignment map, WEBSTOCK1"
SLOT_FORM_VERDICT = "WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"
FLIP_OLD = "SUPPLY-SOURCE-FOUND"
FLIP_NEW = "SUPPLY-SOURCE-NOT-FOUND"

NEEDLES = [
    "RUNBOOK-CURRENT", "STALE: 0",
    SUPPLY_FORM, "SUPPLY-SOURCE-FOUND", "WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND",
    CP_NAME, CSC_NAME, HOME_CSC_NAME,
    "user download same-package needed",
    "named at source — user download same-package needed",
    SLOT_FORM_L40, SLOT_FORM_VERDICT, "SLOT-ORDER-PROVEN",
    "Odin fact (Windows only",
    "BL file to BL slot", "AP file to AP slot", "CP file to CP slot",
    "CSC/HOME_CSC file to CSC slot",
    "CSC erases the phone, HOME_CSC keeps your data",
    "No temporal slot order asserted",
    BL_NAME, AP_NAME, "50958440", "5853721210",
    "BL-PRESENT: YES", "AP-PRESENT: YES",
    "CP-PRESENT: NO", "CSC-PRESENT: NO", "HOME_CSC-PRESENT: NO",
    "DL_CP_CSC_DXB1_COUNT=0", "DL_CP_CSC_ANY_COUNT=0", "slot readiness 2/4",
    "need same-package CP+CSC files for 4-slot load",
    "Gate: bisect img 1517568 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).",
    "Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP — do not flash (after external decompression; same-session print-pit/pit-parse).",
    "≤ BOOT",
    "heimdall flash --BOOT out/Mu-a71-boot-bisect.img",
    "heimdall flash --BOOT out/stock-boot-DXB1.img",
    "SPEC-CURRENT",
    "a3078cf82f89862211c657b8a780f5773d711774", "a3078cf", "a2aa749d164da4df6faaab91f65fe6ef3becaf55", "a2aa749", "2e7d736edfa59509ec5025d7c664f8d6a2c4f77f", "2e7d736", "2e7d736e", "9f6aa7f446d6d734eb48143b6feb99d0d99c5a52", "9f6aa7f", "9f6aa7f4", "67187280a58b5349dda8b4e67b6e7c73b024ab10", "6718728", "40d57714f1b59f7132a9eba0db8d054095780421", "40d5771", "abaa5edc9a314386a75e4422dfe3fca5ed8b737c", "abaa5ed", "abaa5edc", "178e77456dd6293acb52d7cb56d6aca2bd24464a", "178e774",
    "9a483dfe1cec786fc26dc355e25907ff7e03d99b", "9a483df",
    "ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8", "ec580bf",
    "b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f", "b0ba53a",
    "e4a84422b318396791844ca5145c050a64f6d06d", "e4a8442",
    "ef72667ca6c1926331402b69b3ece30be2c56a0f", "ef72667",
    "e276c21e949809d542cccb3b30e7c306f558fbc9", "e276c21",
    "2a64f82874cc876a5285328833c4f2f6d7e3f73a", "2a64f82",
    "15978e1ad645d28ea456b66d77dfd1746214739e", "15978e1",
    "9f1a63bbc616fb0cc4f5dc882052480826226c56", "9f1a63b",
    "437b933caa2ab39f2e68739c390f9240540a5a6b", "437b933",
    "9b82943028066302ccad63b343d586807c9932da", "9b82943",
    "253b0e49796818e2684e4449d04b18ab2a030281", "253b0e4",
    "ee6509f2b4ad563c4187b2c5ebf3a6d566f79510", "ee6509f",
    "8418d2bc6359b623c503d46559228c1565f6ea1f", "8418d2b",
    "21075aadaf61351bb5a35ae4a086986483411e1b", "21075aa",
    "455ac0a32fe78e7f2d379f28f5c4575b286f9230", "455ac0a",
    "ae81de85c30e2a5265484745f43c100df4dfb82a", "ae81de8",
    "debe2b90149ce9f3cb9ed2e55775b64c36700bc6", "debe2b9",
    "4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0",
    "42 lines",
]

fails = []
def check(cond, msg):
    print(("ok  " if cond else "FAIL") + " " + msg)
    if not cond:
        fails.append(msg)
    return cond

def validate_text(t):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in t]

def live_checks():
    try:
        bl, ap = DL / BL_NAME, DL / AP_NAME
        check(bl.exists() and bl.stat().st_size == 50958440, f"live Downloads BL zip stat 50958440 {bl.name}")
        check(ap.exists() and ap.stat().st_size == 5853721210, f"live Downloads AP zip stat 5853721210 {ap.name}")
        names = os.listdir(DL)
        hits = [n for n in names if "A715FXXSBDXB1" in n and n.startswith(("CP_", "CSC_", "HOME_CSC_"))]
        check(hits == [], f"live Downloads CP/CSC DXB1 absent DL_CP_CSC_DXB1_COUNT=0 hits={hits}")
        hits_any = [n for n in names if n.startswith(("CP_", "CSC_", "HOME_CSC_"))]
        check(hits_any == [], f"live Downloads CP/CSC any absent DL_CP_CSC_ANY_COUNT=0 hits={hits_any}")
        sr = ROOT / "STOCK-READY.md"
        raw = sr.read_bytes() if sr.exists() else b""
        lines = raw.decode(errors="replace").splitlines()
        check(len(lines) == 42, f"live STOCK-READY.md 42 lines got={len(lines)}")
        check(hashlib.sha256(raw).hexdigest() == "4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0", "live STOCK-READY.md sha256 4e1572be")
        l40 = lines[39] if len(lines) >= 40 else ""
        check(SUPPLY_FORM in l40, "live STOCK-READY L40 SUPPLY-SOURCE-FOUND form token")
        check(CP_NAME in l40 and CSC_NAME in l40 and HOME_CSC_NAME in l40, "live STOCK-READY L40 exact CP/CSC/HOME_CSC tokens")
        check(SLOT_FORM_L40 in l40, "live STOCK-READY L40 SLOT-ORDER-PROVEN assignment map, WEBSTOCK1 form")
        check("BL file to BL slot" in l40 and "AP file to AP slot" in l40 and "CP file to CP slot" in l40 and "CSC/HOME_CSC file to CSC slot" in l40, "live STOCK-READY L40 slot map BL/AP/CP/CSC")
        check("CSC erases the phone, HOME_CSC keeps your data" in l40, "live STOCK-READY L40 wipe/keep")
        check("No temporal slot order asserted" in l40, "live STOCK-READY L40 temporal token")
        check("BL-PRESENT: YES" in l40 and "AP-PRESENT: YES" in l40 and "CP-PRESENT: NO" in l40 and "CSC-PRESENT: NO" in l40 and "HOME_CSC-PRESENT: NO" in l40 and "slot readiness 2/4" in l40, "live STOCK-READY L40 present/absent + 2/4")
        check("need same-package CP+CSC files for 4-slot load" in l40, "live STOCK-READY L40 need CP+CSC token")
        check("user download same-package needed" in l40, "live STOCK-READY L40 user download token")
        check("≤ BOOT" in lines[9] and "bisect img 1517568 B must be ≤ BOOT" in lines[9], "live STOCK-READY L10 <=BOOT gate")
        check("≤ BOOT" in lines[36] and "decompressed stock boot.img size must be ≤ BOOT" in lines[36], "live STOCK-READY L37 <=BOOT gate")
        for fname, toks, label in [
            ("WEBSTOCK1-AUDIT.md", [SLOT_FORM_VERDICT], "WEBSTOCK1"),
            ("WEBSTOCK2-AUDIT.md", ["WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND", CP_NAME, CSC_NAME], "WEBSTOCK2"),
            ("STOCKZIP1-AUDIT.md", ["CP-PRESENT: NO", "DL_CP_CSC_DXB1_COUNT=0", SLOT_FORM_VERDICT], "STOCKZIP1"),
            ("STOCKSESS31-AUDIT.md", ["SPEC-CURRENT", "STALE: 0", "2e7d736edfa59509ec5025d7c664f8d6a2c4f77f", "2e7d736"], "STOCKSESS31"),
            ("STOCKREADY33-AUDIT.md", ["RUNBOOK-CURRENT", "STALE: 0", "a2aa749d164da4df6faaab91f65fe6ef3becaf55", "a2aa749"], "STOCKREADY33"),
            ("PHONEREADY31-AUDIT.md", ["RUNBOOK-CURRENT", "SUPPLY-SOURCE-FOUND", "9f6aa7f446d6d734eb48143b6feb99d0d99c5a52", "9f6aa7f"], "PHONEREADY31"),
        ]:
            p = ROOT / fname
            t = p.read_text(errors="replace") if p.exists() else ""
            check(all(x in t for x in toks), f"live {label} tokens")
    except Exception as e:
        print(f"FAIL exception live: {e}")
        fails.append(str(e))

def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--seed":
        try:
            text = AUDIT.read_text(errors="replace")
        except Exception as e:
            print(f"FAIL cannot read {AUDIT}: {e}")
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "STOCKREADY34-AUDIT-seed.md"
        seed.write_text(text.replace(FLIP_OLD, FLIP_NEW))
        print(f"seed copy {seed} token {FLIP_OLD} -> {FLIP_NEW}")
        f = validate_text(seed.read_text(errors="replace"))
        for x in f:
            print(f"FAIL {x}")
        try:
            seed.unlink(missing_ok=True)
            try:
                SCRATCH.rmdir()
            except OSError:
                pass
            print("ok   seed copy removed")
        except Exception as e:
            print(f"FAIL seed cleanup: {e}")
        print("PASS" if not f else "FAIL")
        return 1 if f else 0
    try:
        check(AUDIT.exists(), f"audit present {AUDIT}")
        t = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
        for n in NEEDLES:
            check(n in t, f"audit token {n[:80]}")
        check(bool(validate_text(t.replace(FLIP_OLD, FLIP_NEW))), "seed: flipped SUPPLY-SOURCE-FOUND token rejected")
        live_checks()
    except Exception as e:
        print(f"FAIL exception: {e}")
        fails.append(str(e))
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
