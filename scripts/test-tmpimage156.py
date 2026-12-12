#!/usr/bin/env python3
"""TMPIMAGE156 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE156-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage156")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 31",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 25",
    "NONZERO_TOTAL_BYTES_DEPTH2 7648978",
    "NONZERO_TOTAL_BYTES_DU 1366796002",
    "ALL_PHASE_DU_TOTAL 1367118833",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7648978-7652576=-3598",
    "1366796002-1366799600=-3598",
    "1367118833-1367122431=-3598",
    "31-31=0",
    "6-6=0",
    "25-25=0",
    "3237+30601=33838",
    "33838-37436=-3598",
    "30240+7196=37436",
    "7652576-37436=7615140",
    "7615140+33838=7648978",
    "3237+11997+1668659+117808+5816676+30601=7648978",
    "3237+430722241+929689528+117808+6232587+30601=1366796002",
    "1366796002+322831=1367118833",
    "7497332+117808=7615140",
    "1366644356+117808=1366762164",
    "1366762164+3237=1366765401",
    "1366765401+30601=1366796002",
    "7903961088-7908208640=-4247552",
    "7903961088-7909314560=-5353472",
    "7903961088-7908319232=-4358144",
    "7903961088-7922634752=-18673664",
    "7903961088-7930617856=-26656768",
    "7903961088-7932739584=-28778496",
    "7903961088-7938396160=-34435072",
    "7903961088-7947882496=-43921408",
    "7903961088-7954300928=-50339840",
    "7903961088-7961772032=-57810944",
    "7903961088-7967043584=-63082496",
    "7903961088-7968624640=-64663552",
    "7903961088-7971840000=-67878912",
    "7903961088-7979261952=-75300864",
    "7903961088-7990595584=-86634496",
    "7903961088-7992934400=-88973312",
    "7903961088",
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
    "DF_FREE_LIVE 7903961088",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "3237",
    "30601",
    "33838",
    "37436",
    "-3598",
    "-4247552",
    "-5353472",
    "-4358144",
    "-18673664",
    "-26656768",
    "-28778496",
    "-34435072",
    "-43921408",
    "-50339840",
    "-57810944",
    "-63082496",
    "-64663552",
    "-67878912",
    "-75300864",
    "-86634496",
    "-88973312",
    "11.894",
    "11.272",
    "11.148",
    "9.037",
    "2026-12-12T06:59:05+02:00",
    "2026-12-11T06:59:05+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "13.459",
    "14.963",
    "13.463",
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
    "ASSETS150-AUDIT.md",
    "TMPIMAGE155-AUDIT.md",
    "tmp/phase-status126",
    "tmp/phase-release129",
    "tmp/phase-hangsynth115",
    "tmp/phase-health153",
    "tmp/phase-assets150",
    "tmp/phase-photorec24",
    "tmp/phase-push216",
    "tmp/phase-status125",
    "tmp/phase-tmpimage156",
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
