#!/usr/bin/env python3
"""TMPIMAGE49 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE49-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage49")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 27",
    "NONZERO_PHASE_DIRS_LIVE 4",
    "ZERO_PHASE_DIRS_LIVE 23",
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
    "7615140-7654556=-39416",
    "1366762164-1366801580=-39416",
    "1367084995-1367124411=-39416",
    "27-28=-1",
    "4-6=-2",
    "23-22=1",
    "-33443-5973=-39416",
    "1668659+11997+5816676+117808=7615140",
    "929689528+430722241+6232587+117808=1366762164",
    "1366762164+322831=1367084995",
    "8529780736-8536588288=-6807552",
    "8529780736-8537591808=-7811072",
    "8529780736-8535408640=-5627904",
    "8529780736-8544321536=-14540800",
    "8529780736-8545660928=-15880192",
    "8529780736-8543604736=-13824000",
    "8529780736-8548651008=-18870272",
    "8529780736-8525123584=4657152",
    "8529780736-8547790848=-18010112",
    "8529780736-8962940928=-433160192",
    "8529780736",
    "8536588288",
    "8537591808",
    "8535408640",
    "8544321536",
    "8545660928",
    "8543604736",
    "8548651008",
    "8525123584",
    "8547790848",
    "8956813312",
    "8962940928",
    "8961400832",
    "8960757760",
    "8968187904",
    "8974204928",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "33443",
    "5973",
    "3766",
    "35068",
    "16926",
    "7707",
    "18202",
    "14370",
    "47010",
    "34135",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "16.595",
    "18.100",
    "16.599",
    "16.628",
    "18.132",
    "16.632",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS56-AUDIT.md",
    "TMPIMAGE48-AUDIT.md",
    "tmp/phase-push141",
    "tmp/phase-status54",
    "tmp/phase-release45",
    "tmp/phase-hangsynth46",
    "tmp/phase-assets56",
    "tmp/phase-phoneready6",
    "tmp/phase-health74",
    "tmp/phase-tmpimage49",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-status53",
    "tmp/phase-tmpimage48",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 23(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 4(?!\d)",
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
        os.remove(seed)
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
    print("PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 4 "
          "ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
