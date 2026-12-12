#!/usr/bin/env python3
"""TMPIMAGE151 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE151-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage151")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 28",
    "NONZERO_PHASE_DIRS_LIVE 5",
    "ZERO_PHASE_DIRS_LIVE 23",
    "NONZERO_TOTAL_BYTES_DEPTH2 7615181",
    "NONZERO_TOTAL_BYTES_DU 1366762205",
    "ALL_PHASE_DU_TOTAL 1367085036",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7615181-7639773=-24592",
    "1366762205-1366786797=-24592",
    "1367085036-1367109628=-24592",
    "28-27=1",
    "5-5=0",
    "23-22=1",
    "41-24633=-24592",
    "7639773-24633=7615140",
    "7615140+41=7615181",
    "41+11997+1668659+117808+5816676=7615181",
    "41+430722241+929689528+117808+6232587=1366762205",
    "1366762205+322831=1367085036",
    "7497332+117808=7615140",
    "1366644356+117808=1366762164",
    "1366762164+41=1366762205",
    "7930617856-7932739584=-2121728",
    "7930617856-7938396160=-7778304",
    "7930617856-7947882496=-17264640",
    "7930617856-7954300928=-23683072",
    "7930617856-7961772032=-31154176",
    "7930617856-7967043584=-36425728",
    "7930617856-7968624640=-38006784",
    "7930617856-7971840000=-41222144",
    "7930617856-7979261952=-48644096",
    "7930617856-7990595584=-59977728",
    "7930617856-7992934400=-62316544",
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
    "DF_FREE_LIVE 7930617856",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "-24592",
    "24633",
    "7615140",
    "-2121728",
    "-7778304",
    "-17264640",
    "-23683072",
    "-31154176",
    "-36425728",
    "-38006784",
    "-41222144",
    "-48644096",
    "-59977728",
    "-62316544",
    "11.140",
    "11.016",
    "8.905",
    "11.763",
    "2026-12-12T06:51:12+02:00",
    "2026-12-11T06:51:12+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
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
    "ASSETS146-AUDIT.md",
    "TMPIMAGE150-AUDIT.md",
    "tmp/phase-status123",
    "tmp/phase-release124",
    "tmp/phase-hangsynth112",
    "tmp/phase-health149",
    "tmp/phase-assets146",
    "tmp/phase-devsess25",
    "tmp/phase-push213",
    "tmp/phase-push212",
    "tmp/phase-tmpimage151",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-push214",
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
        # ponytail: seed cleanup must not delete census.py in scratch during pre-cleanup run;
        # only rmdir if empty (same guard as 150 harness: fails if census.py present, dir remains)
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
