#!/usr/bin/env python3
"""STOCKREADY25 harness. Stdlib only, `nice -n 10`, fast (text/stat/listdir names only).
Asserts STOCKREADY25-AUDIT.md tokens (RUNBOOK-CURRENT/STALE: 0, SUPPLY-SOURCE-FOUND
form as in STOCK-READY L40 + exact CP/CSC/HOME_CSC, SLOT-ORDER-PROVEN form as found:
`SLOT-ORDER-PROVEN assignment map, WEBSTOCK1` in L40 and
`WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` in WEBSTOCK1, slot map BL/AP/CP/CSC,
wipe/keep, 2/4 + CP/CSC absent, <=BOOT gates, SPEC-CURRENT @ee6509f2b4ad563c4187b2c5ebf3a6d566f79510, 42 lines)
plus live checks: STOCK-READY 42 lines L40/L10/L37,
WEBSTOCK1/WEBSTOCK2/STOCKZIP1/STOCKSESS24/STOCKREADY24/PHONEREADY23 tokens,
~/Downloads BL/AP stat sizes + CP/CSC filename scans count 0 (no zip reads/hash).
Audit path override STOCKREADY25_AUDIT=<path> (for seed test).
--seed: copy audit to tmp/phase-stockready25/, flip SUPPLY-SOURCE-FOUND ->
SUPPLY-SOURCE-NOT-FOUND, validate copy -> FAIL rc1 expected, copy removed.
Exit 0=PASS 1=FAIL.
"""
import hashlib, os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ["STOCKREADY25_AUDIT"]) if os.environ.get("STOCKREADY25_AUDIT") else ROOT / "STOCKREADY25-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-stockready25"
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
    "ee6509f2b4ad563c4187b2c5ebf3a6d566f79510", "ee6509f",
    "8418d2bc6359b623c503d46559228c1565f6ea1f", "8418d2b",
    "ae81de85c30e2a5265484745f43c100df4dfb82a", "ae81de8",
    "4481fe66e71a1f7cd4d0548ef80120da930c76ce", "4481fe6",
    "7239865004e928306c729bdf495ce47e1eb37e12", "7239865",
    "5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e", "5fa9171",
    "fd10e1ea54a120cda0bdddc00d653707e3d911b4", "fd10e1e",
    "96d31c0a3fe152080698bc9cd83d2ee00f9a65d2", "96d31c0",
    "3a13fea440d8c50295ae8aafbf9112c0821d7a5f", "3a13fea",
    "329b31ec857478b29510eb0e336f76d547dc5f0b", "329b31e",
    "2833b38d51106d1894d5cb548f5fa50b9e0f9c24", "2833b38",
    "afac6fd4f94dd2ead073879c58c213d6e3fff67b", "afac6fd",
    "67566c6d297be3c4ddb700d1294692d533bcf411", "67566c6",
    "4eb0bd0302050585f76168a26bdf5b7940336770", "4eb0bd0",
    "977939417929662d845c80a97eacc12ce922d913", "9779394",
    "010b8177d0ba24b3c1a23accaa5e1540a7774f51", "010b817",
    "734e6ab1271e2e0bb0a49171027612666fdbaa8d", "734e6ab",
    "d89975f1b3abdb7c7eabf63c33137f122be85991", "d89975f",
    "81a61ef697866bde912abf4cabe3df993bfe2d26", "81a61ef",
    "f126b665e9719c4106ae0d35727b0cf772b92724", "f126b66",
    "6ba012e9a1378bd96f3a83325801fcd8ab7e1f35", "6ba012e",
    "8f7c5182865b59b64c8642c014e6b6817e86bc23", "8f7c518",
    "c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2", "c10d4bc",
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
            ("STOCKSESS24-AUDIT.md", ["SPEC-CURRENT", "STALE: 0", "ee6509f2b4ad563c4187b2c5ebf3a6d566f79510", "ee6509f"], "STOCKSESS24"),
            ("STOCKREADY24-AUDIT.md", ["RUNBOOK-CURRENT", "STALE: 0", "8418d2bc6359b623c503d46559228c1565f6ea1f", "8418d2b"], "STOCKREADY24"),
            ("PHONEREADY23-AUDIT.md", ["RUNBOOK-CURRENT", "SUPPLY-SOURCE-FOUND", "8418d2bc6359b623c503d46559228c1565f6ea1f", "8418d2b"], "PHONEREADY23"),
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
        seed = SCRATCH / "STOCKREADY25-AUDIT-seed.md"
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
