#!/usr/bin/env python3
"""TMPIMAGE177 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE177-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage177")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    'PHASE_DIRS_EXCL_OWN 28',
    'NONZERO_PHASE_DIRS_LIVE 5',
    'ZERO_PHASE_DIRS_LIVE 23',
    'NONZERO_TOTAL_BYTES_DEPTH2 7687313',
    'NONZERO_TOTAL_BYTES_DU 1366834337',
    'ALL_PHASE_DU_TOTAL 1367157168',
    'STALE_CANDIDATE_COUNT 0',
    'STALE_CANDIDATE_TOTAL_BYTES 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DU 0',
    '1366644356',
    '929689528+430722241=1360411769',
    '1360411769+6232587=1366644356',
    '1668659+11997+5816676=7497332',
    '7687313-7630336=56977',
    '1366834337-1366777360=56977',
    '1367157168-1367100191=56977',
    '28-30=-2',
    '5-7=-2',
    '23-23=0',
    '7630336+56977=7687313',
    '1366777360+56977=1366834337',
    '1367100191+56977=1367157168',
    '2644+7109+5443=15196',
    '-15196+72173=56977',
    '1668659+11997+117808+5816676+72173=7687313',
    '929689528+430722241+117808+6232587+72173=1366834337',
    '1366834337+322831=1367157168',
    '7772409856-7776866304=-4456448',
    '7772409856-7779987456=-7577600',
    '7772409856-7786213376=-13803520',
    '7772409856-7791624192=-19214336',
    '7772409856-7800160256=-27750400',
    '7772409856-7805325312=-32915456',
    '7772409856-7810498560=-38088704',
    '7772409856-7817240576=-44830720',
    '7772409856-7826722816=-54312960',
    '7772409856-7827406848=-54996992',
    '7772409856-7837749248=-65339392',
    '7772409856-7844392960=-71983104',
    '7772409856-7852814336=-80404480',
    '7772409856-7866617856=-94208000',
    '7772409856-7867883520=-95473664',
    '7772409856-7790510080=-18100224',
    '7772409856-7790473216=-18063360',
    '7772409856-7784042496=-11632640',
    '7772409856-7783985152=-11575296',
    '7772409856-7778562048=-6152192',
    '7772409856-7778308096=-5898240',
    '7772409856-7774556160=-2146304',
    '7772409856-7778258944=-5849088',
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
    'DF_FREE_LIVE 7772409856',
    '929689528',
    '430722241',
    '6232587',
    '117808',
    '322831',
    '15196',
    '72173',
    '2644',
    '7109',
    '5443',
    '56977',
    '-4456448',
    '12.476',
    '11.853',
    '11.729',
    '9.619',
    '6.298',
    '0.366',
    '0.011',
    '0.006',
    '2026-12-12T07:33:59+02:00',
    '2026-12-11T07:33:59+02:00',
    '2026-12-12T07:32:10+02:00',
    '2026-12-12T20:26:37+02:00',
    '2026-12-12T21:56:52+02:00',
    '2026-12-12T20:26:51+02:00',
    '2026-12-12T20:26:13+02:00',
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
    '44682',
    '27843',
    '8113',
    '21478',
    '14774',
    'ASSETS169-AUDIT.md',
    'TMPIMAGE176-AUDIT.md',
    'tmp/phase-status138',
    'tmp/phase-release147',
    'tmp/phase-hangsynth127',
    'tmp/phase-shafix82',
    'tmp/phase-assets169',
    'tmp/phase-stocksess30',
    'tmp/phase-push230',
    'tmp/phase-tmpimage177',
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
    r"NONZERO_PHASE_DIRS_LIVE 5(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 28(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 5 "
          "ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
