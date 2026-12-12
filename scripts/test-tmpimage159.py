#!/usr/bin/env python3
"""TMPIMAGE159 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE159-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage159")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 28",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7642682",
    "NONZERO_TOTAL_BYTES_DU 1366789706",
    "ALL_PHASE_DU_TOTAL 1367112537",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7642682-7626527=16155",
    "1366789706-1366773551=16155",
    "1367112537-1367096382=16155",
    "28-29=-1",
    "6-7=-1",
    "22-22=0",
    "23788+3754=27542",
    "3439+1711+6237=11387",
    "27542-11387=16155",
    "7626527-11387=7615140",
    "7615140+27542=7642682",
    "23788+11997+1668659+117808+5816676+3754=7642682",
    "23788+430722241+929689528+117808+6232587+3754=1366789706",
    "1366789706+322831=1367112537",
    "7497332+117808=7615140",
    "1366644356+117808=1366762164",
    "1366762164+23788+3754=1366789706",
    "7886258176-7891591168=-5332992",
    "7886258176-7893991424=-7733248",
    "7886258176-7903961088=-17702912",
    "7886258176-7908208640=-21950464",
    "7886258176-7909314560=-23056384",
    "7886258176-7908319232=-22061056",
    "7886258176-7922634752=-36376576",
    "7886258176-7930617856=-44359680",
    "7886258176-7932739584=-46481408",
    "7886258176-7938396160=-52137984",
    "7886258176-7947882496=-61624320",
    "7886258176-7954300928=-68042752",
    "7886258176-7961772032=-75513856",
    "7886258176-7967043584=-80785408",
    "7886258176-7968624640=-82366464",
    "7886258176-7971840000=-85581824",
    "7886258176-7979261952=-93003776",
    "7886258176-7990595584=-104337408",
    "7886258176-7992934400=-106676224",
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
    "DF_FREE_LIVE 7886258176",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "23788",
    "3754",
    "3439",
    "1711",
    "6237",
    "16155",
    "27542",
    "11387",
    "-5332992",
    "-7733248",
    "-17702912",
    "-21950464",
    "-23056384",
    "-22061056",
    "-36376576",
    "-44359680",
    "-46481408",
    "-52137984",
    "-61624320",
    "-68042752",
    "-75513856",
    "-80785408",
    "-82366464",
    "-85581824",
    "-93003776",
    "-104337408",
    "-106676224",
    "11.971",
    "11.348",
    "11.224",
    "9.113",
    "2026-12-12T07:03:40+02:00",
    "2026-12-11T07:03:40+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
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
    "ASSETS153-AUDIT.md",
    "TMPIMAGE158-AUDIT.md",
    "tmp/phase-status128",
    "tmp/phase-release132",
    "tmp/phase-hangsynth116",
    "tmp/phase-health155",
    "tmp/phase-assets153",
    "tmp/phase-stocksess27",
    "tmp/phase-push218",
    "tmp/phase-assets152",
    "tmp/phase-status127",
    "tmp/phase-push217",
    "tmp/phase-tmpimage159",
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
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
