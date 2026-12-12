#!/usr/bin/env python3
"""TMPIMAGE215 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE215-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage215")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 24', 'NONZERO_TOTAL_BYTES_DEPTH2 7675862', 'NONZERO_TOTAL_BYTES_DU 1366822886', 'ALL_PHASE_DU_TOTAL 1367145717', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7675862-7618924=56938', '1366822886-1366765948=56938', '1367145717-1367088779=56938', '30-29=1', '6-5=1', '24-24=0', '7618924-3784+54962+5760=7675862', '-3784+54962+5760=56938', '54962+5760=60722', '11997+1668659+54962+117808+5816676+5760=7675862', '430722241+929689528+54962+117808+6232587+5760=1366822886', '1366822886+322831=1367145717', '7537676288-7540678656=-3002368', '7537676288', '7540678656', 'DF_FREE_LIVE 7537676288', '929689528', '430722241', '6232587', '117808', '322831', '54962', '5760', '3784', '56938', '-3002368', '41993', '30652', '6376', '28861', '20098', '20577', '13.692', '13.069', '12.946', '10.835', '2026-12-12T08:46:57+02:00', '2026-12-11T08:46:57+02:00', '2026-12-12T08:44:43+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '11.661', '13.165', '11.665', '11.698', '13.202', '11.702', '11.731', '13.235', '11.735', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS206-AUDIT.md', 'TMPIMAGE214-AUDIT.md', 'tmp/phase-status165', 'tmp/phase-release182', 'tmp/phase-hangsynth150', 'tmp/phase-shafix85', 'tmp/phase-assets206', 'tmp/phase-devsess37', 'tmp/phase-push258', 'tmp/phase-tmpimage215', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-assets207', 'tmp/phase-health198', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 24(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 30(?!\d)",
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
        # scratch may still hold census.py this lane; only rmdir if empty (self-clean seed copy above)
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
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
