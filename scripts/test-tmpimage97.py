#!/usr/bin/env python3
"""TMPIMAGE97 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE97-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage97")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 29",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7619323",
    "NONZERO_TOTAL_BYTES_DU 1366766347",
    "ALL_PHASE_DU_TOTAL 1367089178",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7619323-7727293=-107970",
    "1366766347-1366874317=-107970",
    "1367089178-1367197148=-107970",
    "29-31=-2",
    "7-7=0",
    "22-24=-2",
    "3039+1104+40=4183",
    "2822+49409+59922=112153",
    "4183-112153=-107970",
    "3039+11997+1668659+1104+117808+5816676+40=7619323",
    "3039+430722241+929689528+1104+117808+6232587+40=1366766347",
    "1366766347+322831=1367089178",
    "8245940224-8254791680=-8851456",
    "8245940224-8260595712=-14655488",
    "8245940224-8264593408=-18653184",
    "8245940224-8272564224=-26624000",
    "8245940224-8273416192=-27475968",
    "8245940224-8269012992=-23072768",
    "8245940224-8262897664=-16957440",
    "8245940224-8267870208=-21929984",
    "8245940224-8267149312=-21209088",
    "8245940224",
    "8254791680",
    "8260595712",
    "8264593408",
    "8272564224",
    "8273416192",
    "8269012992",
    "8262897664",
    "8267870208",
    "8267149312",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "47711",
    "28489",
    "8790",
    "19676",
    "18202",
    "17756",
    "16802",
    "45781",
    "28631",
    "18405",
    "11837",
    "4027",
    "18291",
    "3039",
    "1104",
    "4183",
    "112153",
    "-107970",
    "2822",
    "49409",
    "59922",
    "9.532",
    "9.408",
    "7.297",
    "2026-12-12T05:14:41+02:00",
    "2026-12-11T05:14:41+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "15.199",
    "16.703",
    "15.203",
    "15.218",
    "16.722",
    "15.222",
    "15.244",
    "16.749",
    "15.248",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS98-AUDIT.md",
    "TMPIMAGE96-AUDIT.md",
    "tmp/phase-status85",
    "tmp/phase-release79",
    "tmp/phase-hangsynth77",
    "tmp/phase-health108",
    "tmp/phase-assets98",
    "tmp/phase-pitgate13",
    "tmp/phase-push178",
    "tmp/phase-tmpimage97",
    "tmp/phase-tmpimage96",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets97",
    "tmp/phase-stocksess14",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 29(?!\d)",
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
        # ponytail: rmdir fails while census.py present; lane cleanup removes it
        if fails:
            print(f"SEED_EXPECTED_FAIL fails={fails}")
            return 1
        print("SEED_UNEXPECTED_PASS")
        return 0
    fails = check(AUDIT) + live_fails()
    if fails:
        print(f"FAIL fails={fails}")
        return 1
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
