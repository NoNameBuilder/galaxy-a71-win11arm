#!/usr/bin/env python3
"""TMPIMAGE166 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE166-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage166")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    'PHASE_DIRS_EXCL_OWN 32',
    'NONZERO_PHASE_DIRS_LIVE 8',
    'ZERO_PHASE_DIRS_LIVE 24',
    'NONZERO_TOTAL_BYTES_DEPTH2 7817689',
    'NONZERO_TOTAL_BYTES_DU 1366964713',
    'ALL_PHASE_DU_TOTAL 1367287544',
    'STALE_CANDIDATE_COUNT 0',
    'STALE_CANDIDATE_TOTAL_BYTES 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DU 0',
    '1366644356',
    '929689528+430722241=1360411769',
    '1360411769+6232587=1366644356',
    '1668659+11997+5816676=7497332',
    '7817689-7660590=157099',
    '1366964713-1366807614=157099',
    '1367287544-1367130445=157099',
    '32-30=2',
    '8-6=2',
    '24-24=0',
    '103974-5603=98371',
    '98371+2326=100697',
    '56402+100697=157099',
    '7660590-0=7660590',
    '7660590+56402=7716992',
    '7716992+100697=7817689',
    '1366807614+56402=1366863016',
    '1366863016+100697=1366964713',
    '1367130445+56402=1367186847',
    '1367186847+100697=1367287544',
    '56402+11997+1668659+39847+117808+5816676+2326+103974=7817689',
    '430722241+929689528+56402+39847+117808+6232587+2326+103974=1366964713',
    '1366964713+322831=1367287544',
    '7837749248-7844392960=-6643712',
    '7837749248-7852814336=-15065088',
    '7837749248-7866617856=-28868608',
    '7837749248-7867883520=-30134272',
    '7837749248',
    '7844392960',
    '7852814336',
    '7866617856',
    '7867883520',
    'DF_FREE_LIVE 7837749248',
    '929689528',
    '430722241',
    '6232587',
    '117808',
    '322831',
    '39847',
    '103974',
    '56402',
    '2326',
    '157099',
    '100697',
    '98371',
    '-6643712',
    '-15065088',
    '-28868608',
    '12.171',
    '11.548',
    '11.424',
    '9.314',
    '0.061',
    '0.008',
    '0.009',
    '0.014',
    '0.025',
    '0.042',
    '2026-12-12T07:15:41+02:00',
    '2026-12-11T07:15:41+02:00',
    '2026-12-12T20:26:37+02:00',
    '2026-12-12T21:56:52+02:00',
    '2026-12-12T20:26:51+02:00',
    '2026-12-12T20:26:13+02:00',
    '13.182',
    '14.686',
    '13.186',
    '13.209',
    '14.713',
    '13.213',
    '13.241',
    '14.745',
    '13.245',
    '13.275',
    '14.779',
    '13.278',
    'HOLD-not-stale',
    'STALE-SPEC',
    'RECLAIMABLE-GUARD-SPEC',
    'reclaim-after-crossings+G1..G6',
    'G1',
    'G6',
    'STOCKXBL_PRESENT True',
    'STOCKXBL_XBL_ELF_PRESENT True',
    '4194304',
    '51965',
    '27071',
    '74780',
    '20190',
    '41303',
    'ASSETS159-AUDIT.md',
    'TMPIMAGE165-AUDIT.md',
    'tmp/phase-status132',
    'tmp/phase-release138',
    'tmp/phase-hangsynth120',
    'tmp/phase-health160',
    'tmp/phase-assets159',
    'tmp/phase-devsess28',
    'tmp/phase-push222',
    'tmp/phase-tmpimage166',
    'tmp/phase-fd10',
    'tmp/phase-drivers2',
    'tmp/phase-pack10',
    'tmp/phase-ipa',
    'tmp/phase-health159',
    'tmp/stockxbl/xbl.elf',
    'REPORT ONLY',
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 24(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 8(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 32(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 32 NONZERO_PHASE_DIRS_LIVE 8 "
          "ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
