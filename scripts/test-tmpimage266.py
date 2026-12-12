#!/usr/bin/env python3
"""TMPIMAGE266 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE266-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage266")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 31', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 25', 'NONZERO_TOTAL_BYTES_DEPTH2 7622135', 'NONZERO_TOTAL_BYTES_DU 1366769159', 'ALL_PHASE_DU_TOTAL 1367091990', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7622135-7759021=-136886', '1366769159-1366906045=-136886', '1367091990-1367228876=-136886', '31-31=0', '6-7=-1', '25-24=1', '3275+3720=6995', '134228+2767+6886=143881', '6995-143881=-136886', '1668659+11997+5816676+117808+3275+3720=7622135', '430722241+929689528+6232587+117808+3275+3720=1366769159', '1366769159+322831=1367091990', '7026245632-7026618368=-372736', '7026077696-7026245632=-167936', '7026077696-7026618368=-540672', '7026245632', '7026618368', 'DF_FREE_LIVE 7026245632', 'DF_FREE_END 7026077696', '929689528', '430722241', '6232587', '117808', '322831', '3275', '3720', '134228', '6886', '2767', '7759021', '1366906045', '1367228876', '-372736', '-167936', '-540672', '-136886', '4786', '15.800', '15.178', '15.054', '12.943', '2026-12-12T10:53:27+02:00', '2026-12-11T10:53:27+02:00', '2026-12-12T10:50:43+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '9.553', '11.057', '9.557', '9.598', '11.102', '9.602', '9.666', '11.170', '9.670', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS254-AUDIT.md', 'TMPIMAGE265-AUDIT.md', 'tmp/phase-status196', 'tmp/phase-release228', 'tmp/phase-hangsynth181', 'tmp/phase-health245', 'tmp/phase-assets254', 'tmp/phase-stockready50', 'tmp/phase-push293', 'tmp/phase-tmpimage266', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 25(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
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
        if fails:
            print(f"SEED_EXPECTED_FAIL fails={fails}")
            return 1
        print("SEED_UNEXPECTED_PASS")
        return 0
    fails = check(AUDIT) + live_fails()
    if fails:
        print(f"FAIL fails={fails}")
        return 1
    print("PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
