#!/usr/bin/env python3
"""TMPIMAGE163 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE163-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage163")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    'PHASE_DIRS_EXCL_OWN 29',
    'NONZERO_PHASE_DIRS_LIVE 8',
    'ZERO_PHASE_DIRS_LIVE 21',
    'NONZERO_TOTAL_BYTES_DEPTH2 7696738',
    'NONZERO_TOTAL_BYTES_DU 1366843762',
    'ALL_PHASE_DU_TOTAL 1367166593',
    'STALE_CANDIDATE_COUNT 0',
    'STALE_CANDIDATE_TOTAL_BYTES 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DU 0',
    '1366644356',
    '929689528+430722241=1360411769',
    '1360411769+6232587=1366644356',
    '1668659+11997+5816676=7497332',
    '7696738-7644387=52351',
    '1366843762-1366791411=52351',
    '1367166593-1367114242=52351',
    '29-26=3',
    '8-5=3',
    '21-21=0',
    '81598-29247=52351',
    '7644387-29247=7615140',
    '7615140+81598=7696738',
    '1366791411-29247=1366762164',
    '1366762164+81598=1366843762',
    '1367114242-29247=1367084995',
    '1367084995+81598=1367166593',
    '2985+50500+18925+9188=81598',
    '11997+1668659+117808+5816676+2985+50500+18925+9188=7696738',
    '430722241+929689528+117808+6232587+2985+50500+18925+9188=1366843762',
    '1366843762+322831=1367166593',
    '7497332+117808=7615140',
    '1366644356+117808=1366762164',
    '7866617856-7867883520=-1265664',
    '7866617856-7876157440=-9539584',
    '7866617856-7876366336=-9748480',
    '7866617856-7886258176=-19640320',
    '7866617856-7891591168=-24973312',
    '7866617856-7893991424=-27373568',
    '7866617856-7903961088=-37343232',
    '7866617856-7908208640=-41590784',
    '7866617856-7909314560=-42696704',
    '7866617856-7908319232=-41701376',
    '7866617856-7922634752=-56016896',
    '7866617856-7930617856=-64000000',
    '7866617856-7932739584=-66121728',
    '7866617856-7938396160=-71778304',
    '7866617856-7947882496=-81264640',
    '7866617856-7954300928=-87683072',
    '7866617856-7961772032=-95154176',
    '7866617856-7967043584=-100425728',
    '7866617856-7968624640=-102006784',
    '7866617856-7971840000=-105222144',
    '7866617856-7979261952=-112644096',
    '7866617856-7990595584=-123977728',
    '7866617856-7992934400=-126316544',
    '7866617856',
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
    'DF_FREE_LIVE 7866617856',
    '929689528',
    '430722241',
    '6232587',
    '117808',
    '322831',
    '2985',
    '50500',
    '18925',
    '9188',
    '29247',
    '81598',
    '52351',
    '-1265664',
    '-9539584',
    '-9748480',
    '-19640320',
    '-24973312',
    '-27373568',
    '-37343232',
    '-41590784',
    '-42696704',
    '-41701376',
    '-56016896',
    '-64000000',
    '-66121728',
    '-71778304',
    '-81264640',
    '-87683072',
    '-95154176',
    '-100425728',
    '-102006784',
    '-105222144',
    '-112644096',
    '-123977728',
    '-126316544',
    '12.078',
    '11.456',
    '11.332',
    '9.221',
    '0.011',
    '2026-12-12T07:10:08+02:00',
    '2026-12-11T07:10:08+02:00',
    '2026-12-12T20:26:37+02:00',
    '2026-12-12T21:56:52+02:00',
    '2026-12-12T20:26:51+02:00',
    '2026-12-12T20:26:13+02:00',
    '13.275',
    '14.779',
    '13.278',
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
    'ASSETS156-AUDIT.md',
    'TMPIMAGE162-AUDIT.md',
    'tmp/phase-status130',
    'tmp/phase-release135',
    'tmp/phase-hangsynth119',
    'tmp/phase-health158',
    'tmp/phase-assets156',
    'tmp/phase-phoneready27',
    'tmp/phase-push220',
    'tmp/phase-tmpimage163',
    'tmp/phase-fd10',
    'tmp/phase-drivers2',
    'tmp/phase-pack10',
    'tmp/phase-ipa',
    'tmp/phase-assets155',
    'tmp/stockxbl/xbl.elf',
    'REPORT ONLY',
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 21(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 8(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 8 "
          "ZERO_PHASE_DIRS_LIVE 21 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
