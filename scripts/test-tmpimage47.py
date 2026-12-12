#!/usr/bin/env python3
"""TMPIMAGE47 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE47-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage47")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 28",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7664475",
    "NONZERO_TOTAL_BYTES_DU 1366811499",
    "ALL_PHASE_DU_TOTAL 1367134330",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "7664475-7654658=9817",
    "1366811499-1366801682=9817",
    "1367134330-1367124513=9817",
    "28-28=0",
    "6-6=0",
    "22-22=0",
    "-22367+30987+1197=9817",
    "1668659+11997+5816676+117808+30987+18348=7664475",
    "929689528+430722241+6232587+117808+30987+18348=1366811499",
    "1366811499+322831=1367134330",
    "8544321536-8548651008=-4329472",
    "8544321536-8525123584=19197952",
    "8544321536-8547790848=-3469312",
    "8544321536-8956813312=-412491776",
    "8544321536-8962940928=-418619392",
    "8544321536-8961400832=-417079296",
    "8544321536-8960757760=-416436224",
    "8544321536-8968187904=-423866368",
    "8544321536-8974204928=-429883392",
    "8544321536",
    "8548651008",
    "8525123584",
    "8547790848",
    "8956813312",
    "8962940928",
    "8961400832",
    "8960757760",
    "8968187904",
    "8974204928",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "22367",
    "30987",
    "18348",
    "17151",
    "3617",
    "45032",
    "7936",
    "72409",
    "19927",
    "17883",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "16.671",
    "18.175",
    "16.675",
    "16.704",
    "18.209",
    "16.708",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS54-AUDIT.md",
    "tmp/phase-push140",
    "tmp/phase-status52",
    "tmp/phase-pitgate4",
    "tmp/phase-hangsynth45",
    "tmp/phase-release43",
    "tmp/phase-assets54",
    "tmp/phase-tmpimage47",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-release42",
    "tmp/phase-tmpimage46",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 28(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
