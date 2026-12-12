#!/usr/bin/env python3
"""TMPIMAGE154 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE154-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage154")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 30",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 24",
    "NONZERO_TOTAL_BYTES_DEPTH2 7630007",
    "NONZERO_TOTAL_BYTES_DU 1366777031",
    "ALL_PHASE_DU_TOTAL 1367099862",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7630007-7731284=-101277",
    "1366777031-1366878308=-101277",
    "1367099862-1367201139=-101277",
    "30-31=-1",
    "6-9=-3",
    "24-22=2",
    "7671-3302=4369",
    "3506+46291+4370+58675=112842",
    "7731284-112842=7618442",
    "7618442+7196=7625638",
    "7625638+4369=7630007",
    "7196+11997+1668659+117808+5816676+7671=7630007",
    "7196+430722241+929689528+117808+6232587+7671=1366777031",
    "1366777031+322831=1367099862",
    "7497332+117808=7615140",
    "1366644356+117808=1366762164",
    "1366762164+7671=1366769835",
    "1366769835+7196=1366777031",
    "7909314560-7908319232=995328",
    "7909314560-7922634752=-13320192",
    "7909314560-7930617856=-21303296",
    "7909314560-7932739584=-23425024",
    "7909314560-7938396160=-29081600",
    "7909314560-7947882496=-38567936",
    "7909314560-7954300928=-44986368",
    "7909314560-7961772032=-52457472",
    "7909314560-7967043584=-57729024",
    "7909314560-7968624640=-59310080",
    "7909314560-7971840000=-62525440",
    "7909314560-7979261952=-69947392",
    "7909314560-7990595584=-81281024",
    "7909314560-7992934400=-83619840",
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
    "DF_FREE_LIVE 7909314560",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "-101277",
    "4369",
    "112842",
    "995328",
    "-13320192",
    "-21303296",
    "-23425024",
    "-29081600",
    "-38567936",
    "-44986368",
    "-52457472",
    "-57729024",
    "-59310080",
    "-62525440",
    "-69947392",
    "-81281024",
    "-83619840",
    "11.842",
    "11.219",
    "11.096",
    "8.985",
    "2026-12-12T06:55:57+02:00",
    "2026-12-11T06:55:57+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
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
    "ASSETS148-AUDIT.md",
    "TMPIMAGE153-AUDIT.md",
    "tmp/phase-status125",
    "tmp/phase-release127",
    "tmp/phase-hangsynth114",
    "tmp/phase-health151",
    "tmp/phase-assets148",
    "tmp/phase-stocksess26",
    "tmp/phase-push215",
    "tmp/phase-push212",
    "tmp/phase-tmpimage154",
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
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 "
          "ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
