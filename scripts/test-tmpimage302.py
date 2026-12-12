#!/usr/bin/env python3
"""TMPIMAGE302 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE302-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage302")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 32', 'NONZERO_PHASE_DIRS_LIVE 7', 'ZERO_PHASE_DIRS_LIVE 25', 'NONZERO_TOTAL_BYTES_DEPTH2 7666560', 'NONZERO_TOTAL_BYTES_DU 1366813584', 'ALL_PHASE_DU_TOTAL 1367136415', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '7666560-7615140=51420', '1366813584-1366762164=51420', '1367136415-1367084995=51420', '32-28=4', '7-4=3', '25-24=1', '27453+6205+17762=51420', '27453+11997+1668659+117808+5816676+6205+17762=7666560', '27453+430722241+929689528+117808+6232587+6205+17762=1366813584', '1366813584+322831=1367136415', '1366762164+51420=1366813584', '7615140+51420=7666560', '1366644356+117808=1366762164', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '6431821824-6444163072=-12341248', '6431236096-6431821824=-585728', '6431236096-6448283648=-17047552', '7.442-7.415=0.027', '8.946-8.919=0.027', '7.445-7.419=0.026', '6431821824', '6444163072', 'DF_FREE_LIVE 6431821824', 'DF_FREE_END 6431236096', '6448283648', '929689528', '430722241', '6232587', '117808', '322831', '27453', '6205', '17762', '51420', '2024-02-29T09:57:41+02:00', '7.415', '8.919', '7.419', '7.442', '8.946', '7.445', '7.490', '8.995', '7.494', '2026-12-12T13:01:42+02:00', '2026-12-11T13:01:42+02:00', '2026-12-12T13:00:07+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS286-AUDIT.md', 'TMPIMAGE301-AUDIT.md', 'tmp/phase-status215', 'tmp/phase-release263', 'tmp/phase-hangsynth202', 'tmp/phase-health274', 'tmp/phase-assets286', 'tmp/phase-stocksess56', 'tmp/phase-push314', 'tmp/phase-tmpimage302', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', '17.938', '17.315', '17.191', '15.081', '27026', '58089', '30258', '25727', '18038', 'ASSETS286']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 25,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 7,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 32,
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
    print("PASS PHASE_DIRS_EXCL_OWN 32 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
