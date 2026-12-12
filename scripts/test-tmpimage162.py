#!/usr/bin/env python3
"""TMPIMAGE162 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE162-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage162")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    'PHASE_DIRS_EXCL_OWN 26',
    'NONZERO_PHASE_DIRS_LIVE 5',
    'ZERO_PHASE_DIRS_LIVE 21',
    'NONZERO_TOTAL_BYTES_DEPTH2 7644387',
    'NONZERO_TOTAL_BYTES_DU 1366791411',
    'ALL_PHASE_DU_TOTAL 1367114242',
    'STALE_CANDIDATE_COUNT 0',
    'STALE_CANDIDATE_TOTAL_BYTES 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DU 0',
    '1366644356',
    '929689528+430722241=1360411769',
    '1360411769+6232587=1366644356',
    '1668659+11997+5816676=7497332',
    '7644387-7617026=27361',
    '1366791411-1366764050=27361',
    '1367114242-1367086881=27361',
    '26-30=-4',
    '5-5=0',
    '21-25=-4',
    '29247-1886=27361',
    '7617026-1886=7615140',
    '7615140+29247=7644387',
    '1366764050-1886=1366762164',
    '1366762164+29247=1366791411',
    '1367086881-1886=1367084995',
    '1367084995+29247=1367114242',
    '11997+1668659+117808+5816676+29247=7644387',
    '430722241+929689528+117808+6232587+29247=1366791411',
    '1366791411+322831=1367114242',
    '7497332+117808=7615140',
    '1366644356+117808=1366762164',
    '7867883520-7876157440=-8273920',
    '7867883520-7876366336=-8482816',
    '7867883520-7886258176=-18374656',
    '7867883520-7891591168=-23707648',
    '7867883520-7893991424=-26107904',
    '7867883520-7903961088=-36077568',
    '7867883520-7908208640=-40325120',
    '7867883520-7909314560=-41431040',
    '7867883520-7908319232=-40435712',
    '7867883520-7922634752=-54751232',
    '7867883520-7930617856=-62734336',
    '7867883520-7932739584=-64856064',
    '7867883520-7938396160=-70512640',
    '7867883520-7947882496=-79998976',
    '7867883520-7954300928=-86417408',
    '7867883520-7961772032=-93888512',
    '7867883520-7967043584=-99160064',
    '7867883520-7968624640=-100741120',
    '7867883520-7971840000=-103956480',
    '7867883520-7979261952=-111378432',
    '7867883520-7990595584=-122712064',
    '7867883520-7992934400=-125050880',
    '7867883520',
    '7876157440',
    '7876366336',
    '7886258176',
    '7891591168',
    '7893991424',
    '7903961088',
    '7908208640',
    '7909314560',
    '7908319232',
    '7922634752',
    '7930617856',
    '7932739584',
    '7938396160',
    '7947882496',
    '7954300928',
    '7961772032',
    '7967043584',
    '7968624640',
    '7971840000',
    '7979261952',
    '7990595584',
    '7992934400',
    'DF_FREE_LIVE 7867883520',
    '929689528',
    '430722241',
    '6232587',
    '117808',
    '322831',
    '29247',
    '1886',
    '27361',
    '-8273920',
    '-8482816',
    '-18374656',
    '-23707648',
    '-26107904',
    '-36077568',
    '-40325120',
    '-41431040',
    '-40435712',
    '-54751232',
    '-62734336',
    '-64856064',
    '-70512640',
    '-79998976',
    '-86417408',
    '-93888512',
    '-99160064',
    '-100741120',
    '-103956480',
    '-111378432',
    '-122712064',
    '-125050880',
    '12.046',
    '11.423',
    '11.299',
    '9.188',
    '0.001',
    '2026-12-12T07:08:10+02:00',
    '2026-12-11T07:08:10+02:00',
    '2026-12-12T20:26:37+02:00',
    '2026-12-12T21:56:52+02:00',
    '2026-12-12T20:26:51+02:00',
    '2026-12-12T20:26:13+02:00',
    '13.307',
    '14.812',
    '13.311',
    '13.334',
    '14.839',
    '13.338',
    '13.359',
    '14.863',
    '13.363',
    '13.383',
    '14.887',
    '13.386',
    '13.409',
    '14.913',
    '13.413',
    '13.434',
    '14.938',
    '13.438',
    '13.459',
    '14.963',
    '13.463',
    '13.490',
    '14.994',
    '13.494',
    '13.511',
    '15.015',
    '13.515',
    '13.542',
    '15.046',
    '13.546',
    '13.565',
    '15.069',
    '13.569',
    '13.590',
    '15.094',
    '13.594',
    '13.616',
    '15.120',
    '13.620',
    '13.636',
    '15.140',
    '13.640',
    '13.663',
    '15.167',
    '13.667',
    '13.691',
    '15.196',
    '13.695',
    '13.714',
    '15.218',
    '13.718',
    '13.739',
    '15.243',
    '13.742',
    '13.761',
    '15.266',
    '13.765',
    '13.784',
    '15.289',
    '13.788',
    '13.812',
    '15.316',
    '13.816',
    'HOLD-not-stale',
    'STALE-SPEC',
    'RECLAIMABLE-GUARD-SPEC',
    'reclaim-after-crossings+G1..G6',
    'G1',
    'G6',
    'STOCKXBL_PRESENT True',
    'STOCKXBL_XBL_ELF_PRESENT True',
    '4194304',
    'ASSETS155-AUDIT.md',
    'TMPIMAGE161-AUDIT.md',
    'tmp/phase-status129',
    'tmp/phase-release134',
    'tmp/phase-hangsynth118',
    'tmp/phase-health157',
    'tmp/phase-assets155',
    'tmp/phase-photorec25',
    'tmp/phase-push219',
    'tmp/phase-tmpimage162',
    'tmp/phase-fd10',
    'tmp/phase-drivers2',
    'tmp/phase-pack10',
    'tmp/phase-ipa',
    'tmp/stockxbl/xbl.elf',
    'REPORT ONLY',
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 21(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 5(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 26(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 26 NONZERO_PHASE_DIRS_LIVE 5 "
          "ZERO_PHASE_DIRS_LIVE 21 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
