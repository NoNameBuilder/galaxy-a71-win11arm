#!/usr/bin/env python3
"""TMPIMAGE110 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE110-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage110")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 27",
    "NONZERO_PHASE_DIRS_LIVE 5",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7618694",
    "NONZERO_TOTAL_BYTES_DU 1366765718",
    "ALL_PHASE_DU_TOTAL 1367088549",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7618694-7653030=-34336",
    "1366765718-1366800054=-34336",
    "1367088549-1367122885=-34336",
    "27-27=0",
    "5-5=0",
    "22-22=0",
    "3554+0=3554",
    "0+37890=37890",
    "3554-37890=-34336",
    "11997+1668659+3554+117808+5816676=7618694",
    "3554+430722241+929689528+117808+6232587=1366765718",
    "1366765718+322831=1367088549",
    "8168878080-8172888064=-4009984",
    "8168878080-8177037312=-8159232",
    "8168878080-8185745408=-16867328",
    "8168878080-8195440640=-26562560",
    "8168878080",
    "8172888064",
    "8177037312",
    "8185745408",
    "8195440640",
    "DF_FREE_LIVE 8168878080",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "3554",
    "27835",
    "15904",
    "20277",
    "9320",
    "46690",
    "28834",
    "16210",
    "20482",
    "13211",
    "4135",
    "19353",
    "45064",
    "26886",
    "15971",
    "19514",
    "19312",
    "19726",
    "37890",
    "34336",
    "-34336",
    "-4009984",
    "9.888",
    "9.764",
    "7.653",
    "10.510",
    "2026-12-12T05:36:03+02:00",
    "2026-12-11T05:36:03+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "14.843",
    "16.347",
    "14.847",
    "14.864",
    "16.369",
    "14.868",
    "14.882",
    "16.386",
    "14.885",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS108-AUDIT.md",
    "TMPIMAGE109-AUDIT.md",
    "tmp/phase-status94",
    "tmp/phase-release90",
    "tmp/phase-hangsynth85",
    "tmp/phase-health119",
    "tmp/phase-assets108",
    "tmp/phase-phoneready17",
    "tmp/phase-push187",
    "tmp/phase-tmpimage110",
    "tmp/phase-tmpimage109",
    "tmp/phase-status93",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets109",
    "tmp/phase-hangsynth84",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 5(?!\d)",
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
        if fails:
            print(f"SEED_EXPECTED_FAIL fails={fails}")
            return 1
        print("SEED_UNEXPECTED_PASS")
        return 0
    fails = check(AUDIT) + live_fails()
    if fails:
        print(f"FAIL fails={fails}")
        return 1
    print("PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 5 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
