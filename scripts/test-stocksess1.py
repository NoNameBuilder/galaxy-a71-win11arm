#!/usr/bin/env python3
"""STOCKSESS1 harness. Stdlib only, `nice -n 10`, fast (stat/listdir only).
Asserts STOCKSESS1-AUDIT.md tokens (SLOT-ORDER-PROVEN verdict form,
CP-PRESENT: NO form as found, BL/AP names+sizes, slot map, wipe/keep,
super/vbmeta, Odin-on-Windows + heimdall #502, CP/CSC user-supply,
STOP branches) plus live checks: BL/AP zip stat sizes, ~/Downloads
CP/CSC DXB1 scan, STOCK-READY.md 42 lines L40+L10/L37 gates,
WEBSTOCK1 verdict token.
Audit path override STOCKSESS1_AUDIT=<path> (for seed test).
--seed: copy audit to tmp/phase-stocksess1/, flip CP-PRESENT: NO ->
CP-PRESENT: YES, validate copy -> FAIL rc1 expected, copy removed.
Exit 0=PASS 1=FAIL.
"""
import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ["STOCKSESS1_AUDIT"]) if os.environ.get("STOCKSESS1_AUDIT") else ROOT / "STOCKSESS1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-stocksess1"
DL = Path.home() / "Downloads"
BL_NAME = "BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip"
AP_NAME = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
FLIP_OLD = "CP-PRESENT: NO"
FLIP_NEW = "CP-PRESENT: YES"

NEEDLES = [
    "WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN", "SLOT-ORDER-PROVEN",
    "A715FXXSBDXB1 / A715FXXSBDXB1", "SM-A715F", "SM-A716*",
    BL_NAME, AP_NAME, "50958440", "5853721210",
    "BL-PRESENT: YES", "AP-PRESENT: YES",
    "CP-PRESENT: NO", "CSC-PRESENT: NO", "HOME_CSC-PRESENT: NO",
    "DL_CP_CSC_DXB1_COUNT=0", "slot readiness 2/4",
    "CP/CSC user-supply-needed", "same-package CP+CSC files",
    "need same-package CP+CSC files for 4-slot load",
    "BL→BL", "AP→AP", "CP→CP", "CSC/HOME_CSC→CSC",
    "CSC erases the phone, HOME_CSC keeps your data",
    "No temporal slot order asserted",
    "SUPER-PRESENT: YES", "super.img.lz4:4963065115",
    "VBMETA-PRESENT: YES", "vbmeta.img.lz4:3339",
    "Odin on Windows", "Windows only",
    "https://github.com/Benjamin-Dobell/Heimdall/issues/502",
    "You can't send the compressed file to the device",
    "NO heimdall AP flash step", "NO-EVIDENCE",
    "STOP — no partial flash", "Version mismatch → STOP",
    "no Windows boot attempt in this stock session",
    "STOCK-READY.md", "L40", "42 lines", "≤ BOOT",
    "RELEASE24", "RELEASE25", "G7", "STILL-BLOCKED",
    "HANGSYNTH28", "rollback",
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
        check(bl.exists() and bl.stat().st_size == 50958440, f"live BL zip stat 50958440 {bl}")
        check(ap.exists() and ap.stat().st_size == 5853721210, f"live AP zip stat 5853721210 {ap}")
        hits = [n for n in os.listdir(DL)
                if "A715FXXSBDXB1" in n and n.startswith(("CP_", "CSC_", "HOME_CSC_"))]
        check(hits == [], f"live Downloads CP/CSC DXB1 absent hits={hits}")
        sr = ROOT / "STOCK-READY.md"
        lines = sr.read_text(errors="replace").splitlines() if sr.exists() else []
        check(len(lines) == 42, f"live STOCK-READY.md 42 lines got={len(lines)}")
        l40 = lines[39] if len(lines) >= 40 else ""
        check("CP-PRESENT: NO" in l40 and "slot readiness 2/4" in l40, "live STOCK-READY L40 CP/CSC + 2/4")
        check("≤ BOOT" in lines[9] and "≤ BOOT" in lines[36], "live STOCK-READY L10/L37 <=BOOT gates")
        ws = ROOT / "WEBSTOCK1-AUDIT.md"
        wt = ws.read_text(errors="replace") if ws.exists() else ""
        check("WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN" in wt, "live WEBSTOCK1 verdict token")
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
        seed = SCRATCH / "STOCKSESS1-AUDIT-seed.md"
        seed.write_text(text.replace(FLIP_OLD, FLIP_NEW))
        print(f"seed copy {seed} token {FLIP_OLD} -> {FLIP_NEW}")
        f = validate_text(seed.read_text(errors="replace"))
        for x in f:
            print(f"FAIL {x}")
        try:
            seed.unlink(missing_ok=True)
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
        check(bool(validate_text(t.replace(FLIP_OLD, FLIP_NEW))), "seed: flipped CP token rejected")
        live_checks()
    except Exception as e:
        print(f"FAIL exception: {e}")
        fails.append(str(e))
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
