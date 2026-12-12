#!/usr/bin/env python3
"""TMPIMAGE246 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE246-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage246")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 28', 'NONZERO_PHASE_DIRS_LIVE 5', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7618476', 'NONZERO_TOTAL_BYTES_DU 1366765500', 'ALL_PHASE_DU_TOTAL 1367088331', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7618476-7705051=-86575', '1366765500-1366852075=-86575', '1367088331-1367174906=-86575', '28-29=-1', '5-7=-2', '23-22=1', '3336-50754-31187-7970=-86575', '11997+1668659+3336+117808+5816676=7618476', '430722241+929689528+3336+117808+6232587=1366765500', '1366765500+322831=1367088331', '7318528000-7326175232=-7647232', '7317651456-7326113792=-8462336', '7317651456-7326175232=-8523776', '7317651456-7318528000=-876544', '7318528000', '7326175232', '7317651456', '7326113792', 'DF_FREE_LIVE 7318528000', 'DF_FREE_END 7317651456', '929689528', '430722241', '6232587', '117808', '322831', '3336', '7705051', '1366852075', '1367174906', '-7647232', '-8462336', '-8523776', '-876544', '-86575', '20371', '63064', '31372', '40733', '20497', '4361', '15.122', '14.500', '14.376', '12.265', '2026-12-12T10:12:46+02:00', '2026-12-11T10:12:46+02:00', '2026-12-12T10:09:57+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '10.231', '11.735', '10.235', '10.278', '11.782', '10.282', '10.304', '11.808', '10.307', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS236-AUDIT.md', 'TMPIMAGE245-AUDIT.md', 'tmp/phase-status184', 'tmp/phase-release208', 'tmp/phase-hangsynth169', 'tmp/phase-health226', 'tmp/phase-assets236', 'tmp/phase-devsess43', 'tmp/phase-push281', 'tmp/phase-tmpimage246', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 23(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 5(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
