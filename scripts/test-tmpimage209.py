#!/usr/bin/env python3
"""TMPIMAGE209 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE209-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage209")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 32', 'NONZERO_PHASE_DIRS_LIVE 7', 'ZERO_PHASE_DIRS_LIVE 25', 'NONZERO_TOTAL_BYTES_DEPTH2 7708535', 'NONZERO_TOTAL_BYTES_DU 1366855559', 'ALL_PHASE_DU_TOTAL 1367178390', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7708535-7618858=89677', '1366855559-1366765882=89677', '1367178390-1367088713=89677', '32-30=2', '7-5=2', '25-25=0', '7618858+30166+54753+4758=7708535', '33884-3718=30166', '30166+54753+4758=89677', '33884+11997+1668659+54753+117808+5816676+4758=7708535', '33884+430722241+929689528+54753+117808+6232587+4758=1366855559', '1366855559+322831=1367178390', '7570571264-7572897792=-2326528', '7570571264', '7572897792', 'DF_FREE_LIVE 7570571264', '929689528', '430722241', '6232587', '117808', '322831', '33884', '54753', '4758', '3718', '30166', '84919', '89677', '-2326528', '26667', '19731', '20858', '13.498', '12.875', '12.751', '10.641', '2026-12-12T08:35:18+02:00', '2026-12-11T08:35:18+02:00', '2026-12-12T08:33:12+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '11.855', '13.359', '11.859', '11.890', '13.394', '11.894', '11.928', '13.432', '11.932', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS202-AUDIT.md', 'TMPIMAGE208-AUDIT.md', 'tmp/phase-status161', 'tmp/phase-release179', 'tmp/phase-hangsynth147', 'tmp/phase-health195', 'tmp/phase-assets202', 'tmp/phase-devsess36', 'tmp/phase-push255', 'tmp/phase-tmpimage209', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-health194', 'tmp/phase-push254', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 25(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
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
        try: os.remove(seed)
        except FileNotFoundError: pass
        # ponytail: seed harness rmdirs scratch only if empty; census files remain until final cleanup, postclean rerun after cleanup still PASS (seed recreates+removes)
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
    print("PASS PHASE_DIRS_EXCL_OWN 32 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
