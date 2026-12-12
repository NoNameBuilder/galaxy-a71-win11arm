#!/usr/bin/env python3
"""TMPIMAGE81 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE81-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage81")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 28",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7622904",
    "NONZERO_TOTAL_BYTES_DU 1366769928",
    "ALL_PHASE_DU_TOTAL 1367092759",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7622904-7628250=-5346",
    "1366769928-1366775274=-5346",
    "1367092759-1367098105=-5346",
    "28-27=1",
    "6-6=0",
    "22-21=1",
    "13023+87=13110",
    "2641+5123=7764",
    "13110-7764=5346",
    "11997+1668659+117808+5816676+2641+5123=7622904",
    "430722241+929689528+117808+6232587+2641+5123=1366769928",
    "1366769928+322831=1367092759",
    "8339529728-8348786688=-9256960",
    "8339529728-8350412800=-10883072",
    "8339529728-8367316992=-27787264",
    "8339529728-8361074688=-21544960",
    "8339529728-8359256064=-19726336",
    "8339529728-8362643456=-23113728",
    "8339529728-8364392448=-24862720",
    "8339529728-8364212224=-24682496",
    "8339529728",
    "8348786688",
    "8350412800",
    "8367316992",
    "8361074688",
    "8359256064",
    "8362643456",
    "8364392448",
    "8364212224",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "30125",
    "14968",
    "19183",
    "3902",
    "18303",
    "49778",
    "13023",
    "2641",
    "5123",
    "5346",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "15.609",
    "17.113",
    "15.613",
    "15.646",
    "17.150",
    "15.650",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS84-AUDIT.md",
    "TMPIMAGE80-AUDIT.md",
    "tmp/phase-release67",
    "tmp/phase-hangsynth67",
    "tmp/phase-health94",
    "tmp/phase-devsess12",
    "tmp/phase-status76",
    "tmp/phase-assets84",
    "tmp/phase-push169",
    "tmp/phase-tmpimage81",
    "tmp/phase-tmpimage80",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-status75",
    "tmp/phase-release68",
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
        try:
            os.remove(seed)
        except FileNotFoundError:
            pass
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
