#!/usr/bin/env python3
"""TMPIMAGE27 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE27-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage27")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 28",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7653073",
    "NONZERO_TOTAL_BYTES_DU 1366800097",
    "ALL_PHASE_DU_TOTAL 1367122928",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "7653073-7617690=35383",
    "1366800097-1366764714=35383",
    "1367122928-1367087545=35383",
    "31776+6157-2550=35383",
    "28-28=0",
    "6-5=1",
    "22-23=-1",
    "1668659+11997+5816676+117808+31776+6157=7653073",
    "929689528+430722241+6232587+117808+31776+6157=1366800097",
    "1366800097+322831=1367122928",
    "9057439744-9059872768=-2433024",
    "9057439744-9066418176=-8978432",
    "9057439744-9066606592=-9166848",
    "9057439744-9066258432=-8818688",
    "9057439744-9059819520=-2379776",
    "9057439744-9059614720=-2174976",
    "9057439744-8759058432=298381312",
    "9057439744",
    "9059872768",
    "9066418176",
    "9066606592",
    "9066258432",
    "9059819520",
    "9059614720",
    "8759058432",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "31776",
    "6157",
    "2550",
    "35383",
    "322831",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "17.461",
    "18.965",
    "17.465",
    "17.486",
    "18.990",
    "17.490",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "tmp/phase-assets37",
    "tmp/phase-status41",
    "tmp/phase-health59",
    "tmp/phase-hangsynth36",
    "tmp/phase-release32",
    "tmp/phase-push122",
    "tmp/phase-guide45",
    "tmp/phase-tmpimage27",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-tmpimage26",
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
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
