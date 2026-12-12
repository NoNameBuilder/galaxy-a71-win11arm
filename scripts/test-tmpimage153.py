#!/usr/bin/env python3
"""TMPIMAGE153 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE153-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage153")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 31",
    "NONZERO_PHASE_DIRS_LIVE 9",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7731284",
    "NONZERO_TOTAL_BYTES_DU 1366878308",
    "ALL_PHASE_DU_TOTAL 1367201139",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7731284-7644037=87247",
    "1366878308-1366791061=87247",
    "1367201139-1367113892=87247",
    "31-28=3",
    "9-6=3",
    "22-22=0",
    "58675-6006=52669",
    "3506+46291+3302+4370=57469",
    "7644037+57469=7701506",
    "7701506-22891=7678615",
    "7678615+52669=7731284",
    "3506+46291+11997+1668659+117808+5816676+3302+4370+58675=7731284",
    "3506+46291+430722241+929689528+117808+6232587+3302+4370+58675=1366878308",
    "1366878308+322831=1367201139",
    "7497332+117808=7615140",
    "1366644356+117808=1366762164",
    "1366762164+3302=1366765466",
    "1366765466+4370=1366769836",
    "1366769836+58675=1366828511",
    "1366828511+3506=1366832017",
    "1366832017+46291=1366878308",
    "7908319232-7922634752=-14315520",
    "7908319232-7930617856=-22298624",
    "7908319232-7932739584=-24420352",
    "7908319232-7938396160=-30076928",
    "7908319232-7947882496=-39563264",
    "7908319232-7954300928=-45981696",
    "7908319232-7961772032=-53452800",
    "7908319232-7967043584=-58724352",
    "7908319232-7968624640=-60305408",
    "7908319232-7971840000=-63520768",
    "7908319232-7979261952=-70942720",
    "7908319232-7990595584=-82276352",
    "7908319232-7992934400=-84615168",
    "7908319232",
    "7922634752",
    "7930617856",
    "7932739584",
    "7938396160",
    "7947882496",
    "7954300928",
    "7961772032",
    "7967043584",
    "7968624640",
    "7971840000",
    "7979261952",
    "7990595584",
    "7992934400",
    "DF_FREE_LIVE 7908319232",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "87247",
    "52669",
    "57469",
    "-14315520",
    "-22298624",
    "-24420352",
    "-30076928",
    "-39563264",
    "-45981696",
    "-53452800",
    "-58724352",
    "-60305408",
    "-63520768",
    "-70942720",
    "-82276352",
    "-84615168",
    "11.811",
    "11.189",
    "11.065",
    "8.954",
    "2026-12-12T06:54:06+02:00",
    "2026-12-11T06:54:06+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "13.542",
    "15.046",
    "13.546",
    "13.565",
    "15.069",
    "13.569",
    "13.590",
    "15.094",
    "13.594",
    "13.616",
    "15.120",
    "13.620",
    "13.636",
    "15.140",
    "13.640",
    "13.663",
    "15.167",
    "13.667",
    "13.691",
    "15.196",
    "13.695",
    "13.714",
    "15.218",
    "13.718",
    "13.739",
    "15.243",
    "13.742",
    "13.761",
    "15.266",
    "13.765",
    "13.784",
    "15.289",
    "13.788",
    "13.812",
    "15.316",
    "13.816",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS148-AUDIT.md",
    "TMPIMAGE152-AUDIT.md",
    "tmp/phase-status124",
    "tmp/phase-release126",
    "tmp/phase-hangsynth113",
    "tmp/phase-health150",
    "tmp/phase-assets148",
    "tmp/phase-phoneready25",
    "tmp/phase-push214",
    "tmp/phase-push215",
    "tmp/phase-push212",
    "tmp/phase-tmpimage153",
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
    r"NONZERO_PHASE_DIRS_LIVE 9(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 9 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
