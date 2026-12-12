#!/usr/bin/env python3
"""TMPIMAGE240 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE240-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage240")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 28', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 22', 'NONZERO_TOTAL_BYTES_DEPTH2 7624306', 'NONZERO_TOTAL_BYTES_DU 1366771330', 'ALL_PHASE_DU_TOTAL 1367094161', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7624306-7654388=-30082', '1366771330-1366801412=-30082', '1367094161-1367124243=-30082', '28-29=-1', '6-6=0', '22-23=-1', '3054+6112=9166', '29871+9377=39248', '9166-39248=-30082', '11997+1668659+3054+117808+5816676+6112=7624306', '430722241+929689528+3054+117808+6232587+6112=1366771330', '1366771330+322831=1367094161', '7370719232-7374921728=-4202496', '7370354688-7374921728=-4567040', '7370354688-7374872576=-4517888', '7370719232', '7374921728', '7370354688', '7374872576', 'DF_FREE_LIVE 7370719232', 'DF_FREE_END 7370354688', '929689528', '430722241', '6232587', '117808', '322831', '3054', '6112', '29871', '9377', '9166', '39248', '-4202496', '-4567040', '-4517888', '-30082', '20792', '20202', '14448', '4079', '30034', '14.862', '14.240', '14.116', '12.005', '2026-12-12T09:57:09+02:00', '2026-12-11T09:57:09+02:00', '2026-12-12T09:55:22+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '10.491', '11.995', '10.495', '10.521', '12.025', '10.525', '10.558', '12.062', '10.561', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS228-AUDIT.md', 'TMPIMAGE239-AUDIT.md', 'tmp/phase-status181', 'tmp/phase-release202', 'tmp/phase-hangsynth164', 'tmp/phase-health219', 'tmp/phase-assets228', 'tmp/phase-stocksess42', 'tmp/phase-push276', 'tmp/phase-tmpimage240', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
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
        try: os.remove(seed)
        except FileNotFoundError: pass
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
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
