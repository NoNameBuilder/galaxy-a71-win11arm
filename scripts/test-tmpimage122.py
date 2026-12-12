#!/usr/bin/env python3
"""TMPIMAGE122 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE122-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage122")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 29",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7619555",
    "NONZERO_TOTAL_BYTES_DU 1366766579",
    "ALL_PHASE_DU_TOTAL 1367089410",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7619555-7678405=-58850",
    "1366766579-1366825429=-58850",
    "1367089410-1367148260=-58850",
    "29-31=-2",
    "7-8=-1",
    "22-23=-1",
    "11997+1668659+117808+5816676+2658+1387+370=7619555",
    "430722241+929689528+117808+6232587+2658+1387+370=1366766579",
    "1366766579+322831=1367089410",
    "7497332+117808=7615140",
    "1366644356+117808=1366762164",
    "2658+1387+370=4415",
    "42003+5378+10280+5604=63265",
    "4415-63265=-58850",
    "8106909696-8102637568=4272128",
    "8106909696-8110161920=-3252224",
    "8106909696-8110493696=-3584000",
    "8106909696-8109654016=-2744320",
    "8106909696-8118411264=-11501568",
    "8106909696-8114003968=-7094272",
    "8106909696-8113778688=-6868992",
    "8106909696",
    "8102637568",
    "8110161920",
    "8110493696",
    "8109654016",
    "8118411264",
    "8114003968",
    "8113778688",
    "DF_FREE_LIVE 8106909696",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "47490",
    "28227",
    "2658",
    "1387",
    "370",
    "4415",
    "63265",
    "4272128",
    "-3252224",
    "-3584000",
    "-2744320",
    "-11501568",
    "-7094272",
    "-6868992",
    "10.307",
    "10.183",
    "8.072",
    "10.929",
    "2026-12-12T06:01:11+02:00",
    "2026-12-11T06:01:11+02:00",
    "2026-12-12T06:01:12+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "14.424",
    "15.928",
    "14.428",
    "14.444",
    "15.949",
    "14.448",
    "14.475",
    "15.979",
    "14.479",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS119-AUDIT.md",
    "TMPIMAGE121-AUDIT.md",
    "tmp/phase-status103",
    "tmp/phase-release101",
    "tmp/phase-hangsynth94",
    "tmp/phase-health131",
    "tmp/phase-assets119",
    "tmp/phase-photorec18",
    "tmp/phase-push194",
    "tmp/phase-tmpimage122",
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
