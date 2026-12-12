#!/usr/bin/env python3
"""TMPIMAGE170 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE170-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage170")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    'PHASE_DIRS_EXCL_OWN 29',
    'NONZERO_PHASE_DIRS_LIVE 5',
    'ZERO_PHASE_DIRS_LIVE 24',
    'NONZERO_TOTAL_BYTES_DEPTH2 7620822',
    'NONZERO_TOTAL_BYTES_DU 1366767846',
    'ALL_PHASE_DU_TOTAL 1367090677',
    'STALE_CANDIDATE_COUNT 0',
    'STALE_CANDIDATE_TOTAL_BYTES 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DU 0',
    '1366644356',
    '929689528+430722241=1360411769',
    '1360411769+6232587=1366644356',
    '1668659+11997+5816676=7497332',
    '7620822-7623541=-2719',
    '1366767846-1366770565=-2719',
    '1367090677-1367093396=-2719',
    '29-30=-1',
    '5-6=-1',
    '24-24=0',
    '7623541-2719=7620822',
    '1366770565-2719=1366767846',
    '1367093396-2719=1367090677',
    '11997+1668659+117808+5682+5816676=7620822',
    '430722241+929689528+117808+5682+6232587=1366767846',
    '1366767846+322831=1367090677',
    '7810498560-7817240576=-6742016',
    '7810498560-7826722816=-16224256',
    '7810498560-7827406848=-16908288',
    '7810498560-7837749248=-27250688',
    '7810498560-7844392960=-33894400',
    '7810498560-7852814336=-42315776',
    '7810498560-7866617856=-56119296',
    '7810498560-7867883520=-57384960',
    '7810498560-7830740992=-20242432',
    '7810498560-7830122496=-19623936',
    '7810498560',
    '7817240576',
    '7826722816',
    '7827406848',
    '7837749248',
    '7844392960',
    '7852814336',
    '7866617856',
    '7867883520',
    '7830740992',
    '7830122496',
    'DF_FREE_LIVE 7810498560',
    '929689528',
    '430722241',
    '6232587',
    '117808',
    '322831',
    '2719',
    '5682',
    '-2719',
    '-6742016',
    '12.281',
    '11.659',
    '11.535',
    '9.424',
    '0.171',
    '0.004',
    '0.003',
    '0.033',
    '2026-12-12T07:22:18+02:00',
    '2026-12-11T07:22:18+02:00',
    '2026-12-12T20:26:37+02:00',
    '2026-12-12T21:56:52+02:00',
    '2026-12-12T20:26:51+02:00',
    '2026-12-12T20:26:13+02:00',
    '13.072',
    '14.576',
    '13.076',
    '13.094',
    '14.598',
    '13.098',
    '13.125',
    '14.629',
    '13.129',
    '13.153',
    '14.657',
    '13.157',
    'HOLD-not-stale',
    'STALE-SPEC',
    'RECLAIMABLE-GUARD-SPEC',
    'reclaim-after-crossings+G1..G6',
    'G1',
    'G6',
    'STOCKXBL_PRESENT True',
    'STOCKXBL_XBL_ELF_PRESENT True',
    '4194304',
    '47933',
    '27254',
    '21583',
    '44835',
    '14054',
    'ASSETS162-AUDIT.md',
    'TMPIMAGE169-AUDIT.md',
    'tmp/phase-status134',
    'tmp/phase-release141',
    'tmp/phase-hangsynth123',
    'tmp/phase-health162',
    'tmp/phase-assets162',
    'tmp/phase-stocksess29',
    'tmp/phase-push225',
    'tmp/phase-tmpimage170',
    'tmp/phase-fd10',
    'tmp/phase-drivers2',
    'tmp/phase-pack10',
    'tmp/phase-ipa',
    'tmp/stockxbl/xbl.elf',
    'REPORT ONLY',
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
