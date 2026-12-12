#!/usr/bin/env python3
"""TMPIMAGE217 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE217-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage217")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 7', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7671829', 'NONZERO_TOTAL_BYTES_DU 1366818853', 'ALL_PHASE_DU_TOTAL 1367141684', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7671829-7623357=48472', '1366818853-1366770381=48472', '1367141684-1367093212=48472', '30-31=-1', '7-6=1', '23-25=-2', '7623357-6301-1916+3220+3822+49647=7671829', '-6301-1916+3220+3822+49647=48472', '6301+1916=8217', '3220+3822=7042', '7042+49647=56689', '56689-8217=48472', '11997+3220+1668659+49647+117808+5816676+3822=7671829', '430722241+3220+929689528+49647+117808+6232587+3822=1366818853', '1366818853+322831=1367141684', '7529111552-7536984064=-7872512', '7529111552', '7536984064', 'DF_FREE_LIVE 7529111552', '929689528', '430722241', '6232587', '117808', '322831', '3220', '3822', '49647', '6301', '1916', '48472', '-7872512', '30738', '12446', '32050', '21024', '4124', '13.746', '13.123', '12.999', '10.888', '2026-12-12T08:50:10+02:00', '2026-12-11T08:50:10+02:00', '2026-12-12T08:48:45+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '11.607', '13.112', '11.611', '11.631', '13.135', '11.635', '11.661', '13.165', '11.665', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS208-AUDIT.md', 'TMPIMAGE216-AUDIT.md', 'tmp/phase-status167', 'tmp/phase-release184', 'tmp/phase-hangsynth151', 'tmp/phase-health200', 'tmp/phase-assets208', 'tmp/phase-phoneready37', 'tmp/phase-push259', 'tmp/phase-tmpimage217', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-health199', 'tmp/phase-photorec35', 'tmp/phase-status166', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 23(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
