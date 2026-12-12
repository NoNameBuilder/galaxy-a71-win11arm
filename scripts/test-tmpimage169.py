#!/usr/bin/env python3
"""TMPIMAGE169 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE169-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage169")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    'PHASE_DIRS_EXCL_OWN 30',
    'NONZERO_PHASE_DIRS_LIVE 6',
    'ZERO_PHASE_DIRS_LIVE 24',
    'NONZERO_TOTAL_BYTES_DEPTH2 7623541',
    'NONZERO_TOTAL_BYTES_DU 1366770565',
    'ALL_PHASE_DU_TOTAL 1367093396',
    'STALE_CANDIDATE_COUNT 0',
    'STALE_CANDIDATE_TOTAL_BYTES 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DU 0',
    '1366644356',
    '929689528+430722241=1360411769',
    '1360411769+6232587=1366644356',
    '1668659+11997+5816676=7497332',
    '7623541-7624697=-1156',
    '1366770565-1366771721=-1156',
    '1367093396-1367094552=-1156',
    '30-31=-1',
    '6-7=-1',
    '24-24=0',
    '2450+3785+3322=9557',
    '2719+5682=8401',
    '9557-8401=1156',
    '7624697-9557=7615140',
    '7615140+2719=7617859',
    '7617859+5682=7623541',
    '1366771721-9557=1366762164',
    '1366762164+2719=1366764883',
    '1366764883+5682=1366770565',
    '1367094552-9557=1367084995',
    '1367084995+8401=1367093396',
    '11997+1668659+117808+2719+5682+5816676=7623541',
    '430722241+929689528+117808+2719+5682+6232587=1366770565',
    '1366770565+322831=1367093396',
    '7817240576-7826722816=-9482240',
    '7817240576-7827406848=-10166272',
    '7817240576-7837749248=-20508672',
    '7817240576-7844392960=-27152384',
    '7817240576-7852814336=-35573760',
    '7817240576-7866617856=-49377280',
    '7817240576-7867883520=-50642944',
    '7817240576-7830740992=-13500416',
    '7817240576-7830122496=-12881920',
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
    'DF_FREE_LIVE 7817240576',
    '929689528',
    '430722241',
    '6232587',
    '117808',
    '322831',
    '2719',
    '5682',
    '2450',
    '3785',
    '3322',
    '9557',
    '8401',
    '1156',
    '-1156',
    '-9482240',
    '-10166272',
    '12.259',
    '11.637',
    '11.513',
    '9.402',
    '0.150',
    '0.001',
    '0.002',
    '0.011',
    '0.019',
    '2026-12-12T07:20:59+02:00',
    '2026-12-11T07:20:59+02:00',
    '2026-12-12T20:26:37+02:00',
    '2026-12-12T21:56:52+02:00',
    '2026-12-12T20:26:51+02:00',
    '2026-12-12T20:26:13+02:00',
    '13.094',
    '14.598',
    '13.098',
    '13.125',
    '14.629',
    '13.129',
    '13.153',
    '14.657',
    '13.157',
    '13.182',
    '14.686',
    '13.186',
    'HOLD-not-stale',
    'STALE-SPEC',
    'RECLAIMABLE-GUARD-SPEC',
    'reclaim-after-crossings+G1..G6',
    'G1',
    'G6',
    'STOCKXBL_PRESENT True',
    'STOCKXBL_XBL_ELF_PRESENT True',
    '4194304',
    '27139',
    '21778',
    '10647',
    '91442',
    'ASSETS162-AUDIT.md',
    'TMPIMAGE168-AUDIT.md',
    'tmp/phase-status134',
    'tmp/phase-release140',
    'tmp/phase-hangsynth122',
    'tmp/phase-health161',
    'tmp/phase-assets162',
    'tmp/phase-stockready31',
    'tmp/phase-push224',
    'tmp/phase-tmpimage169',
    'tmp/phase-fd10',
    'tmp/phase-drivers2',
    'tmp/phase-pack10',
    'tmp/phase-ipa',
    'tmp/phase-health162',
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
