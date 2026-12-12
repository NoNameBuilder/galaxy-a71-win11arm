#!/usr/bin/env python3
"""TMPIMAGE172 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE172-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage172")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    'PHASE_DIRS_EXCL_OWN 33',
    'NONZERO_PHASE_DIRS_LIVE 7',
    'ZERO_PHASE_DIRS_LIVE 26',
    'NONZERO_TOTAL_BYTES_DEPTH2 7657905',
    'NONZERO_TOTAL_BYTES_DU 1366804929',
    'ALL_PHASE_DU_TOTAL 1367127760',
    'STALE_CANDIDATE_COUNT 0',
    'STALE_CANDIDATE_TOTAL_BYTES 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DU 0',
    '1366644356',
    '929689528+430722241=1360411769',
    '1360411769+6232587=1366644356',
    '1668659+11997+5816676=7497332',
    '7657905-7618906=38999',
    '1366804929-1366765930=38999',
    '1367127760-1367088761=38999',
    '33-27=6',
    '7-5=2',
    '26-22=4',
    '7618906+38999=7657905',
    '1366765930+38999=1366804929',
    '1367088761+38999=1367127760',
    '1668659+11997+5816676+117808+2444+32789+7532=7657905',
    '929689528+430722241+6232587+117808+2444+32789+7532=1366804929',
    '1366804929+322831=1367127760',
    '7800160256-7805325312=-5165056',
    '7800160256-7810498560=-10338304',
    '7800160256-7817240576=-17080320',
    '7800160256-7826722816=-26562560',
    '7800160256-7827406848=-27246592',
    '7800160256-7837749248=-37588992',
    '7800160256-7844392960=-44232704',
    '7800160256-7852814336=-52654080',
    '7800160256-7866617856=-66457600',
    '7800160256-7867883520=-67723264',
    '7800160256-7830740992=-30580736',
    '7800160256-7830122496=-29962240',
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
    '7830740992',
    '7830122496',
    'DF_FREE_LIVE 7800160256',
    '929689528',
    '430722241',
    '6232587',
    '117808',
    '322831',
    '38999',
    '3766',
    '2444',
    '32789',
    '7532',
    '42765',
    '-5165056',
    '12.332',
    '11.710',
    '11.586',
    '9.475',
    '0.222',
    '0.005',
    '0.000',
    '0.002',
    '2026-12-12T07:25:21+02:00',
    '2026-12-11T07:25:21+02:00',
    '2026-12-12T20:26:37+02:00',
    '2026-12-12T21:56:52+02:00',
    '2026-12-12T20:26:51+02:00',
    '2026-12-12T20:26:13+02:00',
    '13.021',
    '14.525',
    '13.025',
    '13.042',
    '14.546',
    '13.046',
    '13.072',
    '14.576',
    '13.076',
    '13.094',
    '14.598',
    '13.098',
    'HOLD-not-stale',
    'STALE-SPEC',
    'RECLAIMABLE-GUARD-SPEC',
    'reclaim-after-crossings+G1..G6',
    'G1',
    'G6',
    'STOCKXBL_PRESENT True',
    'STOCKXBL_XBL_ELF_PRESENT True',
    '4194304',
    '42122',
    '27063',
    '7583',
    '19081',
    'ASSETS164-AUDIT.md',
    'TMPIMAGE171-AUDIT.md',
    'tmp/phase-status135',
    'tmp/phase-release143',
    'tmp/phase-hangsynth124',
    'tmp/phase-shafix80',
    'tmp/phase-assets164',
    'tmp/phase-devsess29',
    'tmp/phase-push226',
    'tmp/phase-status136',
    'tmp/phase-tmpimage172',
    'tmp/phase-fd10',
    'tmp/phase-drivers2',
    'tmp/phase-pack10',
    'tmp/phase-ipa',
    'tmp/stockxbl/xbl.elf',
    'REPORT ONLY',
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 26(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 33(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 33 NONZERO_PHASE_DIRS_LIVE 7 "
          "ZERO_PHASE_DIRS_LIVE 26 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
