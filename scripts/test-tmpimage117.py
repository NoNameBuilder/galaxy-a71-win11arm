#!/usr/bin/env python3
"""TMPIMAGE117 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE117-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage117")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 30",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 23",
    "NONZERO_TOTAL_BYTES_DEPTH2 7645572",
    "NONZERO_TOTAL_BYTES_DU 1366792596",
    "ALL_PHASE_DU_TOTAL 1367115427",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7645572-7645683=-111",
    "1366792596-1366792707=-111",
    "1367115427-1367115538=-111",
    "30-28=2",
    "7-7=0",
    "23-21=2",
    "3309+5592=8901",
    "8901-9012=-111",
    "11997+1668659+117808+5816676=7615140",
    "430722241+929689528+117808+6232587=1366762164",
    "1366762164+322831=1367084995",
    "7497332+117808=7615140",
    "7615140+3309=7618449",
    "7618449+21672=7640121",
    "7640121+5451=7645572",
    "1366644356+117808=1366762164",
    "1366762164+3309=1366765473",
    "1366765473+21672=1366787145",
    "1366787145+5451=1366792596",
    "1366792596+322831=1367115427",
    "8135680000-8139096064=-3416064",
    "8135680000-8144433152=-8753152",
    "8135680000",
    "8139096064",
    "8144433152",
    "DF_FREE_LIVE 8135680000",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "3309",
    "21672",
    "5592",
    "9012",
    "16080",
    "5451",
    "8901",
    "-111",
    "-3416064",
    "-8753152",
    "28462",
    "16628",
    "42598",
    "27935",
    "19081",
    "25932",
    "13010",
    "20512",
    "44303",
    "10.110",
    "9.986",
    "7.875",
    "10.733",
    "0.037",
    "0.042",
    "0.036",
    "0.023",
    "0.002",
    "2026-12-12T05:49:23+02:00",
    "2026-12-11T05:49:23+02:00",
    "2026-12-12T05:49:24+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "14.620",
    "16.125",
    "14.624",
    "14.660",
    "16.164",
    "14.664",
    "14.697",
    "16.202",
    "14.701",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS114-AUDIT.md",
    "TMPIMAGE116-AUDIT.md",
    "tmp/phase-status100",
    "tmp/phase-release96",
    "tmp/phase-hangsynth90",
    "tmp/phase-health126",
    "tmp/phase-assets114",
    "tmp/phase-devsess19",
    "tmp/phase-push191",
    "tmp/phase-tmpimage117",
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
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 30(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 7 "
          "ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
