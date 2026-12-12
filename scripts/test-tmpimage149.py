#!/usr/bin/env python3
"""TMPIMAGE149 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE149-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage149")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 29",
    "NONZERO_PHASE_DIRS_LIVE 5",
    "ZERO_PHASE_DIRS_LIVE 24",
    "NONZERO_TOTAL_BYTES_DEPTH2 7637210",
    "NONZERO_TOTAL_BYTES_DU 1366784234",
    "ALL_PHASE_DU_TOTAL 1367107065",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7637210-7628191=9019",
    "1366784234-1366775215=9019",
    "1367107065-1367098046=9019",
    "29-29=0",
    "5-7=-2",
    "24-22=2",
    "3039+4505+5507=13051",
    "22070-13051=9019",
    "7628191-13051=7615140",
    "7615140+22070=7637210",
    "22070+11997+1668659+117808+5816676=7637210",
    "22070+430722241+929689528+117808+6232587=1366784234",
    "1366784234+322831=1367107065",
    "7497332+117808=7615140",
    "7615140+22070=7637210",
    "1366644356+117808=1366762164",
    "7938396160-7947882496=-9486336",
    "7938396160-7954300928=-15904768",
    "7938396160-7961772032=-23375872",
    "7938396160-7967043584=-28647424",
    "7938396160-7968624640=-30228480",
    "7938396160-7971840000=-33443840",
    "7938396160-7979261952=-40865792",
    "7938396160-7990595584=-52199424",
    "7938396160-7992934400=-54538240",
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
    "DF_FREE_LIVE 7938396160",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "9019",
    "13051",
    "22070",
    "3039",
    "4505",
    "5507",
    "7615140",
    "-9486336",
    "-15904768",
    "-23375872",
    "-28647424",
    "-30228480",
    "-33443840",
    "-40865792",
    "-52199424",
    "-54538240",
    "11.094",
    "10.970",
    "8.859",
    "11.717",
    "2026-12-12T06:48:26+02:00",
    "2026-12-11T06:48:26+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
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
    "ASSETS145-AUDIT.md",
    "TMPIMAGE148-AUDIT.md",
    "tmp/phase-status122",
    "tmp/phase-release123",
    "tmp/phase-hangsynth111",
    "tmp/phase-health148",
    "tmp/phase-assets145",
    "tmp/phase-stocksess25",
    "tmp/phase-push212",
    "tmp/phase-push211",
    "tmp/phase-tmpimage149",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-stockready27",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 24(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 5(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 "
          "ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
