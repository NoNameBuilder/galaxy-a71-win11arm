#!/usr/bin/env python3
"""TMPIMAGE171 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE171-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage171")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    'PHASE_DIRS_EXCL_OWN 27',
    'NONZERO_PHASE_DIRS_LIVE 5',
    'ZERO_PHASE_DIRS_LIVE 22',
    'NONZERO_TOTAL_BYTES_DEPTH2 7618906',
    'NONZERO_TOTAL_BYTES_DU 1366765930',
    'ALL_PHASE_DU_TOTAL 1367088761',
    'STALE_CANDIDATE_COUNT 0',
    'STALE_CANDIDATE_TOTAL_BYTES 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DU 0',
    '1366644356',
    '929689528+430722241=1360411769',
    '1360411769+6232587=1366644356',
    '1668659+11997+5816676=7497332',
    '7618906-7620822=-1916',
    '1366765930-1366767846=-1916',
    '1367088761-1367090677=-1916',
    '27-29=-2',
    '5-5=0',
    '22-24=-2',
    '7620822-1916=7618906',
    '1366767846-1916=1366765930',
    '1367090677-1916=1367088761',
    '11997+1668659+117808+5816676+3766=7618906',
    '430722241+929689528+117808+6232587+3766=1366765930',
    '1366765930+322831=1367088761',
    '7805325312-7810498560=-5173248',
    '7805325312-7817240576=-11915264',
    '7805325312-7826722816=-21397504',
    '7805325312-7827406848=-22081536',
    '7805325312-7837749248=-32423936',
    '7805325312-7844392960=-39067648',
    '7805325312-7852814336=-47489024',
    '7805325312-7866617856=-61292544',
    '7805325312-7867883520=-62558208',
    '7805325312-7830740992=-25415680',
    '7805325312-7830122496=-24797184',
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
    'DF_FREE_LIVE 7805325312',
    '929689528',
    '430722241',
    '6232587',
    '117808',
    '322831',
    '1916',
    '3766',
    '5682',
    '-1916',
    '-5173248',
    '12.311',
    '11.688',
    '11.564',
    '9.454',
    '0.201',
    '0.001',
    '0.016',
    '2026-12-12T07:24:05+02:00',
    '2026-12-11T07:24:05+02:00',
    '2026-12-12T20:26:37+02:00',
    '2026-12-12T21:56:52+02:00',
    '2026-12-12T20:26:51+02:00',
    '2026-12-12T20:26:13+02:00',
    '13.042',
    '14.546',
    '13.046',
    '13.072',
    '14.576',
    '13.076',
    '13.094',
    '14.598',
    '13.098',
    '13.125',
    '14.629',
    '13.129',
    'HOLD-not-stale',
    'STALE-SPEC',
    'RECLAIMABLE-GUARD-SPEC',
    'reclaim-after-crossings+G1..G6',
    'G1',
    'G6',
    'STOCKXBL_PRESENT True',
    'STOCKXBL_XBL_ELF_PRESENT True',
    '4194304',
    '27078',
    '104981',
    '21359',
    '47104',
    '8526',
    '4322',
    'ASSETS163-AUDIT.md',
    'TMPIMAGE170-AUDIT.md',
    'tmp/phase-status135',
    'tmp/phase-release142',
    'tmp/phase-hangsynth123',
    'tmp/phase-health163',
    'tmp/phase-assets163',
    'tmp/phase-pitgate26',
    'tmp/phase-push225',
    'tmp/phase-tmpimage171',
    'tmp/phase-fd10',
    'tmp/phase-drivers2',
    'tmp/phase-pack10',
    'tmp/phase-ipa',
    'tmp/stockxbl/xbl.elf',
    'REPORT ONLY',
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 5(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 27(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 5 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
