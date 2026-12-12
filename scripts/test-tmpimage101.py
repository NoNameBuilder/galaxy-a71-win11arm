#!/usr/bin/env python3
"""TMPIMAGE101 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE101-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage101")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 28",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7624216",
    "NONZERO_TOTAL_BYTES_DU 1366771240",
    "ALL_PHASE_DU_TOTAL 1367094071",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7624216-7670892=-46676",
    "1366771240-1366817916=-46676",
    "1367094071-1367140747=-46676",
    "28-28=0",
    "6-7=-1",
    "22-21=1",
    "3912+46663+5177=55752",
    "3927+5149=9076",
    "9076-55752=-46676",
    "3927+5149+11997+1668659+117808+5816676=7624216",
    "3927+5149+430722241+929689528+117808+6232587=1366771240",
    "1366771240+322831=1367094071",
    "8217399296-8227926016=-10526720",
    "8217399296-8243363840=-25964544",
    "8217399296-8242954240=-25554944",
    "8217399296-8245940224=-28540928",
    "8217399296-8254791680=-37392384",
    "8217399296-8260595712=-43196416",
    "8217399296-8264593408=-47194112",
    "8217399296-8272564224=-55164928",
    "8217399296-8273416192=-56016896",
    "8217399296",
    "8227926016",
    "8243363840",
    "8242954240",
    "8245940224",
    "8254791680",
    "8260595712",
    "8264593408",
    "8272564224",
    "8273416192",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "28768",
    "16213",
    "21936",
    "9207",
    "52461",
    "28360",
    "14921",
    "21273",
    "9269",
    "3896",
    "19829",
    "20230",
    "3927",
    "5149",
    "3912",
    "46663",
    "5177",
    "55752",
    "9076",
    "-46676",
    "9.637",
    "9.512",
    "7.402",
    "2026-12-12T05:20:58+02:00",
    "2026-12-11T05:20:58+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "15.094",
    "16.598",
    "15.098",
    "15.132",
    "16.636",
    "15.136",
    "15.157",
    "16.661",
    "15.161",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS101",
    "TMPIMAGE100-AUDIT.md",
    "tmp/phase-status88",
    "tmp/phase-release82",
    "tmp/phase-hangsynth79",
    "tmp/phase-health111",
    "tmp/phase-assets101",
    "tmp/phase-stockready14",
    "tmp/phase-push181",
    "tmp/phase-tmpimage101",
    "tmp/phase-tmpimage100",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets100",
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
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
