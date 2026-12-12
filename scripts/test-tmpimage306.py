#!/usr/bin/env python3
"""TMPIMAGE306 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE306-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage306")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 31', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 25', 'NONZERO_TOTAL_BYTES_DEPTH2 7623183', 'NONZERO_TOTAL_BYTES_DU 1366770207', 'ALL_PHASE_DU_TOTAL 1367093038', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '7623183-7621691=1492', '1366770207-1366768715=1492', '1367093038-1367091546=1492', '31-29=2', '6-7=-1', '25-22=3', '3214+1528=4742', '2914+336=3250', '4742-3250=1492', '3214+4829=8043', '4829-3301=1528', '3214+11997+1668659+117808+5816676+4829=7623183', '3214+430722241+929689528+117808+6232587+4829=1366770207', '1366770207+322831=1367093038', '7621691+1492=7623183', '1366768715+1492=1366770207', '1367091546+1492=1367093038', '25+6=31', '117808+3214+4829=125851', '7623183-7497332=125851', '1366770207-1366644356=125851', '1366644356+125851=1366770207', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '6390804480-6415126528=-24322048', '6378074112-6390804480=-12730368', '6378074112-6414774272=-36700160', '6378074112-6415126528=-37052416', '6390804480-6414774272=-23969792', '7.323-7.299=0.024', '8.827-8.803=0.024', '7.327-7.303=0.024', '6390804480', '6415126528', '6378074112', '6414774272', '-24322048', '-12730368', '-36700160', '-37052416', '-23969792', 'DF_FREE_LIVE 6390804480', 'DF_FREE_END 6378074112', '929689528', '430722241', '6232587', '117808', '322831', '3214', '4829', '1528', '3250', '4742', '1492', '8043', '2024-02-29T09:57:41+02:00', '7.299', '8.803', '7.303', '7.323', '8.827', '7.327', '7.347', '8.851', '7.351', '2026-12-12T13:08:42+02:00', '2026-12-11T13:08:42+02:00', '2026-12-12T13:07:15+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS290-AUDIT.md', 'TMPIMAGE305-AUDIT.md', 'tmp/phase-status218', 'tmp/phase-release267', 'tmp/phase-hangsynth204', 'tmp/phase-health278', 'tmp/phase-assets290', 'tmp/phase-stockready58', 'tmp/phase-push316', 'tmp/phase-tmpimage306', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', '18.054', '17.432', '17.308', '15.197', '30203', '23725', '8845', 'ASSETS290']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 25,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 6,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 31,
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
    print("PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
