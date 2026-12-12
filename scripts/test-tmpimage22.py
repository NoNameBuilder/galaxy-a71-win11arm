#!/usr/bin/env python3
"""TMPIMAGE22 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE22-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage22")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 28",
    "NONZERO_PHASE_DIRS_LIVE 5",
    "ZERO_PHASE_DIRS_LIVE 23",
    "NONZERO_TOTAL_BYTES_DEPTH2 7618828",
    "NONZERO_TOTAL_BYTES_DU 1366765852",
    "ALL_PHASE_DU_TOTAL 1367088683",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "7618828-7615140=3688",
    "3688-0=3688",
    "28-27=1",
    "5-4=1",
    "23-23=0",
    "1366765852-1366762164=3688",
    "1367088683-1367084995=3688",
    "1668659+11997+5816676+117808+3688=7618828",
    "929689528+430722241+6232587+117808+3688=1366765852",
    "1366765852+322831=1367088683",
    "8778788864-8778186752=602112",
    "8778788864-8779636736=-847872",
    "8778788864-8791994368=-13205504",
    "8778788864-8782139392=-3350528",
    "8778788864",
    "8778186752",
    "8779636736",
    "8791994368",
    "8782139392",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "3688",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "17.613",
    "19.117",
    "17.617",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "tmp/phase-health53",
    "tmp/phase-assets33",
    "tmp/phase-status37",
    "tmp/phase-hangsynth33",
    "tmp/phase-release29",
    "tmp/phase-phoneready2",
    "tmp/phase-push117",
    "tmp/phase-tmpimage22",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets34",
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
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 5 "
          "ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
