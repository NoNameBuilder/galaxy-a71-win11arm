#!/usr/bin/env python3
"""TMPIMAGE167 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE167-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage167")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    'PHASE_DIRS_EXCL_OWN 29',
    'NONZERO_PHASE_DIRS_LIVE 5',
    'ZERO_PHASE_DIRS_LIVE 24',
    'NONZERO_TOTAL_BYTES_DEPTH2 7646029',
    'NONZERO_TOTAL_BYTES_DU 1366793053',
    'ALL_PHASE_DU_TOTAL 1367115884',
    'STALE_CANDIDATE_COUNT 0',
    'STALE_CANDIDATE_TOTAL_BYTES 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DU 0',
    '1366644356',
    '929689528+430722241=1360411769',
    '1360411769+6232587=1366644356',
    '1668659+11997+5816676=7497332',
    '7646029-7817689=-171660',
    '1366793053-1366964713=-171660',
    '1367115884-1367287544=-171660',
    '29-32=-3',
    '5-8=-3',
    '24-24=0',
    '56402+39847+2326+103974=202549',
    '202549-30889=171660',
    '7817689-56402=7761287',
    '7761287-39847=7721440',
    '7721440-2326=7719114',
    '7719114-103974=7615140',
    '7615140+30889=7646029',
    '1366964713-202549=1366762164',
    '1366762164+30889=1366793053',
    '11997+1668659+117808+30889+5816676=7646029',
    '430722241+929689528+117808+30889+6232587=1366793053',
    '1366793053+322831=1367115884',
    '7827406848-7837749248=-10342400',
    '7827406848-7844392960=-16986112',
    '7827406848-7852814336=-25407488',
    '7827406848-7866617856=-39211008',
    '7827406848-7867883520=-40476672',
    '7827406848-7830740992=-3334144',
    '7827406848-7830122496=-2715648',
    '7827406848',
    '7837749248',
    '7844392960',
    '7852814336',
    '7866617856',
    '7867883520',
    '7830740992',
    '7830122496',
    'DF_FREE_LIVE 7827406848',
    '929689528',
    '430722241',
    '6232587',
    '117808',
    '322831',
    '30889',
    '202549',
    '171660',
    '-171660',
    '-10342400',
    '-16986112',
    '-25407488',
    '-39211008',
    '-40476672',
    '12.200',
    '11.578',
    '11.454',
    '9.343',
    '0.090',
    '0.009',
    '0.008',
    '0.000',
    '2026-12-12T07:17:26+02:00',
    '2026-12-11T07:17:26+02:00',
    '2026-12-12T20:26:37+02:00',
    '2026-12-12T21:56:52+02:00',
    '2026-12-12T20:26:51+02:00',
    '2026-12-12T20:26:13+02:00',
    '13.153',
    '14.657',
    '13.157',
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
    '27097',
    '83220',
    '42732',
    '12268',
    'ASSETS160-AUDIT.md',
    'TMPIMAGE166-AUDIT.md',
    'tmp/phase-status133',
    'tmp/phase-release139',
    'tmp/phase-hangsynth121',
    'tmp/phase-shafix79',
    'tmp/phase-assets160',
    'tmp/phase-photorec26',
    'tmp/phase-push223',
    'tmp/phase-tmpimage167',
    'tmp/phase-fd10',
    'tmp/phase-drivers2',
    'tmp/phase-pack10',
    'tmp/phase-ipa',
    'tmp/phase-status132',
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
        # do not rmdir SCRATCH here: census.py lives there pre-cleanup; seed copy self-cleans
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
