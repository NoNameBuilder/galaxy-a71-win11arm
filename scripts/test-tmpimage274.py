#!/usr/bin/env python3
"""TMPIMAGE274 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE274-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage274")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 8', 'ZERO_PHASE_DIRS_LIVE 22', 'NONZERO_TOTAL_BYTES_DEPTH2 7672447', 'NONZERO_TOTAL_BYTES_DU 1366819471', 'ALL_PHASE_DU_TOTAL 1367142302', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7672447-7665709=6738', '1366819471-1366812733=6738', '1367142302-1367135564=6738', '30-30=0', '8-6=2', '22-24=-2', '2311+4387+40=6738', '2882-2842=40', '1668659+11997+5816676+117808+47727+2882+2311+4387=7672447', '430722241+929689528+6232587+117808+47727+2882+2311+4387=1366819471', '1366819471+322831=1367142302', '6539292672-6542139392=-2846720', '6539292672-6541246464=-1953792', '6539292672', '6542139392', 'DF_FREE_LIVE 6539292672', 'DF_FREE_END 6539292672', '929689528', '430722241', '6232587', '117808', '322831', '2882', '47727', '2311', '4387', '2842', '6738', '-2846720', '-1953792', '7665709', '1366812733', '1367135564', '22106', '29271', '10340', '17.036', '16.413', '16.289', '14.178', '2026-12-12T12:07:34+02:00', '2026-12-11T12:07:34+02:00', '2026-12-12T12:05:56+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '8.318', '9.822', '8.321', '8.345', '9.849', '8.348', '9.404', '10.908', '9.407', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS260-AUDIT.md', 'TMPIMAGE273-AUDIT.md', 'tmp/phase-status200', 'tmp/phase-release235', 'tmp/phase-hangsynth185', 'tmp/phase-health252', 'tmp/phase-assets260', 'tmp/phase-pitgate46', 'tmp/phase-push298', 'tmp/phase-tmpimage274', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-health251', 'tmp/phase-stocksess50', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 8(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 8 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
