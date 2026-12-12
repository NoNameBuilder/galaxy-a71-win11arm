#!/usr/bin/env python3
"""TMPIMAGE289 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE289-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage289")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 27', 'NONZERO_PHASE_DIRS_LIVE 4', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7615140', 'NONZERO_TOTAL_BYTES_DU 1366762164', 'ALL_PHASE_DU_TOTAL 1367084995', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7615140-7669879=-54739', '1366762164-1366816903=-54739', '1367084995-1367139734=-54739', '27-30=-3', '4-6=-2', '23-24=-1', '51469+3270=54739', '1668659+11997+5816676+117808=7615140', '929689528+430722241+6232587+117808=1366762164', '1366762164+322831=1367084995', '1366644356+117808=1366762164', '6435442688-6454214656=-18771968', '6435434496-6435442688=-8192', '6435434496-6454214656=-18780160', '7.836-7.814=0.022', '9.340-9.318=0.022', '7.840-7.818=0.022', '6435442688', '6435434496', '6454214656', 'DF_FREE_LIVE 6435442688', 'DF_FREE_END 6435434496', '929689528', '430722241', '6232587', '117808', '322831', '51469', '3270', '59010', '30163', '21117', '25379', '11837', '-18771968', '-18780160', '-8192', '-54739', '7615140', '1366762164', '1367084995', '7669879', '17.539', '16.916', '16.792', '14.682', '2026-12-12T12:37:46+02:00', '2026-12-11T12:37:46+02:00', '2026-12-12T12:36:27+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '2024-02-29T09:57:41+02:00', '7.814', '9.318', '7.818', '7.836', '9.340', '7.840', '7.876', '9.381', '7.880', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS275-AUDIT.md', 'TMPIMAGE288-AUDIT.md', 'tmp/phase-status208', 'tmp/phase-release250', 'tmp/phase-hangsynth196', 'tmp/phase-health266', 'tmp/phase-assets275', 'tmp/phase-phoneready52', 'tmp/phase-push307', 'tmp/phase-tmpimage289', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-hangsynth195', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 23(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 4(?!\d)",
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
        try: os.remove(seed)
        except FileNotFoundError: pass
        if fails:
            print(f"SEED_EXPECTED_FAIL fails={fails}")
            return 1
        print("SEED_UNEXPECTED_PASS")
        return 0
    fails = check(AUDIT) + live_fails()
    if fails:
        print(f"FAIL fails={fails}")
        return 1
    print("PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
