#!/usr/bin/env python3
"""TMPIMAGE68 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE68-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage68")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 27",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 21",
    "NONZERO_TOTAL_BYTES_DEPTH2 7618332",
    "NONZERO_TOTAL_BYTES_DU 1366765356",
    "ALL_PHASE_DU_TOTAL 1367088187",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7618332-7616611=1721",
    "1366765356-1366763635=1721",
    "1367088187-1367086466=1721",
    "27-27=0",
    "6-5=1",
    "21-22=-1",
    "2836+356-1471=1721",
    "11997+2836+1668659+356+117808+5816676=7618332",
    "430722241+2836+929689528+356+117808+6232587=1366765356",
    "1366765356+322831=1367088187",
    "8412061696-8417214464=-5152768",
    "8412061696-8416505856=-4444160",
    "8412061696-8421810176=-9748480",
    "8412061696-8427536384=-15474688",
    "8412061696-8423161856=-11100160",
    "8412061696-8421191680=-9129984",
    "8412061696-8427184128=-15122432",
    "8412061696-8442720256=-30658560",
    "8412061696-8446853120=-34791424",
    "8412061696-8456630272=-44568576",
    "8412061696-8462839808=-50778112",
    "8412061696-8465141760=-53080064",
    "8412061696-8426840064=-14778368",
    "8412061696",
    "8417214464",
    "8416505856",
    "8421810176",
    "8427536384",
    "8423161856",
    "8421191680",
    "8426840064",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "45083",
    "19417",
    "18248",
    "2836",
    "356",
    "1471",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "15.990",
    "17.495",
    "15.994",
    "16.024",
    "17.528",
    "16.028",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS74-AUDIT.md",
    "TMPIMAGE67-AUDIT.md",
    "tmp/phase-status67",
    "tmp/phase-release59",
    "tmp/phase-hangsynth58",
    "tmp/phase-assets74",
    "tmp/phase-health87",
    "tmp/phase-push159",
    "tmp/phase-stocksess9",
    "tmp/phase-tmpimage68",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-health86",
    "tmp/phase-release58",
    "tmp/phase-tmpimage67",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 21(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 27(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 6 "
          "ZERO_PHASE_DIRS_LIVE 21 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
