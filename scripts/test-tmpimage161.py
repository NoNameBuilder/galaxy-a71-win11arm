#!/usr/bin/env python3
"""TMPIMAGE161 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE161-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage161")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    'PHASE_DIRS_EXCL_OWN 30',
    'NONZERO_PHASE_DIRS_LIVE 5',
    'ZERO_PHASE_DIRS_LIVE 25',
    'NONZERO_TOTAL_BYTES_DEPTH2 7617026',
    'NONZERO_TOTAL_BYTES_DU 1366764050',
    'ALL_PHASE_DU_TOTAL 1367086881',
    'STALE_CANDIDATE_COUNT 0',
    'STALE_CANDIDATE_TOTAL_BYTES 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DU 0',
    '1366644356',
    '929689528+430722241=1360411769',
    '1360411769+6232587=1366644356',
    '1668659+11997+5816676=7497332',
    '7617026-7618437=-1411',
    '1366764050-1366765461=-1411',
    '1367086881-1367088292=-1411',
    '30-29=1',
    '5-6=-1',
    '25-23=2',
    '3025+272=3297',
    '3297-1886=1411',
    '7618437-3297=7615140',
    '7615140+1886=7617026',
    '11997+1668659+117808+5816676+1886=7617026',
    '430722241+929689528+117808+6232587+1886=1366764050',
    '1366764050+322831=1367086881',
    '7497332+117808=7615140',
    '1366644356+117808=1366762164',
    '1366762164+1886=1366764050',
    '7876157440-7876366336=-208896',
    '7876157440-7886258176=-10100736',
    '7876157440-7891591168=-15433728',
    '7876157440-7893991424=-17833984',
    '7876157440-7903961088=-27803648',
    '7876157440-7908208640=-32051200',
    '7876157440-7909314560=-33157120',
    '7876157440-7908319232=-32161792',
    '7876157440-7922634752=-46477312',
    '7876157440-7930617856=-54460416',
    '7876157440-7932739584=-56582144',
    '7876157440-7938396160=-62238720',
    '7876157440-7947882496=-71725056',
    '7876157440-7954300928=-78143488',
    '7876157440-7961772032=-85614592',
    '7876157440-7967043584=-90886144',
    '7876157440-7968624640=-92467200',
    '7876157440-7971840000=-95682560',
    '7876157440-7979261952=-103104512',
    '7876157440-7990595584=-114438144',
    '7876157440-7992934400=-116776960',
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
    'DF_FREE_LIVE 7876157440',
    '929689528',
    '430722241',
    '6232587',
    '117808',
    '322831',
    '1886',
    '3025',
    '272',
    '1411',
    '3297',
    '-1411',
    '-208896',
    '-10100736',
    '-15433728',
    '-17833984',
    '-27803648',
    '-32051200',
    '-33157120',
    '-32161792',
    '-46477312',
    '-54460416',
    '-56582144',
    '-62238720',
    '-71725056',
    '-78143488',
    '-85614592',
    '-90886144',
    '-92467200',
    '-95682560',
    '-103104512',
    '-114438144',
    '-116776960',
    '12.019',
    '11.396',
    '11.272',
    '9.161',
    '2026-12-12T07:06:33+02:00',
    '2026-12-11T07:06:33+02:00',
    '2026-12-12T20:26:37+02:00',
    '2026-12-12T21:56:52+02:00',
    '2026-12-12T20:26:51+02:00',
    '2026-12-12T20:26:13+02:00',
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
    'TMPIMAGE160-AUDIT.md',
    'tmp/phase-status129',
    'tmp/phase-release134',
    'tmp/phase-hangsynth118',
    'tmp/phase-health157',
    'tmp/phase-assets155',
    'tmp/phase-devsess27',
    'tmp/phase-push219',
    'tmp/phase-assets154',
    'tmp/phase-hangsynth117',
    'tmp/phase-push218',
    'tmp/phase-status128',
    'tmp/phase-tmpimage161',
    'tmp/phase-fd10',
    'tmp/phase-drivers2',
    'tmp/phase-pack10',
    'tmp/phase-ipa',
    'tmp/stockxbl/xbl.elf',
    'REPORT ONLY',
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 25(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 5(?!\d)",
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
            try:
                # scratch may contain census/gen scripts at seed time; try remove seed only, leave dir (cleanup phase removes rest)
                pass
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
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 5 "
          "ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
