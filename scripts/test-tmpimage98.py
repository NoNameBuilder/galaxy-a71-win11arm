#!/usr/bin/env python3
"""TMPIMAGE98 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE98-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage98")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 29",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7641867",
    "NONZERO_TOTAL_BYTES_DU 1366788891",
    "ALL_PHASE_DU_TOTAL 1367111722",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7641867-7619323=22544",
    "1366788891-1366766347=22544",
    "1367111722-1367089178=22544",
    "29-29=0",
    "7-7=0",
    "22-22=0",
    "5425+3545=8970",
    "17757-1104=16653",
    "3039+40+0=3079",
    "5425+3545+16653=25623",
    "25623-3079=22544",
    "5425+11997+1668659+17757+117808+5816676+3545=7641867",
    "5425+430722241+929689528+17757+117808+6232587+3545=1366788891",
    "1366788891+322831=1367111722",
    "8242954240-8245940224=-2985984",
    "8242954240-8254791680=-11837440",
    "8242954240-8260595712=-17641472",
    "8242954240-8264593408=-21639168",
    "8242954240-8272564224=-29609984",
    "8242954240-8273416192=-30461952",
    "8242954240-8269012992=-26058752",
    "8242954240-8262897664=-19943424",
    "8242954240-8267870208=-24915968",
    "8242954240-8267149312=-24195072",
    "8242954240-8247971840=-5017600",
    "8242954240-8245596160=-2641920",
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
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "47711",
    "28373",
    "16653",
    "18977",
    "19356",
    "19676",
    "18202",
    "18405",
    "4176",
    "8790",
    "11837",
    "5425",
    "3545",
    "17757",
    "8970",
    "3079",
    "25623",
    "22544",
    "3039",
    "9.549",
    "9.425",
    "7.315",
    "2026-12-12T05:15:44+02:00",
    "2026-12-11T05:15:44+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "15.181",
    "16.685",
    "15.185",
    "15.199",
    "16.703",
    "15.203",
    "15.218",
    "16.722",
    "15.222",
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
    "TMPIMAGE97-AUDIT.md",
    "tmp/phase-status86",
    "tmp/phase-release80",
    "tmp/phase-hangsynth77",
    "tmp/phase-health108",
    "tmp/phase-assets98",
    "tmp/phase-devsess15",
    "tmp/phase-push179",
    "tmp/phase-tmpimage98",
    "tmp/phase-tmpimage97",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-pitgate13",
    "tmp/phase-push178",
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
