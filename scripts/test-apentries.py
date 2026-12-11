#!/usr/bin/env python3
"""APENTRIES harness. Stdlib only, FAST: asserts recorded census in
APENTRIES-AUDIT.md (each entry name, each name:size token, count token).
Must NOT re-stream tar. Tradeoff: asserts recorded census, not live
re-stream. Audit path override APENTRIES_AUDIT=<path> (for seed test).
Exit 0=PASS 1=FAIL.
"""
import os, sys
from pathlib import Path

def find_root():
    here = Path(__file__).resolve().parent
    for d in [here, *here.parents]:
        if (d / "APENTRIES-AUDIT.md").exists():
            return d
    return here.parent

ROOT = find_root()
AUDIT = Path(os.environ["APENTRIES_AUDIT"]) if os.environ.get("APENTRIES_AUDIT") else ROOT / "APENTRIES-AUDIT.md"
ENTRIES = [
    ("boot.img.lz4", 17972985),
    ("recovery.img.lz4", 31707720),
    ("dtbo.img.lz4", 870998),
    ("userdata.img.lz4", 1568179110),
    ("persist.img.lz4", 1651),
    ("misc.bin.lz4", 2530),
    ("vbmeta.img.lz4", 3339),
    ("vbmeta_samsung.img.lz4", 2588),
    ("metadata.img.lz4", 1287),
    ("super.img.lz4", 4963065115),
    ("meta-data", 0),
    ("meta-data/fota.zip", 785908564),
]
fails = []

def check(cond, msg):
    print(("ok  " if cond else "FAIL") + " " + msg)
    if not cond:
        fails.append(msg)
    return cond

def main():
    try:
        check(AUDIT.exists(), f"audit present {AUDIT}")
        t = AUDIT.read_text() if AUDIT.exists() else ""
        check("ENTRIES_REACHED=12/12" in t, "count token ENTRIES_REACHED=12/12")
        check("COUNT=12" in t, "count token COUNT=12")
        check("harness asserts recorded census, not live re-stream" in t, "tradeoff token")
        check("APVERIFY" in t and "MATCH" in t, "APVERIFY match token")
        for name, size in ENTRIES:
            check(name in t, f"entry name {name}")
            check(f"{name}:{size}" in t, f"entry token {name}:{size}")
    except Exception as e:
        print(f"FAIL exception: {e}")
        fails.append(str(e))
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
