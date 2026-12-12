#!/usr/bin/env python3
"""TMPIMAGE214 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE214-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage214")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 29', 'NONZERO_PHASE_DIRS_LIVE 5', 'ZERO_PHASE_DIRS_LIVE 24', 'NONZERO_TOTAL_BYTES_DEPTH2 7618924', 'NONZERO_TOTAL_BYTES_DU 1366765948', 'ALL_PHASE_DU_TOTAL 1367088779', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7618924-7618389=535', '1366765948-1366765413=535', '1367088779-1367088244=535', '29-31=-2', '5-5=0', '24-26=-2', '7618389-3249+3784=7618924', '-3249+3784=535', '11997+1668659+117808+5816676+3784=7618924', '430722241+929689528+117808+6232587+3784=1366765948', '1366765948+322831=1367088779', '7540678656-7551410176=-10731520', '7540678656', '7551410176', 'DF_FREE_LIVE 7540678656', '929689528', '430722241', '6232587', '117808', '322831', '3784', '3249', '535', '-10731520', '43410', '30166', '24210', '27893', '8884', '3848', '20777', '13.655', '13.032', '12.908', '10.797', '2026-12-12T08:44:43+02:00', '2026-12-11T08:44:43+02:00', '2026-12-12T08:42:46+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '11.698', '13.202', '11.702', '11.731', '13.235', '11.735', '11.764', '13.268', '11.768', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS205-AUDIT.md', 'TMPIMAGE213-AUDIT.md', 'tmp/phase-status164', 'tmp/phase-release181', 'tmp/phase-hangsynth149', 'tmp/phase-health197', 'tmp/phase-assets205', 'tmp/phase-pitgate34', 'tmp/phase-push257', 'tmp/phase-tmpimage214', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-assets206', 'tmp/phase-health198', 'tmp/phase-push258', 'tmp/phase-stocksess37', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
