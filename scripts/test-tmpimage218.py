#!/usr/bin/env python3
"""TMPIMAGE218 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE218-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage218")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 31', 'NONZERO_PHASE_DIRS_LIVE 7', 'ZERO_PHASE_DIRS_LIVE 24', 'NONZERO_TOTAL_BYTES_DEPTH2 7668347', 'NONZERO_TOTAL_BYTES_DU 1366815371', 'ALL_PHASE_DU_TOTAL 1367138202', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7668347-7671829=-3482', '1366815371-1366818853=-3482', '1367138202-1367141684=-3482', '31-30=1', '7-7=0', '24-23=1', '7671829-3220-49647-3822+16138+32259+4810=7668347', '-3220-49647-3822+16138+32259+4810=-3482', '3220+49647+3822=56689', '16138+32259+4810=53207', '53207-56689=-3482', '11997+16138+32259+1668659+117808+5816676+4810=7668347', '430722241+16138+32259+929689528+117808+6232587+4810=1366815371', '1366815371+322831=1367138202', '7522009088-7529111552=-7102464', '7522009088', '7529111552', 'DF_FREE_LIVE 7522009088', '929689528', '430722241', '6232587', '117808', '322831', '16138', '32259', '4810', '3220', '3822', '49647', '-3482', '-7102464', '22095', '4200', '33145', '21244', '13.790', '13.168', '13.044', '10.933', '2026-12-12T08:52:50+02:00', '2026-12-11T08:52:50+02:00', '2026-12-12T08:50:10+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '11.563', '13.067', '11.567', '11.607', '13.112', '11.611', '11.631', '13.135', '11.635', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS209-AUDIT.md', 'TMPIMAGE217-AUDIT.md', 'tmp/phase-status168', 'tmp/phase-release186', 'tmp/phase-hangsynth152', 'tmp/phase-health201', 'tmp/phase-assets209', 'tmp/phase-stockready40', 'tmp/phase-push260', 'tmp/phase-tmpimage218', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-assets208', 'tmp/phase-hangsynth151', 'tmp/phase-health200', 'tmp/phase-status167', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 24(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 31(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
