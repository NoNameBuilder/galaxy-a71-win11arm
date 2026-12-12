#!/usr/bin/env python3
"""TMPIMAGE265 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE265-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage265")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 31', 'NONZERO_PHASE_DIRS_LIVE 7', 'ZERO_PHASE_DIRS_LIVE 24', 'NONZERO_TOTAL_BYTES_DEPTH2 7759021', 'NONZERO_TOTAL_BYTES_DU 1366906045', 'ALL_PHASE_DU_TOTAL 1367228876', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7759021-7635145=123876', '1366906045-1366782169=123876', '1367228876-1367105000=123876', '31-30=1', '7-7=0', '24-23=1', '123876-0=123876', '1668659+11997+5816676+117808+2767+134228+6886=7759021', '430722241+929689528+6232587+117808+2767+134228+6886=1366906045', '1366906045+322831=1367228876', '2767+6886=9653', '3422+3868=7290', '134228-12715=121513', '9653+121513-7290=123876', '7026618368-7042039808=-15421440', '7026614272-7026618368=-4096', '7026618368-7042031616=-15413248', '7026618368', '7042039808', 'DF_FREE_LIVE 7026618368', 'DF_FREE_END 7026614272', '929689528', '430722241', '6232587', '117808', '322831', '2767', '134228', '6886', '3422', '3868', '12715', '7635145', '1366782169', '1367105000', '-15421440', '-4096', '-15413248', '123876', '60003', '29531', '12482', '15.755', '15.132', '15.009', '12.898', '2026-12-12T10:50:43+02:00', '2026-12-11T10:50:43+02:00', '2026-12-12T10:46:40+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '9.598', '11.102', '9.602', '9.666', '11.170', '9.670', '9.696', '11.201', '9.700', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS253-AUDIT.md', 'TMPIMAGE264-AUDIT.md', 'tmp/phase-status195', 'tmp/phase-release227', 'tmp/phase-hangsynth180', 'tmp/phase-health244', 'tmp/phase-assets253', 'tmp/phase-photorec45', 'tmp/phase-push293', 'tmp/phase-tmpimage265', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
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
