#!/usr/bin/env python3
"""TMPIMAGE175 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE175-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage175")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    'PHASE_DIRS_EXCL_OWN 29',
    'NONZERO_PHASE_DIRS_LIVE 5',
    'ZERO_PHASE_DIRS_LIVE 24',
    'NONZERO_TOTAL_BYTES_DEPTH2 7656557',
    'NONZERO_TOTAL_BYTES_DU 1366803581',
    'ALL_PHASE_DU_TOTAL 1367126412',
    'STALE_CANDIDATE_COUNT 0',
    'STALE_CANDIDATE_TOTAL_BYTES 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DU 0',
    '1366644356',
    '929689528+430722241=1360411769',
    '1360411769+6232587=1366644356',
    '1668659+11997+5816676=7497332',
    '7656557-7617671=38886',
    '1366803581-1366764695=38886',
    '1367126412-1367087526=38886',
    '29-29=0',
    '5-5=0',
    '24-24=0',
    '7617671+38886=7656557',
    '1366764695+38886=1366803581',
    '1367087526+38886=1367126412',
    '1668659+11997+41417+117808+5816676=7656557',
    '929689528+430722241+41417+117808+6232587=1366803581',
    '1366803581+322831=1367126412',
    '41417-2531=38886',
    '7779987456-7786213376=-6225920',
    '7779987456-7791624192=-11636736',
    '7779987456-7800160256=-20172800',
    '7779987456-7805325312=-25337856',
    '7779987456-7810498560=-30511104',
    '7779987456-7817240576=-37253120',
    '7779987456-7826722816=-46735360',
    '7779987456-7827406848=-47419392',
    '7779987456-7837749248=-57761792',
    '7779987456-7844392960=-64405504',
    '7779987456-7852814336=-72826880',
    '7779987456-7866617856=-86630400',
    '7779987456-7867883520=-87896064',
    '7779987456-7790510080=-10522624',
    '7779987456-7790473216=-10485760',
    '7779987456-7784042496=-4055040',
    '7779987456-7783985152=-3997696',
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
    'DF_FREE_LIVE 7779987456',
    '929689528',
    '430722241',
    '6232587',
    '117808',
    '322831',
    '41417',
    '2531',
    '38886',
    '7617671',
    '-6225920',
    '12.423',
    '11.800',
    '11.676',
    '9.565',
    '6.245',
    '0.313',
    '0.012',
    '0.025',
    '0.008',
    '2026-12-12T07:30:47+02:00',
    '2026-12-11T07:30:47+02:00',
    '2026-12-12T07:29:15+02:00',
    '2026-12-12T20:26:37+02:00',
    '2026-12-12T21:56:52+02:00',
    '2026-12-12T20:26:51+02:00',
    '2026-12-12T20:26:13+02:00',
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
    '49684',
    '26897',
    '7903',
    '19734',
    'ASSETS167-AUDIT.md',
    'TMPIMAGE174-AUDIT.md',
    'tmp/phase-status137',
    'tmp/phase-release146',
    'tmp/phase-hangsynth126',
    'tmp/phase-shafix81',
    'tmp/phase-assets167',
    'tmp/phase-stockready32',
    'tmp/phase-push228',
    'tmp/phase-health165',
    'tmp/phase-tmpimage175',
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
