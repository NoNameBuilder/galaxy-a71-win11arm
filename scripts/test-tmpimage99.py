#!/usr/bin/env python3
"""TMPIMAGE99 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE99-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage99")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 29",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7633920",
    "NONZERO_TOTAL_BYTES_DU 1366780944",
    "ALL_PHASE_DU_TOTAL 1367103775",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7633920-7641867=-7947",
    "1366780944-1366788891=-7947",
    "1367103775-1367111722=-7947",
    "29-29=0",
    "7-7=0",
    "22-22=0",
    "5425+17757+3545=26727",
    "2798+10805+5177=18780",
    "18780-26727=-7947",
    "2798+11997+1668659+117808+5816676+10805+5177=7633920",
    "2798+430722241+929689528+117808+6232587+10805+5177=1366780944",
    "1366780944+322831=1367103775",
    "8243363840-8242954240=409600",
    "8243363840-8245940224=-2576384",
    "8243363840-8254791680=-11427840",
    "8243363840-8260595712=-17231872",
    "8243363840-8264593408=-21229568",
    "8243363840-8272564224=-29200384",
    "8243363840-8273416192=-30052352",
    "8243363840-8269012992=-25649152",
    "8243363840-8262897664=-19533824",
    "8243363840-8267870208=-24506368",
    "8243363840-8267149312=-23785472",
    "8243363840-8247971840=-4608000",
    "8243363840-8245596160=-2232320",
    "8243363840-8245518336=-2154496",
    "8243363840-8241876992=1486848",
    "8243363840",
    "8242954240",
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
    "8247971840",
    "8245596160",
    "8245518336",
    "8241876992",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "51082",
    "47711",
    "28846",
    "28373",
    "15386",
    "16852",
    "20271",
    "18977",
    "13631",
    "13213",
    "3814",
    "19492",
    "19356",
    "19671",
    "8790",
    "11837",
    "5425",
    "2798",
    "10805",
    "5177",
    "26727",
    "18780",
    "9.573",
    "9.450",
    "7.339",
    "2026-12-12T05:17:11+02:00",
    "2026-12-11T05:17:11+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "15.157",
    "16.661",
    "15.161",
    "15.181",
    "16.685",
    "15.185",
    "15.199",
    "16.703",
    "15.203",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS99-AUDIT.md",
    "TMPIMAGE98-AUDIT.md",
    "tmp/phase-status86",
    "tmp/phase-release80",
    "tmp/phase-hangsynth78",
    "tmp/phase-health109",
    "tmp/phase-assets99",
    "tmp/phase-photorec13",
    "tmp/phase-push180",
    "tmp/phase-tmpimage99",
    "tmp/phase-tmpimage98",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-devsess15",
    "tmp/phase-health108",
    "tmp/phase-push179",
    "tmp/phase-status87",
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
