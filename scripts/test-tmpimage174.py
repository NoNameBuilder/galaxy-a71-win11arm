#!/usr/bin/env python3
"""TMPIMAGE174 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE174-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage174")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    'PHASE_DIRS_EXCL_OWN 29',
    'NONZERO_PHASE_DIRS_LIVE 5',
    'ZERO_PHASE_DIRS_LIVE 24',
    'NONZERO_TOTAL_BYTES_DEPTH2 7617671',
    'NONZERO_TOTAL_BYTES_DU 1366764695',
    'ALL_PHASE_DU_TOTAL 1367087526',
    'STALE_CANDIDATE_COUNT 0',
    'STALE_CANDIDATE_TOTAL_BYTES 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DU 0',
    '1366644356',
    '929689528+430722241=1360411769',
    '1360411769+6232587=1366644356',
    '1668659+11997+5816676=7497332',
    '7617671-7694029=-76358',
    '1366764695-1366841053=-76358',
    '1367087526-1367163884=-76358',
    '29-29=0',
    '5-6=-1',
    '24-23=1',
    '7694029-76358=7617671',
    '1366841053-76358=1366764695',
    '1367163884-76358=1367087526',
    '1668659+11997+5816676+117808+2531=7617671',
    '929689528+430722241+6232587+117808+2531=1366764695',
    '1366764695+322831=1367087526',
    '36684+42205=78889',
    '78889-2531=76358',
    '7786213376-7791624192=-5410816',
    '7786213376-7800160256=-13946880',
    '7786213376-7805325312=-19111936',
    '7786213376-7810498560=-24285184',
    '7786213376-7817240576=-31027200',
    '7786213376-7826722816=-40509440',
    '7786213376-7827406848=-41193472',
    '7786213376-7837749248=-51535872',
    '7786213376-7844392960=-58179584',
    '7786213376-7852814336=-66600960',
    '7786213376-7866617856=-80404480',
    '7786213376-7867883520=-81670144',
    '7786213376-7790510080=-4296704',
    '7786213376-7790473216=-4259840',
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
    'DF_FREE_LIVE 7786213376',
    '929689528',
    '430722241',
    '6232587',
    '117808',
    '322831',
    '2531',
    '36684',
    '42205',
    '78889',
    '76358',
    '7694029',
    '-5410816',
    '12.397',
    '11.775',
    '11.651',
    '9.540',
    '6.219',
    '0.287',
    '0.001',
    '0.021',
    '0.004',
    '2026-12-12T07:29:15+02:00',
    '2026-12-11T07:29:15+02:00',
    '2026-12-12T07:29:16+02:00',
    '2026-12-12T07:27:36+02:00',
    '2026-12-12T20:26:37+02:00',
    '2026-12-12T21:56:52+02:00',
    '2026-12-12T20:26:51+02:00',
    '2026-12-12T20:26:13+02:00',
    '12.956',
    '14.460',
    '12.960',
    '12.984',
    '14.488',
    '12.987',
    '13.021',
    '14.525',
    '13.025',
    '13.042',
    '14.546',
    '13.046',
    'HOLD-not-stale',
    'STALE-SPEC',
    'RECLAIMABLE-GUARD-SPEC',
    'reclaim-after-crossings+G1..G6',
    'G1',
    'G6',
    'STOCKXBL_PRESENT True',
    'STOCKXBL_XBL_ELF_PRESENT True',
    '4194304',
    '26897',
    '19013',
    '12896',
    '4487',
    'ASSETS166-AUDIT.md',
    'TMPIMAGE173-AUDIT.md',
    'tmp/phase-status137',
    'tmp/phase-release145',
    'tmp/phase-hangsynth125',
    'tmp/phase-health165',
    'tmp/phase-assets166',
    'tmp/phase-photorec27',
    'tmp/phase-push227',
    'tmp/phase-assets167',
    'tmp/phase-push228',
    'tmp/phase-status136',
    'tmp/phase-tmpimage174',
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
