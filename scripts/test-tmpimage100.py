#!/usr/bin/env python3
"""TMPIMAGE100 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE100-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage100")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 28",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 21",
    "NONZERO_TOTAL_BYTES_DEPTH2 7670892",
    "NONZERO_TOTAL_BYTES_DU 1366817916",
    "ALL_PHASE_DU_TOTAL 1367140747",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7670892-7633920=36972",
    "1366817916-1366780944=36972",
    "1367140747-1367103775=36972",
    "28-29=-1",
    "7-7=0",
    "21-22=-1",
    "2798+10805=13603",
    "3912+46663=50575",
    "50575-13603=36972",
    "3912+11997+1668659+46663+117808+5816676+5177=7670892",
    "3912+430722241+929689528+46663+117808+6232587+5177=1366817916",
    "1366817916+322831=1367140747",
    "8227926016-8243363840=-15437824",
    "8227926016-8242954240=-15028224",
    "8227926016-8245940224=-18014208",
    "8227926016-8254791680=-26865664",
    "8227926016-8260595712=-32669696",
    "8227926016-8264593408=-36667392",
    "8227926016-8272564224=-44638208",
    "8227926016-8273416192=-45490176",
    "8227926016-8269012992=-41086976",
    "8227926016-8262897664=-34971648",
    "8227926016-8267870208=-39944192",
    "8227926016-8267149312=-39223296",
    "8227926016-8247971840=-20045824",
    "8227926016-8245596160=-17670144",
    "8227926016-8245518336=-17592320",
    "8227926016-8241876992=-13950976",
    "8227926016-8238333952=-10407936",
    "8227926016-8232910848=-4984832",
    "8227926016",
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
    "8238333952",
    "8232910848",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "52229",
    "51082",
    "28360",
    "28846",
    "14921",
    "15386",
    "21273",
    "20271",
    "9269",
    "3896",
    "3814",
    "20230",
    "19492",
    "13631",
    "3912",
    "46663",
    "5177",
    "13603",
    "50575",
    "36972",
    "9.599",
    "9.475",
    "7.364",
    "2026-12-12T05:18:43+02:00",
    "2026-12-11T05:18:43+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "15.132",
    "16.636",
    "15.136",
    "15.157",
    "16.661",
    "15.161",
    "15.181",
    "16.685",
    "15.185",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS100-AUDIT.md",
    "TMPIMAGE99-AUDIT.md",
    "tmp/phase-status87",
    "tmp/phase-release81",
    "tmp/phase-hangsynth78",
    "tmp/phase-health110",
    "tmp/phase-assets100",
    "tmp/phase-phoneready15",
    "tmp/phase-push180",
    "tmp/phase-tmpimage100",
    "tmp/phase-tmpimage99",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets99",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 21(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 7 "
          "ZERO_PHASE_DIRS_LIVE 21 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
