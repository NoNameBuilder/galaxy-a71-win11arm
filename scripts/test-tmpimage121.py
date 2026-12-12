#!/usr/bin/env python3
"""TMPIMAGE121 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE121-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage121")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 31",
    "NONZERO_PHASE_DIRS_LIVE 8",
    "ZERO_PHASE_DIRS_LIVE 23",
    "NONZERO_TOTAL_BYTES_DEPTH2 7678405",
    "NONZERO_TOTAL_BYTES_DU 1366825429",
    "ALL_PHASE_DU_TOTAL 1367148260",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7678405-7663192=15213",
    "1366825429-1366810216=15213",
    "1367148260-1367133047=15213",
    "31-29=2",
    "8-5=3",
    "23-24=-1",
    "11997+1668659+117808+5816676+42003+5378+10280+5604=7678405",
    "430722241+929689528+117808+6232587+42003+5378+10280+5604=1366825429",
    "1366825429+322831=1367148260",
    "7497332+117808=7615140",
    "1366644356+117808=1366762164",
    "42003+5378+5604=52985",
    "52985+10280-48052=15213",
    "8102637568-8110161920=-7524352",
    "8102637568-8110493696=-7856128",
    "8102637568-8109654016=-7016448",
    "8102637568-8118411264=-15773696",
    "8102637568-8114003968=-11366400",
    "8102637568-8113778688=-11141120",
    "8102637568",
    "8110161920",
    "8110493696",
    "8109654016",
    "8118411264",
    "8114003968",
    "8113778688",
    "DF_FREE_LIVE 8102637568",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "48052",
    "28594",
    "30870",
    "42003",
    "5378",
    "10280",
    "5604",
    "52985",
    "-7524352",
    "-7856128",
    "-7016448",
    "-15773696",
    "-11366400",
    "-11141120",
    "10.286",
    "10.162",
    "8.051",
    "10.909",
    "2026-12-12T05:59:57+02:00",
    "2026-12-11T05:59:57+02:00",
    "2026-12-12T05:59:58+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "14.444",
    "15.949",
    "14.448",
    "14.475",
    "15.979",
    "14.479",
    "14.507",
    "16.011",
    "14.511",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS118-AUDIT.md",
    "TMPIMAGE120-AUDIT.md",
    "tmp/phase-status103",
    "tmp/phase-release100",
    "tmp/phase-hangsynth94",
    "tmp/phase-health130",
    "tmp/phase-assets118",
    "tmp/phase-devsess20",
    "tmp/phase-push193",
    "tmp/phase-tmpimage121",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 23(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 8(?!\d)",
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
        # ponytail: census.py lives in SCRATCH; rmdir fails while present (by design, cleanup verified separately)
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
    print("PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 8 "
          "ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
