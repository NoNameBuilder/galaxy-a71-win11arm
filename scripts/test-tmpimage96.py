#!/usr/bin/env python3
"""TMPIMAGE96 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE96-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage96")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 31",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 24",
    "NONZERO_TOTAL_BYTES_DEPTH2 7727293",
    "NONZERO_TOTAL_BYTES_DU 1366874317",
    "ALL_PHASE_DU_TOTAL 1367197148",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7727293-7631374=95919",
    "1366874317-1366778398=95919",
    "1367197148-1367101229=95919",
    "31-27=4",
    "7-6=1",
    "24-21=3",
    "2822+49409+59922=112153",
    "5728+10506=16234",
    "112153-16234=95919",
    "11997+1668659+2822+49409+117808+5816676+59922=7727293",
    "430722241+929689528+2822+49409+117808+6232587+59922=1366874317",
    "1366874317+322831=1367197148",
    "8254791680-8260595712=-5804032",
    "8254791680-8264593408=-9801728",
    "8254791680-8272564224=-17772544",
    "8254791680-8273416192=-18624512",
    "8254791680-8269012992=-14221312",
    "8254791680-8262897664=-8105984",
    "8254791680-8267870208=-13078528",
    "8254791680-8267149312=-12357632",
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
    "28631",
    "18405",
    "18202",
    "11837",
    "18291",
    "17756",
    "16802",
    "45781",
    "29714",
    "15455",
    "8652",
    "4027",
    "19882",
    "2822",
    "49409",
    "59922",
    "112153",
    "95919",
    "5728",
    "10506",
    "16234",
    "9.513",
    "9.389",
    "7.278",
    "2026-12-12T05:13:32+02:00",
    "2026-12-11T05:13:32+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "15.218",
    "16.722",
    "15.222",
    "15.244",
    "16.749",
    "15.248",
    "15.271",
    "16.775",
    "15.275",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS97-AUDIT.md",
    "TMPIMAGE95-AUDIT.md",
    "tmp/phase-status85",
    "tmp/phase-release78",
    "tmp/phase-hangsynth76",
    "tmp/phase-health107",
    "tmp/phase-assets97",
    "tmp/phase-stocksess14",
    "tmp/phase-push178",
    "tmp/phase-tmpimage96",
    "tmp/phase-tmpimage95",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-shafix66",
    "tmp/phase-status84",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 24(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 31(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 "
          "ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
