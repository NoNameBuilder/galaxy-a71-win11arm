#!/usr/bin/env python3
"""TMPIMAGE303 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE303-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage303")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 7', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7681904', 'NONZERO_TOTAL_BYTES_DU 1366828928', 'ALL_PHASE_DU_TOTAL 1367151759', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '7681904-7666560=15344', '1366828928-1366813584=15344', '1367151759-1367136415=15344', '30-32=-2', '7-7=0', '23-25=-2', '34140+5897+20522-45215=15344', '34140+11997+1668659+117808+5816676+26727+5897=7681904', '34140+430722241+929689528+117808+6232587+26727+5897=1366828928', '1366828928+322831=1367151759', '7666560+15344=7681904', '1366813584+15344=1366828928', '1366644356+117808=1366762164', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '26727-6205=20522', '27453+17762=45215', '6404911104-6431821824=-26910720', '6404878336-6404911104=-32768', '6404878336-6431236096=-26357760', '7.415-7.381=0.034', '8.919-8.885=0.034', '7.419-7.385=0.034', '6404911104', '6431821824', 'DF_FREE_LIVE 6404911104', 'DF_FREE_END 6404878336', '6431236096', '929689528', '430722241', '6232587', '117808', '322831', '34140', '26727', '5897', '20522', '45215', '15344', '2024-02-29T09:57:41+02:00', '7.381', '8.885', '7.385', '7.415', '8.919', '7.419', '7.442', '8.946', '7.445', '2026-12-12T13:03:45+02:00', '2026-12-11T13:03:45+02:00', '2026-12-12T13:01:42+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS287-AUDIT.md', 'TMPIMAGE302-AUDIT.md', 'tmp/phase-status216', 'tmp/phase-release263', 'tmp/phase-hangsynth202', 'tmp/phase-health275', 'tmp/phase-assets287', 'tmp/phase-pitgate52', 'tmp/phase-push314', 'tmp/phase-tmpimage303', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-release264', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', '17.972', '17.350', '17.226', '15.115', '29477', '60742', '30171', '18379', '9508', 'ASSETS287']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 23,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 7,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 30,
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
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
