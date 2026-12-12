#!/usr/bin/env python3
"""TMPIMAGE46 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE46-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage46")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 28",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7654658",
    "NONZERO_TOTAL_BYTES_DU 1366801682",
    "ALL_PHASE_DU_TOTAL 1367124513",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "7654658-7676223=-21565",
    "1366801682-1366823247=-21565",
    "1367124513-1367146078=-21565",
    "28-30=-2",
    "6-8=-2",
    "22-22=0",
    "-2721-35651-6121+22367+561=-21565",
    "1668659+11997+5816676+117808+22367+17151=7654658",
    "929689528+430722241+6232587+117808+22367+17151=1366801682",
    "1366801682+322831=1367124513",
    "8548651008-8956813312=-408162304",
    "8548651008-8962940928=-414289920",
    "8548651008-8961400832=-412749824",
    "8548651008-8960757760=-412106752",
    "8548651008-8968187904=-419536896",
    "8548651008-8974204928=-425553920",
    "8548651008",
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
    "2721",
    "35651",
    "6121",
    "22367",
    "17151",
    "16590",
    "10091",
    "3861",
    "71871",
    "14990",
    "45293",
    "18042",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "16.704",
    "18.209",
    "16.708",
    "16.726",
    "18.230",
    "16.730",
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
    "tmp/phase-release42",
    "tmp/phase-stocksess5",
    "tmp/phase-assets54",
    "tmp/phase-push139",
    "tmp/phase-hangsynth44",
    "tmp/phase-health71",
    "tmp/phase-status51",
    "tmp/phase-tmpimage46",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets53",
    "tmp/phase-tmpimage45",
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
