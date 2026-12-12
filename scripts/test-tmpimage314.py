#!/usr/bin/env python3
"""TMPIMAGE314 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE314-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage314")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 28', 'NONZERO_PHASE_DIRS_LIVE 4', 'ZERO_PHASE_DIRS_LIVE 24', 'NONZERO_TOTAL_BYTES_DEPTH2 7615140', 'NONZERO_TOTAL_BYTES_DU 1366762164', 'ALL_PHASE_DU_TOTAL 1367084995', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '7760768-7615140=145628', '1366907792-1366762164=145628', '1367230623-1367084995=145628', '30-28=2', '28-30=-2', '7-4=3', '24-23=1', '23-24=-1', '25256+120331+41=145628', '7760768-145628=7615140', '1366907792-145628=1366762164', '1367230623-145628=1367084995', '11997+1668659+117808+5816676=7615140', '430722241+929689528+117808+6232587=1366762164', '1366762164+322831=1367084995', '4+24=28', '7+23=30', '7615140-7497332=117808', '1366762164-1366644356=117808', '1366644356+117808=1366762164', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '6454370304-6414970880=39399424', '6454329344-6454370304=-40960', '6454329344-6414991360=39337984', '6454329344-6414970880=39358464', '6.798-6.745=0.053', '8.302-8.249=0.053', '6.802-6.748=0.054', '25256-0=25256', '120331-0=120331', '41-0=41', '5747-0=5747', '6454370304', '6414970880', '6454329344', '6414991360', '39399424', '-40960', '39337984', '39358464', 'DF_FREE_LIVE 6454370304', 'DF_FREE_END 6454329344', '929689528', '430722241', '6232587', '117808', '322831', '25256', '120331', '145628', '2024-02-29T09:57:41+02:00', '6.745', '8.249', '6.748', '6.798', '8.302', '6.802', '6.849', '8.353', '6.853', '2026-12-12T13:41:56+02:00', '2026-12-11T13:41:56+02:00', '2026-12-12T13:38:44+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS297-AUDIT.md', 'TMPIMAGE313-AUDIT.md', 'tmp/phase-status221', 'tmp/phase-release276', 'tmp/phase-hangsynth210', 'tmp/phase-health283', 'tmp/phase-assets297', 'tmp/phase-devsess57', 'tmp/phase-push321', 'tmp/phase-tmpimage314', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', '18.608', '17.986', '17.862', '15.751', '66300', '30477', '24079', '4509', '41', 'ASSETS297']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 24,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 4,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 28,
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
        try: os.remove(seed)
        except FileNotFoundError: pass
        # ponytail: census.py remains in scratch during seed runs; only remove dir if empty (cleanup step handles full removal)
        try: os.rmdir(SCRATCH)
        except OSError: pass
        if fails:
            print(f"SEED_EXPECTED_FAIL fails={fails}")
            return 1
        print("SEED_UNEXPECTED_PASS")
        return 0
    fails = check(AUDIT) + live_fails()
    if fails:
        print(f"FAIL fails={fails}")
        return 1
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
