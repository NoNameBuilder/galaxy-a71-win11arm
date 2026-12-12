#!/usr/bin/env python3
"""STOCKREADY11 harness. Stdlib only, `nice -n 10`, fast (text/stat/listdir names only).
Asserts STOCKREADY11-AUDIT.md tokens (RUNBOOK-CURRENT/STALE: 0, SUPPLY-SOURCE-FOUND
form as in STOCK-READY L40 + exact CP/CSC/HOME_CSC, SLOT-ORDER-PROVEN form as found:
`SLOT-ORDER-PROVEN assignment map, WEBSTOCK1` in L40 and
`WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` in WEBSTOCK1, slot map BL/AP/CP/CSC,
wipe/keep, 2/4 + CP/CSC absent, <=BOOT gates, SPEC-CURRENT @833de04, 42 lines)
plus live checks: STOCK-READY 42 lines L40/L10/L37,
WEBSTOCK1/WEBSTOCK2/STOCKZIP1/STOCKSESS11/STOCKREADY10/PHONEREADY12 tokens,
~/Downloads BL/AP stat sizes + CP/CSC DXB1 filename scan count 0 (no zip reads/hash).
Audit path override STOCKREADY11_AUDIT=<path> (for seed test).
--seed: copy audit to tmp/phase-stockready11/, flip SUPPLY-SOURCE-FOUND ->
SUPPLY-SOURCE-NOT-FOUND, validate copy -> FAIL rc1 expected, copy removed.
Exit 0=PASS 1=FAIL.
"""
import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ["STOCKREADY11_AUDIT"]) if os.environ.get("STOCKREADY11_AUDIT") else ROOT / "STOCKREADY11-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-stockready11"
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
    "DL_CP_CSC_DXB1_COUNT=0", "slot readiness 2/4",
    "need same-package CP+CSC files for 4-slot load",
    "Gate: bisect img 1517568 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).",
    "Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP — do not flash (after external decompression; same-session print-pit/pit-parse).",
    "≤ BOOT",
    "heimdall flash --BOOT out/Mu-a71-boot-bisect.img",
    "heimdall flash --BOOT out/stock-boot-DXB1.img",
    "SPEC-CURRENT", "833de04f4028ba68b1c5e0a9177dd7489f63cb5b", "833de04",
    "093a3aec29c966d0f660da13fcca2df228e27078", "093a3ae",
    "d6082534691f6b80a3ef6f6f07087d28ff6b56cb", "d608253",
    "cc38b5bb577b829aeac3ee33512d49beff0aa393", "cc38b5b",
    "e2f0f378e48cb02227fdeff5a667e41b9a825358", "e2f0f37",
    "88539c51d96bc075d0d8d3593b4fab2a32d5b63c", "88539c5",
    "81c31db", "81c31db69e1547977e41dd4fb9ef935fbd3b32f3",
    "a1ac6c99", "a1ac6c9", "1012d92",
    "c0e2c639188cbcc371b5e4228f37469c50739356", "c0e2c63",
    "ac4bf5bff93ac13dc7669b9856747d065c78863f", "ac4bf5b",
    "8c766bfb89689084da9d1e55b34c3a530088ac76", "8c766bf",
    "d8f87e528cec20dd158bd5cbac672e2c0bd57567", "d8f87e5", "42 lines",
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
        hits = [n for n in os.listdir(DL)
                if "A715FXXSBDXB1" in n and n.startswith(("CP_", "CSC_", "HOME_CSC_"))]
        check(hits == [], f"live Downloads CP/CSC DXB1 absent DL_CP_CSC_DXB1_COUNT=0 hits={hits}")
        sr = ROOT / "STOCK-READY.md"
        lines = sr.read_text(errors="replace").splitlines() if sr.exists() else []
        check(len(lines) == 42, f"live STOCK-READY.md 42 lines got={len(lines)}")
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
        ws = ROOT / "WEBSTOCK1-AUDIT.md"
        wt = ws.read_text(errors="replace") if ws.exists() else ""
        check(SLOT_FORM_VERDICT in wt, "live WEBSTOCK1 WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN token")
        w2 = ROOT / "WEBSTOCK2-AUDIT.md"
        w2t = w2.read_text(errors="replace") if w2.exists() else ""
        check("WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND" in w2t, "live WEBSTOCK2 verdict token")
        check(CP_NAME in w2t and CSC_NAME in w2t, "live WEBSTOCK2 exact CP/CSC tokens")
        zz = ROOT / "STOCKZIP1-AUDIT.md"
        zt = zz.read_text(errors="replace") if zz.exists() else ""
        check("CP-PRESENT: NO" in zt and "DL_CP_CSC_DXB1_COUNT=0" in zt and "WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN" in zt, "live STOCKZIP1 2/4-absent tokens")
        ss = ROOT / "STOCKSESS11-AUDIT.md"
        st = ss.read_text(errors="replace") if ss.exists() else ""
        check("SPEC-CURRENT" in st and "STALE: 0" in st and "833de04f4028ba68b1c5e0a9177dd7489f63cb5b" in st and "833de04" in st, "live STOCKSESS11 SPEC-CURRENT @833de04 tokens")
        sr8 = ROOT / "STOCKREADY10-AUDIT.md"
        s8t = sr8.read_text(errors="replace") if sr8.exists() else ""
        check("RUNBOOK-CURRENT" in s8t and "STALE: 0" in s8t and "e2f0f378e48cb02227fdeff5a667e41b9a825358" in s8t and "e2f0f37" in s8t and "42 lines" in s8t, "live STOCKREADY10 RUNBOOK-CURRENT tokens")
        pr10 = ROOT / "PHONEREADY12-AUDIT.md"
        p10t = pr10.read_text(errors="replace") if pr10.exists() else ""
        check("RUNBOOK-CURRENT" in p10t and "SUPPLY-SOURCE-FOUND" in p10t and "093a3aec29c966d0f660da13fcca2df228e27078" in p10t and "093a3ae" in p10t, "live PHONEREADY12 RUNBOOK-CURRENT tokens")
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
        seed = SCRATCH / "STOCKREADY11-AUDIT-seed.md"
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
