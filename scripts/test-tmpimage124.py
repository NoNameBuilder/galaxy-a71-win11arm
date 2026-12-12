#!/usr/bin/env python3
"""TMPIMAGE124 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE124-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage124")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 28",
    "NONZERO_PHASE_DIRS_LIVE 4",
    "ZERO_PHASE_DIRS_LIVE 24",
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
    "7615140-7635504=-20364",
    "1366762164-1366782528=-20364",
    "1367084995-1367105359=-20364",
    "28-29=-1",
    "4-7=-3",
    "24-22=2",
    "11997+1668659+117808+5816676=7615140",
    "430722241+929689528+117808+6232587=1366762164",
    "1366762164+322831=1367084995",
    "7497332+117808=7615140",
    "1366644356+117808=1366762164",
    "2643+1387+16334=20364",
    "0+0=0",
    "22379-22140=239",
    "8093765632-8096612352=-2846720",
    "8093765632-8106909696=-13144064",
    "8093765632-8102637568=-8871936",
    "8093765632-8110161920=-16396288",
    "8093765632-8110493696=-16728064",
    "8093765632-8109654016=-15888384",
    "8093765632-8118411264=-24645632",
    "8093765632-8114003968=-20238336",
    "8093765632-8113778688=-20013056",
    "8093765632-8099696640=-5931008",
    "8093765632-8097738752=-3973120",
    "8093765632",
    "8096612352",
    "8106909696",
    "8102637568",
    "8110161920",
    "8110493696",
    "8109654016",
    "8118411264",
    "8114003968",
    "8113778688",
    "8099696640",
    "8097738752",
    "DF_FREE_LIVE 8093765632",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "50187",
    "28274",
    "22379",
    "34031",
    "10055",
    "4331",
    "2643",
    "1387",
    "16334",
    "20364",
    "239",
    "-2846720",
    "-13144064",
    "-8871936",
    "-16396288",
    "-16728064",
    "-15888384",
    "-24645632",
    "-20238336",
    "-20013056",
    "-5931008",
    "-3973120",
    "10.356",
    "10.232",
    "8.121",
    "10.978",
    "2026-12-12T06:04:07+02:00",
    "2026-12-11T06:04:07+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "14.375",
    "15.879",
    "14.379",
    "14.405",
    "15.909",
    "14.409",
    "14.424",
    "15.928",
    "14.428",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS120-AUDIT.md",
    "TMPIMAGE123-AUDIT.md",
    "tmp/phase-status104",
    "tmp/phase-release102",
    "tmp/phase-hangsynth95",
    "tmp/phase-health131",
    "tmp/phase-assets120",
    "tmp/phase-phoneready20",
    "tmp/phase-push194",
    "tmp/phase-tmpimage124",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 24(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 4(?!\d)",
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
        if fails:
            print(f"SEED_EXPECTED_FAIL fails={fails}")
            return 1
        print("SEED_UNEXPECTED_PASS")
        return 0
    fails = check(AUDIT) + live_fails()
    if fails:
        print(f"FAIL fails={fails}")
        return 1
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 4 "
          "ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
