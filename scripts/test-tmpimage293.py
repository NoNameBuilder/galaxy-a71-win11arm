#!/usr/bin/env python3
"""TMPIMAGE293 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE293-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage293")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 29', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7685514', 'NONZERO_TOTAL_BYTES_DU 1366832538', 'ALL_PHASE_DU_TOTAL 1367155369', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '7685514-7655593=29921', '1366832538-1366802617=29921', '1367155369-1367125448=29921', '29-32=-3', '6-7=-1', '23-25=-2', '11997+1668659+68379+117808+5816676+1995=7685514', '430722241+929689528+68379+117808+6232587+1995=1366832538', '1366832538+322831=1367155369', '1366644356+68379+117808+1995=1366832538', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '6674833408-6387224576=287608832', '6674833408-6674833408=0', '6674833408-6387191808=287641600', '7.734-7.699=0.035', '9.239-9.204=0.035', '7.738-7.703=0.035', '68379-0=68379', '17353+8705+14395=40453', '1995=1995', '6674833408', '6387224576', '6387191808', 'DF_FREE_LIVE 6674833408', 'DF_FREE_END 6674833408', '929689528', '430722241', '6232587', '117808', '322831', '2024-02-29T09:57:41+02:00', '7.699', '9.204', '7.703', '7.734', '9.239', '7.738', '7.758', '9.262', '7.762', '2026-12-12T12:44:39+02:00', '2026-12-11T12:44:39+02:00', '2026-12-12T12:42:33+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS278-AUDIT.md', 'TMPIMAGE292-AUDIT.md', 'tmp/phase-status210', 'tmp/phase-release254', 'tmp/phase-hangsynth197', 'tmp/phase-health268', 'tmp/phase-assets278', 'tmp/phase-devsess53', 'tmp/phase-push309', 'tmp/phase-tmpimage293', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', '17.654', '17.031', '16.907', '14.796', '67439', '30374', '21925', '27256', '22176']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 23,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 6,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 29,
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
