#!/usr/bin/env python3
"""TMPIMAGE178 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE178-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage178")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    'PHASE_DIRS_EXCL_OWN 30',
    'NONZERO_PHASE_DIRS_LIVE 6',
    'ZERO_PHASE_DIRS_LIVE 24',
    'NONZERO_TOTAL_BYTES_DEPTH2 7622013',
    'NONZERO_TOTAL_BYTES_DU 1366769037',
    'ALL_PHASE_DU_TOTAL 1367091868',
    'STALE_CANDIDATE_COUNT 0',
    'STALE_CANDIDATE_TOTAL_BYTES 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DU 0',
    '1366644356',
    '929689528+430722241=1360411769',
    '1360411769+6232587=1366644356',
    '1668659+11997+5816676=7497332',
    '7622013-7687313=-65300',
    '1366769037-1366834337=-65300',
    '1367091868-1367157168=-65300',
    '30-28=2',
    '6-5=1',
    '24-23=1',
    '7687313-65300=7622013',
    '1366834337-65300=1366769037',
    '1367157168-65300=1367091868',
    '2601+4272=6873',
    '-72173+6873=-65300',
    '1668659+11997+117808+5816676+2601+4272=7622013',
    '929689528+430722241+117808+6232587+2601+4272=1366769037',
    '1366769037+322831=1367091868',
    '7765405696-7772409856=-7004160',
    '7765405696-7776866304=-11460608',
    '7765405696-7779987456=-14581760',
    '7765405696-7786213376=-20807680',
    '7765405696-7791624192=-26218496',
    '7765405696-7800160256=-34754560',
    '7765405696-7805325312=-39919616',
    '7765405696-7810498560=-45092864',
    '7765405696-7817240576=-51834880',
    '7765405696-7826722816=-61317120',
    '7765405696-7827406848=-62001152',
    '7765405696-7837749248=-72343552',
    '7765405696-7844392960=-78987264',
    '7765405696-7852814336=-87408640',
    '7765405696-7866617856=-101212160',
    '7765405696-7867883520=-102477824',
    '7765405696-7790510080=-25104384',
    '7765405696-7790473216=-25067520',
    '7765405696-7784042496=-18636800',
    '7765405696-7783985152=-18579456',
    '7765405696-7778562048=-13156352',
    '7765405696-7778308096=-12902400',
    '7765405696-7774556160=-9150464',
    '7765405696-7778258944=-12853248',
    '7765405696',
    '7772409856',
    '7776866304',
    '7779987456',
    '7786213376',
    '7791624192',
    '7800160256',
    '7805325312',
    '7810498560',
    '7817240576',
    '7826722816',
    '7827406848',
    '7837749248',
    '7844392960',
    '7852814336',
    '7866617856',
    '7867883520',
    '7790510080',
    '7790473216',
    '7784042496',
    '7783985152',
    '7778562048',
    '7778308096',
    '7774556160',
    '7778258944',
    'DF_FREE_LIVE 7765405696',
    '929689528',
    '430722241',
    '6232587',
    '117808',
    '322831',
    '6873',
    '2601',
    '4272',
    '72173',
    '-65300',
    '-7004160',
    '12.500',
    '11.878',
    '11.754',
    '9.643',
    '6.322',
    '0.390',
    '0.008',
    '0.001',
    '0.021',
    '0.022',
    '2026-12-12T07:35:26+02:00',
    '2026-12-11T07:35:26+02:00',
    '2026-12-12T07:33:59+02:00',
    '2026-12-12T20:26:37+02:00',
    '2026-12-12T21:56:52+02:00',
    '2026-12-12T20:26:51+02:00',
    '2026-12-12T20:26:13+02:00',
    '12.853',
    '14.357',
    '12.857',
    '12.877',
    '14.381',
    '12.881',
    '12.907',
    '14.411',
    '12.911',
    '12.931',
    '14.435',
    '12.934',
    '12.956',
    '14.460',
    '12.960',
    '12.984',
    '14.488',
    '12.987',
    '13.021',
    '14.525',
    '13.025',
    'HOLD-not-stale',
    'STALE-SPEC',
    'RECLAIMABLE-GUARD-SPEC',
    'reclaim-after-crossings+G1..G6',
    'G1',
    'G6',
    'STOCKXBL_PRESENT True',
    'STOCKXBL_XBL_ELF_PRESENT True',
    '4194304',
    '45260',
    '27835',
    '22714',
    'ASSETS170-AUDIT.md',
    'TMPIMAGE177-AUDIT.md',
    'tmp/phase-status139',
    'tmp/phase-release147',
    'tmp/phase-hangsynth128',
    'tmp/phase-health167',
    'tmp/phase-assets170',
    'tmp/phase-pitgate27',
    'tmp/phase-push231',
    'tmp/phase-tmpimage178',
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
