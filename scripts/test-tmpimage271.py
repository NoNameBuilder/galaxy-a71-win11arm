#!/usr/bin/env python3
"""TMPIMAGE271 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE271-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage271")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 29', 'NONZERO_PHASE_DIRS_LIVE 5', 'ZERO_PHASE_DIRS_LIVE 24', 'NONZERO_TOTAL_BYTES_DEPTH2 7619245', 'NONZERO_TOTAL_BYTES_DU 1366766269', 'ALL_PHASE_DU_TOTAL 1367089100', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7619245-7618566=679', '1366766269-1366765590=679', '1367089100-1367088421=679', '29-30=-1', '5-5=0', '24-25=-1', '0+679=679', '4105-3426=679', '1668659+11997+5816676+117808+4105=7619245', '430722241+929689528+6232587+117808+4105=1366766269', '1366766269+322831=1367089100', '6992601088-6993514496=-913408', '6992601088-6999162880=-6561792', '6992601088-7006502912=-13901824', '6992588800-6992601088=-12288', '6992601088', '6993514496', 'DF_FREE_LIVE 6992601088', 'DF_FREE_END 6992588800', '929689528', '430722241', '6232587', '117808', '322831', '4105', '679', '7618566', '1366765590', '1367088421', '-913408', '-6561792', '-13901824', '-12288', '64631', '29422', '16307', '20337', '15.929', '15.306', '15.182', '13.071', '2026-12-12T11:01:09+02:00', '2026-12-11T11:01:09+02:00', '2026-12-12T10:59:32+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '9.424', '10.928', '9.428', '9.451', '10.955', '9.455', '9.477', '10.981', '9.481', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS258-AUDIT.md', 'TMPIMAGE270-AUDIT.md', 'tmp/phase-status198', 'tmp/phase-release232', 'tmp/phase-hangsynth184', 'tmp/phase-health248', 'tmp/phase-assets258', 'tmp/phase-phoneready48', 'tmp/phase-push296', 'tmp/phase-tmpimage271', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-health249', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 24(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 5(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 29(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
