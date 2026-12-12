#!/usr/bin/env python3
"""TMPIMAGE148 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE148-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage148")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 29",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7628191",
    "NONZERO_TOTAL_BYTES_DU 1366775215",
    "ALL_PHASE_DU_TOTAL 1367098046",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7628191-7711954=-83763",
    "1366775215-1366858978=-83763",
    "1367098046-1367181809=-83763",
    "29-31=-2",
    "7-8=-1",
    "22-23=-1",
    "26186+44738+4912+20978=96814",
    "3039+4505+5507=13051",
    "13051-96814=-83763",
    "7711954-96814=7615140",
    "7615140+13051=7628191",
    "3039+11997+1668659+117808+5816676+4505+5507=7628191",
    "3039+430722241+929689528+117808+6232587+4505+5507=1366775215",
    "1366775215+322831=1367098046",
    "7497332+117808=7615140",
    "7615140+0=7615140",
    "1366644356+117808=1366762164",
    "7947882496-7954300928=-6418432",
    "7947882496-7961772032=-13889536",
    "7947882496-7967043584=-19161088",
    "7947882496-7968624640=-20742144",
    "7947882496-7971840000=-23957504",
    "7947882496-7979261952=-31379456",
    "7947882496-7990595584=-42713088",
    "7947882496-7992934400=-45051904",
    "7947882496",
    "7954300928",
    "7961772032",
    "7967043584",
    "7968624640",
    "7971840000",
    "7979261952",
    "7990595584",
    "7992934400",
    "DF_FREE_LIVE 7947882496",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "-83763",
    "96814",
    "13051",
    "3039",
    "4505",
    "5507",
    "26186",
    "44738",
    "4912",
    "20978",
    "7615140",
    "-6418432",
    "-13889536",
    "-19161088",
    "-20742144",
    "-23957504",
    "-31379456",
    "-42713088",
    "-45051904",
    "11.068",
    "10.944",
    "8.833",
    "11.690",
    "2026-12-12T06:46:50+02:00",
    "2026-12-11T06:46:50+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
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
    "ASSETS144-AUDIT.md",
    "TMPIMAGE147-AUDIT.md",
    "tmp/phase-status121",
    "tmp/phase-release121",
    "tmp/phase-hangsynth110",
    "tmp/phase-shafix75",
    "tmp/phase-assets144",
    "tmp/phase-stockready26",
    "tmp/phase-push211",
    "tmp/phase-push210",
    "tmp/phase-tmpimage148",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-release122",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
