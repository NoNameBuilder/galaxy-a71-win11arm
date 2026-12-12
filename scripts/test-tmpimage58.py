#!/usr/bin/env python3
"""TMPIMAGE58 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE58-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage58")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 28",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7622225",
    "NONZERO_TOTAL_BYTES_DU 1366769249",
    "ALL_PHASE_DU_TOTAL 1367092080",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "7622225-7617447=4778",
    "1366769249-1366764471=4778",
    "1367092080-1367087302=4778",
    "28-28=0",
    "6-5=1",
    "22-23=-1",
    "2421+4664-2307=4778",
    "2421+11997+4664+1668659+117808+5816676=7622225",
    "2421+430722241+4664+929689528+117808+6232587=1366769249",
    "1366769249+322831=1367092080",
    "8473686016-8487600128=-13914112",
    "8473686016-8495206400=-21520384",
    "8473686016-8500531200=-26845184",
    "8473686016-8503881728=-30195712",
    "8473686016-8511963136=-38277120",
    "8473686016-8513777664=-40091648",
    "8473686016-8518135808=-44449792",
    "8473686016-8523534336=-49848320",
    "8473686016-8529780736=-56094720",
    "8473686016",
    "8487600128",
    "8495206400",
    "8500531200",
    "8503881728",
    "8511963136",
    "8513777664",
    "8518135808",
    "8523534336",
    "8529780736",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "41473",
    "16397",
    "15739",
    "4012",
    "18646",
    "2421",
    "2307",
    "4664",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "16.321",
    "17.825",
    "16.325",
    "16.358",
    "17.863",
    "16.362",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS65-AUDIT.md",
    "TMPIMAGE57-AUDIT.md",
    "tmp/phase-status60",
    "tmp/phase-assets65",
    "tmp/phase-devsess8",
    "tmp/phase-health79",
    "tmp/phase-push149",
    "tmp/phase-hangsynth52",
    "tmp/phase-release52",
    "tmp/phase-tmpimage58",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets64",
    "tmp/phase-hangsynth51",
    "tmp/phase-relrc1",
    "tmp/phase-tmpimage57",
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
