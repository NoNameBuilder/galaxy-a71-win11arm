#!/usr/bin/env python3
"""TMPIMAGE155 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE155-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage155")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 31",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 25",
    "NONZERO_TOTAL_BYTES_DEPTH2 7652576",
    "NONZERO_TOTAL_BYTES_DU 1366799600",
    "ALL_PHASE_DU_TOTAL 1367122431",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7652576-7630007=22569",
    "1366799600-1366777031=22569",
    "1367122431-1367099862=22569",
    "31-30=1",
    "6-6=0",
    "25-24=1",
    "30240-7671=22569",
    "7630007-7671=7622336",
    "7622336+30240=7652576",
    "30240+11997+1668659+117808+5816676+7196=7652576",
    "30240+430722241+929689528+117808+6232587+7196=1366799600",
    "1366799600+322831=1367122431",
    "7497332+117808=7615140",
    "1366644356+117808=1366762164",
    "1366762164+30240=1366792404",
    "1366792404+7196=1366799600",
    "7908208640-7909314560=-1105920",
    "7908208640-7908319232=-110592",
    "7908208640-7922634752=-14426112",
    "7908208640-7930617856=-22409216",
    "7908208640-7932739584=-24530944",
    "7908208640-7938396160=-30187520",
    "7908208640-7947882496=-39673856",
    "7908208640-7954300928=-46092288",
    "7908208640-7961772032=-53563392",
    "7908208640-7967043584=-58834944",
    "7908208640-7968624640=-60416000",
    "7908208640-7971840000=-63631360",
    "7908208640-7979261952=-71053312",
    "7908208640-7990595584=-82386944",
    "7908208640-7992934400=-84725760",
    "7908208640",
    "7909314560",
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
    "DF_FREE_LIVE 7908208640",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "30240",
    "22569",
    "-1105920",
    "-110592",
    "-14426112",
    "-22409216",
    "-24530944",
    "-30187520",
    "-39673856",
    "-46092288",
    "-53563392",
    "-58834944",
    "-60416000",
    "-63631360",
    "-71053312",
    "-82386944",
    "-84725760",
    "11.863",
    "11.241",
    "11.117",
    "9.006",
    "2026-12-12T06:57:12+02:00",
    "2026-12-11T06:57:12+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "13.490",
    "14.994",
    "13.494",
    "13.511",
    "15.015",
    "13.515",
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
    "ASSETS149-AUDIT.md",
    "TMPIMAGE154-AUDIT.md",
    "tmp/phase-status125",
    "tmp/phase-release128",
    "tmp/phase-hangsynth114",
    "tmp/phase-health152",
    "tmp/phase-assets149",
    "tmp/phase-devsess26",
    "tmp/phase-push216",
    "tmp/phase-push215",
    "tmp/phase-tmpimage155",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 25(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 6 "
          "ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
