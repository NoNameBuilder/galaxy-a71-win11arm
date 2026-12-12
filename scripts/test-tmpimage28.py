#!/usr/bin/env python3
"""TMPIMAGE28 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE28-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage28")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 28",
    "NONZERO_PHASE_DIRS_LIVE 4",
    "ZERO_PHASE_DIRS_LIVE 24",
    "NONZERO_TOTAL_BYTES_DEPTH2 7615140",
    "NONZERO_TOTAL_BYTES_DU 1366762164",
    "ALL_PHASE_DU_TOTAL 1367084995",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "7615140-7653073=-37933",
    "1366762164-1366800097=-37933",
    "1367084995-1367122928=-37933",
    "0-31776-6157=-37933",
    "28-28=0",
    "4-6=-2",
    "24-22=2",
    "1668659+11997+5816676+117808=7615140",
    "929689528+430722241+6232587+117808=1366762164",
    "1366762164+322831=1367084995",
    "9045127168-9057439744=-12312576",
    "9045127168-9059872768=-14745600",
    "9045127168-9066418176=-21291008",
    "9045127168-9055846400=-10719232",
    "9045127168-9055375360=-10248192",
    "9045127168-9059819520=-14692352",
    "9045127168-9059614720=-14487552",
    "9045127168-9066606592=-21479424",
    "9045127168-9066258432=-21131264",
    "9045127168-8759058432=286068736",
    "9045127168",
    "9057439744",
    "9059872768",
    "9066418176",
    "9066606592",
    "9066258432",
    "9059819520",
    "9059614720",
    "9055846400",
    "9055375360",
    "8759058432",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "31776",
    "6157",
    "322831",
    "37933",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "17.417",
    "18.921",
    "17.420",
    "17.461",
    "18.965",
    "17.465",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "tmp/phase-status41",
    "tmp/phase-hangsynth36",
    "tmp/phase-release32",
    "tmp/phase-assets38",
    "tmp/phase-push123",
    "tmp/phase-guide45",
    "tmp/phase-health60",
    "tmp/phase-tmpimage28",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-tmpimage27",
    "tmp/phase-push124",
    "tmp/phase-shafix52",
    "tmp/phase-status42",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 24(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 4(?!\d)",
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
        os.remove(seed)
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
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 4 "
          "ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
