#!/usr/bin/env python3
"""TMPIMAGE119 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE119-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage119")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 26",
    "NONZERO_PHASE_DIRS_LIVE 4",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7615140",
    "NONZERO_TOTAL_BYTES_DU 1366762164",
    "ALL_PHASE_DU_TOTAL 1367084995",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7615140-7615140=0",
    "1366762164-1366762164=0",
    "1367084995-1367084995=0",
    "26-27=-1",
    "4-4=0",
    "22-23=-1",
    "11997+1668659+117808+5816676=7615140",
    "430722241+929689528+117808+6232587=1366762164",
    "1366762164+322831=1367084995",
    "7497332+117808=7615140",
    "1366644356+117808=1366762164",
    "8118411264-8119898112=-1486848",
    "8118411264-8120250368=-1839104",
    "8118411264-8120197120=-1785856",
    "8118411264-8135680000=-17268736",
    "8118411264-8139096064=-20684800",
    "8118411264-8129691648=-11280384",
    "8118411264",
    "8119898112",
    "8120250368",
    "8120197120",
    "8135680000",
    "8139096064",
    "8129691648",
    "DF_FREE_LIVE 8118411264",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "45560",
    "19845",
    "28846",
    "9370",
    "-1486848",
    "-1839104",
    "-1785856",
    "-17268736",
    "-20684800",
    "-11280384",
    "10.223",
    "10.100",
    "7.989",
    "10.846",
    "2026-12-12T05:56:11+02:00",
    "2026-12-11T05:56:11+02:00",
    "2026-12-12T05:56:12+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "14.507",
    "16.011",
    "14.511",
    "14.543",
    "16.048",
    "14.547",
    "14.620",
    "16.125",
    "14.624",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS116-AUDIT.md",
    "TMPIMAGE118-AUDIT.md",
    "tmp/phase-status101",
    "tmp/phase-release99",
    "tmp/phase-hangsynth92",
    "tmp/phase-health129",
    "tmp/phase-assets116",
    "tmp/phase-stockready18",
    "tmp/phase-push192",
    "tmp/phase-tmpimage119",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 4(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 26(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 26 NONZERO_PHASE_DIRS_LIVE 4 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
