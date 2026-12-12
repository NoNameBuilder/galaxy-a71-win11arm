#!/usr/bin/env python3
"""TMPIMAGE173 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE173-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage173")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    'PHASE_DIRS_EXCL_OWN 29',
    'NONZERO_PHASE_DIRS_LIVE 6',
    'ZERO_PHASE_DIRS_LIVE 23',
    'NONZERO_TOTAL_BYTES_DEPTH2 7694029',
    'NONZERO_TOTAL_BYTES_DU 1366841053',
    'ALL_PHASE_DU_TOTAL 1367163884',
    'STALE_CANDIDATE_COUNT 0',
    'STALE_CANDIDATE_TOTAL_BYTES 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DU 0',
    '1366644356',
    '929689528+430722241=1360411769',
    '1360411769+6232587=1366644356',
    '1668659+11997+5816676=7497332',
    '7694029-7657905=36124',
    '1366841053-1366804929=36124',
    '1367163884-1367127760=36124',
    '29-33=-4',
    '6-7=-1',
    '23-26=-3',
    '7657905+36124=7694029',
    '1366804929+36124=1366841053',
    '1367127760+36124=1367163884',
    '1668659+11997+5816676+117808+36684+42205=7694029',
    '929689528+430722241+6232587+117808+36684+42205=1366841053',
    '1366841053+322831=1367163884',
    '2444+32789+7532=42765',
    '36684+42205=78889',
    '78889-42765=36124',
    '7791624192-7800160256=-8536064',
    '7791624192-7805325312=-13701120',
    '7791624192-7810498560=-18874368',
    '7791624192-7817240576=-25616384',
    '7791624192-7826722816=-35098624',
    '7791624192-7827406848=-35782656',
    '7791624192-7837749248=-46125056',
    '7791624192-7844392960=-52768768',
    '7791624192-7852814336=-61190144',
    '7791624192-7866617856=-74993664',
    '7791624192-7867883520=-76259328',
    '7791624192-7830740992=-39116800',
    '7791624192-7830122496=-38498304',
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
    '7830740992',
    '7830122496',
    'DF_FREE_LIVE 7791624192',
    '929689528',
    '430722241',
    '6232587',
    '117808',
    '322831',
    '36124',
    '7657905',
    '2444',
    '32789',
    '7532',
    '36684',
    '42205',
    '42765',
    '78889',
    '-8536064',
    '12.369',
    '11.747',
    '11.623',
    '9.512',
    '6.191',
    '0.260',
    '0.001',
    '0.018',
    '0.011',
    '2026-12-12T07:27:36+02:00',
    '2026-12-11T07:27:36+02:00',
    '2026-12-12T20:26:37+02:00',
    '2026-12-12T21:56:52+02:00',
    '2026-12-12T20:26:51+02:00',
    '2026-12-12T20:26:13+02:00',
    '12.984',
    '14.488',
    '12.987',
    '13.021',
    '14.525',
    '13.025',
    '13.042',
    '14.546',
    '13.046',
    '13.072',
    '14.576',
    '13.076',
    'HOLD-not-stale',
    'STALE-SPEC',
    'RECLAIMABLE-GUARD-SPEC',
    'reclaim-after-crossings+G1..G6',
    'G1',
    'G6',
    'STOCKXBL_PRESENT True',
    'STOCKXBL_XBL_ELF_PRESENT True',
    '4194304',
    '48360',
    '27063',
    '21242',
    '17989',
    '12762',
    'ASSETS165-AUDIT.md',
    'TMPIMAGE172-AUDIT.md',
    'tmp/phase-status136',
    'tmp/phase-release144',
    'tmp/phase-hangsynth125',
    'tmp/phase-health164',
    'tmp/phase-assets165',
    'tmp/phase-photorec27',
    'tmp/phase-push227',
    'tmp/phase-assets164',
    'tmp/phase-hangsynth124',
    'tmp/phase-push226',
    'tmp/phase-release143',
    'tmp/phase-tmpimage173',
    'tmp/phase-fd10',
    'tmp/phase-drivers2',
    'tmp/phase-pack10',
    'tmp/phase-ipa',
    'tmp/stockxbl/xbl.elf',
    'REPORT ONLY',
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 23(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 "
          "ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
