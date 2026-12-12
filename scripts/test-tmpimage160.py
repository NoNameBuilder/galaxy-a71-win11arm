#!/usr/bin/env python3
"""TMPIMAGE160 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE160-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage160")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 29",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 23",
    "NONZERO_TOTAL_BYTES_DEPTH2 7618437",
    "NONZERO_TOTAL_BYTES_DU 1366765461",
    "ALL_PHASE_DU_TOTAL 1367088292",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7618437-7642682=-24245",
    "1366765461-1366789706=-24245",
    "1367088292-1367112537=-24245",
    "29-28=1",
    "6-6=0",
    "23-22=1",
    "23788+3754=27542",
    "3025+272=3297",
    "27542-3297=24245",
    "7642682-27542=7615140",
    "7615140+3297=7618437",
    "3025+11997+1668659+117808+5816676+272=7618437",
    "3025+430722241+929689528+117808+6232587+272=1366765461",
    "1366765461+322831=1367088292",
    "7497332+117808=7615140",
    "1366644356+117808=1366762164",
    "1366762164+3025+272=1366765461",
    "7876366336-7886258176=-9891840",
    "7876366336-7891591168=-15224832",
    "7876366336-7893991424=-17625088",
    "7876366336-7903961088=-27594752",
    "7876366336-7908208640=-31842304",
    "7876366336-7909314560=-32948224",
    "7876366336-7908319232=-31952896",
    "7876366336-7922634752=-46268416",
    "7876366336-7930617856=-54251520",
    "7876366336-7932739584=-56373248",
    "7876366336-7938396160=-62029824",
    "7876366336-7947882496=-71516160",
    "7876366336-7954300928=-77934592",
    "7876366336-7961772032=-85405696",
    "7876366336-7967043584=-90677248",
    "7876366336-7968624640=-92258304",
    "7876366336-7971840000=-95473664",
    "7876366336-7979261952=-102895616",
    "7876366336-7990595584=-114229248",
    "7876366336-7992934400=-116568064",
    "7876366336",
    "7886258176",
    "7891591168",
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
    "DF_FREE_LIVE 7876366336",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "3025",
    "272",
    "23788",
    "3754",
    "24245",
    "27542",
    "3297",
    "-9891840",
    "-15224832",
    "-17625088",
    "-27594752",
    "-31842304",
    "-32948224",
    "-31952896",
    "-46268416",
    "-54251520",
    "-56373248",
    "-62029824",
    "-71516160",
    "-77934592",
    "-85405696",
    "-90677248",
    "-92258304",
    "-95473664",
    "-102895616",
    "-114229248",
    "-116568064",
    "11.994",
    "11.372",
    "11.248",
    "9.137",
    "2026-12-12T07:05:05+02:00",
    "2026-12-11T07:05:05+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "13.359",
    "14.863",
    "13.363",
    "13.383",
    "14.887",
    "13.386",
    "13.409",
    "14.913",
    "13.413",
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
    "ASSETS154-AUDIT.md",
    "TMPIMAGE159-AUDIT.md",
    "tmp/phase-status128",
    "tmp/phase-release133",
    "tmp/phase-hangsynth117",
    "tmp/phase-health156",
    "tmp/phase-assets154",
    "tmp/phase-pitgate24",
    "tmp/phase-push218",
    "tmp/phase-assets153",
    "tmp/phase-release132",
    "tmp/phase-tmpimage160",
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
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 "
          "ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
