#!/usr/bin/env python3
"""TMPIMAGE30 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE30-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage30")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 26",
    "NONZERO_PHASE_DIRS_LIVE 4",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7615140",
    "NONZERO_TOTAL_BYTES_DU 1366762164",
    "ALL_PHASE_DU_TOTAL 1367084995",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "7615140-7615140=0",
    "1366762164-1366762164=0",
    "1367084995-1367084995=0",
    "26-28=-2",
    "4-4=0",
    "22-24=-2",
    "1668659+11997+5816676+117808=7615140",
    "929689528+430722241+6232587+117808=1366762164",
    "1366762164+322831=1367084995",
    "9035304960-9041657856=-6352896",
    "9035304960-9040007168=-4702208",
    "9035304960-9038876672=-3571712",
    "9035304960-9044590592=-9285632",
    "9035304960-9044385792=-9080832",
    "9035304960-9045127168=-9822208",
    "9035304960-9057439744=-22134784",
    "9035304960-9059872768=-24567808",
    "9035304960-9066418176=-31113216",
    "9035304960-9055846400=-20541440",
    "9035304960-9055375360=-20070400",
    "9035304960-9059819520=-24514560",
    "9035304960-9059614720=-24309760",
    "9035304960",
    "9041657856",
    "9040007168",
    "9038876672",
    "9044590592",
    "9044385792",
    "9045127168",
    "9057439744",
    "9059872768",
    "9066418176",
    "9055846400",
    "9055375360",
    "9059819520",
    "9059614720",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "15518",
    "33061",
    "58610",
    "8116",
    "4800",
    "17885",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "17.357",
    "18.861",
    "17.361",
    "17.396",
    "18.900",
    "17.400",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "tmp/phase-hangsynth38",
    "tmp/phase-release33",
    "tmp/phase-assets40",
    "tmp/phase-push125",
    "tmp/phase-status42",
    "tmp/phase-bisect3",
    "tmp/phase-statusrc1",
    "tmp/phase-tmpimage30",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-tmpimage29",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 4(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 26(?!\d)",
    r"1366644356(?!\d)",
]

def check(path):
    text = open(path, encoding="utf-8", errors="replace").read()
    fails = [t for t in TOKENS if t not in text]
    for pat in REGEX_TOKENS:
        if not re.search(pat, text):
            fails.append(pat)
    return list(dict.fromkeys(fails))

def live_fails():
    fails = []
    xbl = os.path.join(ROOT, "tmp", "stockxbl", "xbl.elf")
    if not os.path.isfile(xbl):
        fails.append("tmp/stockxbl/xbl.elf missing")
    elif os.path.getsize(xbl) != 4194304:
        fails.append("tmp/stockxbl/xbl.elf size != 4194304")
    return fails

def main():
    if "--seed" in sys.argv:
        os.makedirs(SCRATCH, exist_ok=True)
        seed = os.path.join(SCRATCH, "seed-audit.md")
        text = open(AUDIT, encoding="utf-8").read().replace(SIZE_TOKEN, SIZE_FLIPPED)
        open(seed, "w", encoding="utf-8").write(text)
        fails = check(seed)
        os.remove(seed)
        try:
            os.rmdir(SCRATCH)
        except OSError:
            pass
        if fails:
            print(f"SEED_EXPECTED_FAIL fails={fails}")
            return 1
        print("SEED_UNEXPECTED_PASS")
        return 0
    fails = check(AUDIT) + live_fails()
    if fails:
        print(f"FAIL fails={fails}")
        return 1
    print("PASS PHASE_DIRS_EXCL_OWN 26 NONZERO_PHASE_DIRS_LIVE 4 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
