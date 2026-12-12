#!/usr/bin/env python3
"""TMPIMAGE157 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE157-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage157")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 28",
    "NONZERO_PHASE_DIRS_LIVE 5",
    "ZERO_PHASE_DIRS_LIVE 23",
    "NONZERO_TOTAL_BYTES_DEPTH2 7618257",
    "NONZERO_TOTAL_BYTES_DU 1366765281",
    "ALL_PHASE_DU_TOTAL 1367088112",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7618257-7648978=-30721",
    "1366765281-1366796002=-30721",
    "1367088112-1367118833=-30721",
    "28-31=-3",
    "5-6=-1",
    "23-25=-2",
    "3237+30601=33838",
    "3117-33838=-30721",
    "7648978-33838=7615140",
    "7615140+3117=7618257",
    "3117+11997+1668659+117808+5816676=7618257",
    "3117+430722241+929689528+117808+6232587=1366765281",
    "1366765281+322831=1367088112",
    "7497332+117808=7615140",
    "1366644356+117808=1366762164",
    "1366762164+3117=1366765281",
    "7893991424-7903961088=-9969664",
    "7893991424-7908208640=-14217216",
    "7893991424-7909314560=-15323136",
    "7893991424-7908319232=-14327808",
    "7893991424-7922634752=-28643328",
    "7893991424-7930617856=-36626432",
    "7893991424-7932739584=-38748160",
    "7893991424-7938396160=-44404736",
    "7893991424-7947882496=-53891072",
    "7893991424-7954300928=-60309504",
    "7893991424-7961772032=-67780608",
    "7893991424-7967043584=-73052160",
    "7893991424-7968624640=-74633216",
    "7893991424-7971840000=-77848576",
    "7893991424-7979261952=-85270528",
    "7893991424-7990595584=-96604160",
    "7893991424-7992934400=-98942976",
    "7893991424",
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
    "DF_FREE_LIVE 7893991424",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "3117",
    "33838",
    "-30721",
    "-9969664",
    "-14217216",
    "-15323136",
    "-14327808",
    "-28643328",
    "-36626432",
    "-38748160",
    "-44404736",
    "-53891072",
    "-60309504",
    "-67780608",
    "-73052160",
    "-74633216",
    "-77848576",
    "-85270528",
    "-96604160",
    "-98942976",
    "11.919",
    "11.296",
    "11.172",
    "9.062",
    "2026-12-12T07:00:34+02:00",
    "2026-12-11T07:00:34+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "13.434",
    "14.938",
    "13.438",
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
    "ASSETS151-AUDIT.md",
    "TMPIMAGE156-AUDIT.md",
    "tmp/phase-status126",
    "tmp/phase-release130",
    "tmp/phase-hangsynth115",
    "tmp/phase-shafix77",
    "tmp/phase-assets151",
    "tmp/phase-phoneready26",
    "tmp/phase-push216",
    "tmp/phase-release129",
    "tmp/phase-assets150",
    "tmp/phase-tmpimage157",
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
    r"NONZERO_PHASE_DIRS_LIVE 5(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 5 "
          "ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
