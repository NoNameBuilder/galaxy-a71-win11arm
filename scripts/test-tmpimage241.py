#!/usr/bin/env python3
"""TMPIMAGE241 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE241-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage241")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 29', 'NONZERO_PHASE_DIRS_LIVE 7', 'ZERO_PHASE_DIRS_LIVE 22', 'NONZERO_TOTAL_BYTES_DEPTH2 7706397', 'NONZERO_TOTAL_BYTES_DU 1366853421', 'ALL_PHASE_DU_TOTAL 1367176252', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7706397-7624306=82091', '1366853421-1366771330=82091', '1367176252-1367094161=82091', '29-28=1', '7-6=1', '22-22=0', '23437+1641=25078', '66179-6112=60067', '25078-3054+60067=82091', '11997+1668659+23437+117808+5816676+1641+66179=7706397', '430722241+929689528+23437+117808+6232587+1641+66179=1366853421', '1366853421+322831=1367176252', '7354912768-7370719232=-15806464', '7358038016-7370354688=-12316672', '7358038016-7370719232=-12681216', '7354912768', '7370719232', '7358038016', '7370354688', 'DF_FREE_LIVE 7354912768', 'DF_FREE_END 7358038016', '929689528', '430722241', '6232587', '117808', '322831', '23437', '1641', '66179', '3054', '6112', '25078', '60067', '82091', '-15806464', '-12316672', '-12681216', '20099', '20204', '20015', '34493', '30692', '14.937', '14.315', '14.191', '12.080', '2026-12-12T10:01:39+02:00', '2026-12-11T10:01:39+02:00', '2026-12-12T09:57:09+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '10.416', '11.920', '10.420', '10.491', '11.995', '10.495', '10.521', '12.025', '10.525', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS230-AUDIT.md', 'TMPIMAGE240-AUDIT.md', 'tmp/phase-status181', 'tmp/phase-release204', 'tmp/phase-hangsynth165', 'tmp/phase-health221', 'tmp/phase-assets230', 'tmp/phase-devsess42', 'tmp/phase-push278', 'tmp/phase-tmpimage241', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-assets228', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
