#!/usr/bin/env python3
"""TMPIMAGE290 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE290-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage290")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 4', 'ZERO_PHASE_DIRS_LIVE 26', 'NONZERO_TOTAL_BYTES_DEPTH2 7615140', 'NONZERO_TOTAL_BYTES_DU 1366762164', 'ALL_PHASE_DU_TOTAL 1367084995', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7615140-7615140=0', '1366762164-1366762164=0', '1367084995-1367084995=0', '30-27=3', '4-4=0', '26-23=3', '1668659+11997+5816676+117808=7615140', '929689528+430722241+6232587+117808=1366762164', '1366762164+322831=1367084995', '1366644356+117808=1366762164', '6423859200-6435442688=-11583488', '6423580672-6423859200=-278528', '6423580672-6435434496=-11853824', '7.814-7.790=0.024', '9.318-9.294=0.024', '7.818-7.794=0.024', '6423859200', '6423580672', '6435442688', '6435434496', 'DF_FREE_LIVE 6423859200', 'DF_FREE_END 6423580672', '929689528', '430722241', '6232587', '117808', '322831', '29863', '3778', '25379', '7834', '4614', '20697', '-11583488', '-11853824', '-278528', '7615140', '1366762164', '1367084995', '17.563', '16.940', '16.816', '14.706', '2026-12-12T12:39:12+02:00', '2026-12-11T12:39:12+02:00', '2026-12-12T12:37:46+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '2024-02-29T09:57:41+02:00', '7.790', '9.294', '7.794', '7.814', '9.318', '7.818', '7.836', '9.340', '7.840', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS275-AUDIT.md', 'TMPIMAGE289-AUDIT.md', 'tmp/phase-status209', 'tmp/phase-release251', 'tmp/phase-hangsynth196', 'tmp/phase-shafix100', 'tmp/phase-assets275', 'tmp/phase-stockready55', 'tmp/phase-push307', 'tmp/phase-tmpimage290', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-assets276', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 26(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 4(?!\d)",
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
        if fails:
            print(f"SEED_EXPECTED_FAIL fails={fails}")
            return 1
        print("SEED_UNEXPECTED_PASS")
        return 0
    fails = check(AUDIT) + live_fails()
    if fails:
        print(f"FAIL fails={fails}")
        return 1
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 26 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
