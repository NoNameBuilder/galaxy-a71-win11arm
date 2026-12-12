#!/usr/bin/env python3
"""TMPIMAGE272 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE272-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage272")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 28', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 22', 'NONZERO_TOTAL_BYTES_DEPTH2 7670216', 'NONZERO_TOTAL_BYTES_DU 1366817240', 'ALL_PHASE_DU_TOTAL 1367140071', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7670216-7619245=50971', '1366817240-1366766269=50971', '1367140071-1367089100=50971', '28-29=-1', '6-5=1', '22-24=-2', '48957+6119-4105=50971', '1668659+11997+5816676+117808+48957+6119=7670216', '430722241+929689528+6232587+117808+48957+6119=1366817240', '1366817240+322831=1367140071', '6978547712-6992601088=-14053376', '6978445312-6978547712=-102400', '6978547712', '6992601088', 'DF_FREE_LIVE 6978547712', 'DF_FREE_END 6978445312', '929689528', '430722241', '6232587', '117808', '322831', '48957', '6119', '4105', '50971', '7619245', '1366766269', '1367089100', '-14053376', '-102400', '29549', '16001', '20337', '12672', '4340', '15.949', '15.327', '15.203', '13.092', '2026-12-12T11:02:24+02:00', '2026-12-11T11:02:24+02:00', '2026-12-12T11:01:09+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '9.404', '10.908', '9.407', '9.424', '10.928', '9.428', '9.451', '10.955', '9.455', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS258-AUDIT.md', 'TMPIMAGE271-AUDIT.md', 'tmp/phase-status199', 'tmp/phase-release233', 'tmp/phase-hangsynth184', 'tmp/phase-health249', 'tmp/phase-assets258', 'tmp/phase-phoneready48', 'tmp/phase-push296', 'tmp/phase-tmpimage272', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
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
        if fails:
            print(f"SEED_EXPECTED_FAIL fails={fails}")
            return 1
        print("SEED_UNEXPECTED_PASS")
        return 0
    fails = check(AUDIT) + live_fails()
    if fails:
        print(f"FAIL fails={fails}")
        return 1
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
