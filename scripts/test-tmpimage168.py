#!/usr/bin/env python3
"""TMPIMAGE168 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE168-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage168")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    'PHASE_DIRS_EXCL_OWN 31',
    'NONZERO_PHASE_DIRS_LIVE 7',
    'ZERO_PHASE_DIRS_LIVE 24',
    'NONZERO_TOTAL_BYTES_DEPTH2 7624697',
    'NONZERO_TOTAL_BYTES_DU 1366771721',
    'ALL_PHASE_DU_TOTAL 1367094552',
    'STALE_CANDIDATE_COUNT 0',
    'STALE_CANDIDATE_TOTAL_BYTES 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DU 0',
    '1366644356',
    '929689528+430722241=1360411769',
    '1360411769+6232587=1366644356',
    '1668659+11997+5816676=7497332',
    '7624697-7646029=-21332',
    '1366771721-1366793053=-21332',
    '1367094552-1367115884=-21332',
    '31-29=2',
    '7-5=2',
    '24-24=0',
    '2450+3785+3322=9557',
    '30889-9557=21332',
    '7646029-30889=7615140',
    '7615140+2450=7617590',
    '7617590+3785=7621375',
    '7621375+3322=7624697',
    '1366793053-30889=1366762164',
    '1366762164+2450=1366764614',
    '1366764614+3785=1366768399',
    '1366768399+3322=1366771721',
    '1367115884-30889=1367084995',
    '1367084995+9557=1367094552',
    '11997+1668659+117808+2450+3785+3322+5816676=7624697',
    '430722241+929689528+117808+2450+3785+3322+6232587=1366771721',
    '1366771721+322831=1367094552',
    '7826722816-7827406848=-684032',
    '7826722816-7837749248=-11026432',
    '7826722816-7844392960=-17670144',
    '7826722816-7852814336=-26091520',
    '7826722816-7866617856=-39895040',
    '7826722816-7867883520=-41160704',
    '7826722816-7830740992=-4018176',
    '7826722816-7830122496=-3399680',
    '7826722816',
    '7827406848',
    '7837749248',
    '7844392960',
    '7852814336',
    '7866617856',
    '7867883520',
    '7830740992',
    '7830122496',
    'DF_FREE_LIVE 7826722816',
    '929689528',
    '430722241',
    '6232587',
    '117808',
    '322831',
    '2450',
    '3785',
    '3322',
    '30889',
    '9557',
    '21332',
    '-21332',
    '-684032',
    '-11026432',
    '12.228',
    '11.606',
    '11.482',
    '9.371',
    '0.118',
    '0.003',
    '0.004',
    '0.020',
    '2026-12-12T07:19:06+02:00',
    '2026-12-11T07:19:06+02:00',
    '2026-12-12T20:26:37+02:00',
    '2026-12-12T21:56:52+02:00',
    '2026-12-12T20:26:51+02:00',
    '2026-12-12T20:26:13+02:00',
    '13.125',
    '14.629',
    '13.129',
    '13.153',
    '14.657',
    '13.157',
    '13.182',
    '14.686',
    '13.186',
    '13.209',
    '14.713',
    '13.213',
    'HOLD-not-stale',
    'STALE-SPEC',
    'RECLAIMABLE-GUARD-SPEC',
    'reclaim-after-crossings+G1..G6',
    'G1',
    'G6',
    'STOCKXBL_PRESENT True',
    'STOCKXBL_XBL_ELF_PRESENT True',
    '4194304',
    '45714',
    '10186',
    '4713',
    'ASSETS161-AUDIT.md',
    'TMPIMAGE167-AUDIT.md',
    'tmp/phase-status133',
    'tmp/phase-release140',
    'tmp/phase-hangsynth122',
    'tmp/phase-health161',
    'tmp/phase-assets161',
    'tmp/phase-phoneready28',
    'tmp/phase-push223',
    'tmp/phase-tmpimage168',
    'tmp/phase-fd10',
    'tmp/phase-drivers2',
    'tmp/phase-pack10',
    'tmp/phase-ipa',
    'tmp/phase-hangsynth121',
    'tmp/stockxbl/xbl.elf',
    'REPORT ONLY',
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 24(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 31(?!\d)",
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
        if fails:
            print(f"SEED_EXPECTED_FAIL fails={fails}")
            return 1
        print("SEED_UNEXPECTED_PASS")
        return 0
    fails = check(AUDIT) + live_fails()
    if fails:
        print(f"FAIL fails={fails}")
        return 1
    print("PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 "
          "ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
