#!/usr/bin/env python3
"""TMPIMAGE236 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE236-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage236")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 31', 'NONZERO_PHASE_DIRS_LIVE 5', 'ZERO_PHASE_DIRS_LIVE 26', 'NONZERO_TOTAL_BYTES_DEPTH2 7623641', 'NONZERO_TOTAL_BYTES_DU 1366770665', 'ALL_PHASE_DU_TOTAL 1367093496', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7623641-7626594=-2953', '1366770665-1366773618=-2953', '1367093496-1367096449=-2953', '31-29=2', '5-7=-2', '26-22=4', '8501-1776-4057-5621=-2953', '8501-1776=6725', '6725-4057=2668', '2668-5621=-2953', '11997+1668659+8501+117808+5816676=7623641', '430722241+929689528+8501+117808+6232587=1366770665', '1366770665+322831=1367093496', '7395586048-7396134912=-548864', '7395405824-7395586048=-180224', '7395586048', '7396134912', '7395405824', 'DF_FREE_LIVE 7395586048', 'DF_FREE_END 7395405824', '929689528', '430722241', '6232587', '117808', '322831', '8501', '4057', '5621', '1776', '-2953', '-548864', '-180224', '21547', '33164', '9560', '14.734', '14.111', '13.987', '11.877', '2026-12-12T09:49:27+02:00', '2026-12-11T09:49:27+02:00', '2026-12-12T09:47:41+02:00', '2026-12-12T09:49:29+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '10.619', '12.123', '10.623', '10.649', '12.153', '10.653', '10.674', '12.180', '10.678', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS223-AUDIT.md', 'TMPIMAGE235-AUDIT.md', 'tmp/phase-status179', 'tmp/phase-release200', 'tmp/phase-hangsynth162', 'tmp/phase-health215', 'tmp/phase-assets223', 'tmp/phase-pitgate38', 'tmp/phase-push274', 'tmp/phase-tmpimage236', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-devsess41', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 26(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 5(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 26 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
