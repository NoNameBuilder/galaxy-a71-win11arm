#!/usr/bin/env python3
"""TMPIMAGE95 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE95-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage95")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 27",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 21",
    "NONZERO_TOTAL_BYTES_DEPTH2 7631374",
    "NONZERO_TOTAL_BYTES_DU 1366778398",
    "ALL_PHASE_DU_TOTAL 1367101229",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7631374-7664611=-33237",
    "1366778398-1366811635=-33237",
    "1367101229-1367134466=-33237",
    "27-28=-1",
    "6-7=-1",
    "21-21=0",
    "2915+40828=43743",
    "10506-43743=-33237",
    "11997+1668659+10506+117808+5816676+5728=7631374",
    "430722241+929689528+10506+117808+6232587+5728=1366778398",
    "1366778398+322831=1367101229",
    "8260595712-8264593408=-3997696",
    "8260595712-8272564224=-11968512",
    "8260595712-8273416192=-12820480",
    "8260595712-8269012992=-8417280",
    "8260595712-8262897664=-2301952",
    "8260595712-8267870208=-7274496",
    "8260595712-8267149312=-6553600",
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
    "45781",
    "17756",
    "16802",
    "19882",
    "8652",
    "4027",
    "29714",
    "15455",
    "9286",
    "10506",
    "2915",
    "40828",
    "43743",
    "33237",
    "5728",
    "9.486",
    "9.362",
    "7.251",
    "2026-12-12T05:11:57+02:00",
    "2026-12-11T05:11:57+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "15.244",
    "16.749",
    "15.248",
    "15.271",
    "16.775",
    "15.275",
    "15.298",
    "16.802",
    "15.302",
    "15.258",
    "16.762",
    "15.262",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS96-AUDIT.md",
    "TMPIMAGE94-AUDIT.md",
    "tmp/phase-status84",
    "tmp/phase-release78",
    "tmp/phase-hangsynth75",
    "tmp/phase-health107",
    "tmp/phase-assets96",
    "tmp/phase-stockready13",
    "tmp/phase-push177",
    "tmp/phase-tmpimage95",
    "tmp/phase-tmpimage94",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets95",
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
    print("PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 6 "
          "ZERO_PHASE_DIRS_LIVE 21 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
