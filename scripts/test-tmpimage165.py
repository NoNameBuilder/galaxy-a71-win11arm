#!/usr/bin/env python3
"""TMPIMAGE165 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE165-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage165")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    'PHASE_DIRS_EXCL_OWN 30',
    'NONZERO_PHASE_DIRS_LIVE 6',
    'ZERO_PHASE_DIRS_LIVE 24',
    'NONZERO_TOTAL_BYTES_DEPTH2 7660590',
    'NONZERO_TOTAL_BYTES_DU 1366807614',
    'ALL_PHASE_DU_TOTAL 1367130445',
    'STALE_CANDIDATE_COUNT 0',
    'STALE_CANDIDATE_TOTAL_BYTES 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DU 0',
    '1366644356',
    '929689528+430722241=1360411769',
    '1360411769+6232587=1366644356',
    '1668659+11997+5816676=7497332',
    '7660590-7621522=39068',
    '1366807614-1366768546=39068',
    '1367130445-1367091377=39068',
    '30-29=1',
    '6-5=1',
    '24-24=0',
    '45450-6382=39068',
    '39847+5603=45450',
    '0+0+6382=6382',
    '7621522-6382=7615140',
    '7615140+45450=7660590',
    '1366768546-6382=1366762164',
    '1366762164+45450=1366807614',
    '1367091377-6382=1367086995',
    '1367086995+45450=1367130445',
    '11997+1668659+39847+117808+5816676+5603=7660590',
    '430722241+929689528+39847+117808+6232587+5603=1366807614',
    '1366807614+322831=1367130445',
    '7497332+117808=7615140',
    '1366644356+117808=1366762164',
    '7844392960-7852814336=-8421376',
    '7844392960-7866617856=-22224896',
    '7844392960-7867883520=-23490560',
    '7844392960',
    '7852814336',
    '7866617856',
    '7867883520',
    'DF_FREE_LIVE 7844392960',
    '929689528',
    '430722241',
    '6232587',
    '117808',
    '322831',
    '39847',
    '5603',
    '45450',
    '6382',
    '39068',
    '-8421376',
    '-22224896',
    '-23490560',
    '12.144',
    '11.522',
    '11.398',
    '9.287',
    '0.034',
    '0.015',
    '0.006',
    '0.000',
    '2026-12-12T07:14:05+02:00',
    '2026-12-11T07:14:05+02:00',
    '2026-12-12T20:26:37+02:00',
    '2026-12-12T21:56:52+02:00',
    '2026-12-12T20:26:51+02:00',
    '2026-12-12T20:26:13+02:00',
    '13.209',
    '14.713',
    '13.213',
    '13.241',
    '14.745',
    '13.245',
    '13.275',
    '14.779',
    '13.278',
    '13.307',
    '14.812',
    '13.311',
    'HOLD-not-stale',
    'STALE-SPEC',
    'RECLAIMABLE-GUARD-SPEC',
    'reclaim-after-crossings+G1..G6',
    'G1',
    'G6',
    'STOCKXBL_PRESENT True',
    'STOCKXBL_XBL_ELF_PRESENT True',
    '4194304',
    '53110',
    '27027',
    '13664',
    '4617',
    '74780',
    'ASSETS158-AUDIT.md',
    'TMPIMAGE164-AUDIT.md',
    'tmp/phase-status132',
    'tmp/phase-release137',
    'tmp/phase-hangsynth120',
    'tmp/phase-health159',
    'tmp/phase-assets158',
    'tmp/phase-stocksess28',
    'tmp/phase-push221',
    'tmp/phase-tmpimage165',
    'tmp/phase-fd10',
    'tmp/phase-drivers2',
    'tmp/phase-pack10',
    'tmp/phase-ipa',
    'tmp/phase-push222',
    'tmp/phase-shafix78',
    'tmp/phase-status131',
    'tmp/stockxbl/xbl.elf',
    'REPORT ONLY',
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 24(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 30(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 "
          "ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
