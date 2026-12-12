#!/usr/bin/env python3
"""TMPIMAGE176 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE176-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage176")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    'PHASE_DIRS_EXCL_OWN 30',
    'NONZERO_PHASE_DIRS_LIVE 7',
    'ZERO_PHASE_DIRS_LIVE 23',
    'NONZERO_TOTAL_BYTES_DEPTH2 7630336',
    'NONZERO_TOTAL_BYTES_DU 1366777360',
    'ALL_PHASE_DU_TOTAL 1367100191',
    'STALE_CANDIDATE_COUNT 0',
    'STALE_CANDIDATE_TOTAL_BYTES 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DU 0',
    '1366644356',
    '929689528+430722241=1360411769',
    '1360411769+6232587=1366644356',
    '1668659+11997+5816676=7497332',
    '7630336-7656557=-26221',
    '1366777360-1366803581=-26221',
    '1367100191-1367126412=-26221',
    '30-29=1',
    '7-5=2',
    '23-24=-1',
    '7656557-26221=7630336',
    '1366803581-26221=1366777360',
    '1367126412-26221=1367100191',
    '2644+7109+5443=15196',
    '-41417+15196=-26221',
    '1668659+11997+117808+5816676+2644+7109+5443=7630336',
    '929689528+430722241+117808+6232587+2644+7109+5443=1366777360',
    '1366777360+322831=1367100191',
    '7776866304-7779987456=-3121152',
    '7776866304-7786213376=-9347072',
    '7776866304-7791624192=-14757888',
    '7776866304-7800160256=-23293952',
    '7776866304-7805325312=-28459008',
    '7776866304-7810498560=-33632256',
    '7776866304-7817240576=-40374272',
    '7776866304-7826722816=-49856512',
    '7776866304-7827406848=-50540544',
    '7776866304-7837749248=-60882944',
    '7776866304-7844392960=-67526656',
    '7776866304-7852814336=-75948032',
    '7776866304-7866617856=-89751552',
    '7776866304-7867883520=-91017216',
    '7776866304-7790510080=-13643776',
    '7776866304-7790473216=-13606912',
    '7776866304-7784042496=-7176192',
    '7776866304-7783985152=-7118848',
    '7776866304-7778562048=-1695744',
    '7776866304-7778308096=-1441792',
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
    'DF_FREE_LIVE 7776866304',
    '929689528',
    '430722241',
    '6232587',
    '117808',
    '322831',
    '41417',
    '2644',
    '7109',
    '5443',
    '15196',
    '-26221',
    '-3121152',
    '12.446',
    '11.823',
    '11.699',
    '9.588',
    '6.268',
    '0.336',
    '0.002',
    '0.003',
    '0.019',
    '0.001',
    '2026-12-12T07:32:10+02:00',
    '2026-12-11T07:32:10+02:00',
    '2026-12-12T07:30:47+02:00',
    '2026-12-12T20:26:37+02:00',
    '2026-12-12T21:56:52+02:00',
    '2026-12-12T20:26:51+02:00',
    '2026-12-12T20:26:13+02:00',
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
    '26897',
    '44238',
    '19860',
    '20983',
    '10624',
    'ASSETS168-AUDIT.md',
    'TMPIMAGE175-AUDIT.md',
    'tmp/phase-status138',
    'tmp/phase-release146',
    'tmp/phase-hangsynth126',
    'tmp/phase-health166',
    'tmp/phase-assets168',
    'tmp/phase-stockready32',
    'tmp/phase-push229',
    'tmp/phase-assets169',
    'tmp/phase-stocksess30',
    'tmp/phase-tmpimage176',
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
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 7 "
          "ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
