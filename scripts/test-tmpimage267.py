#!/usr/bin/env python3
"""TMPIMAGE267 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE267-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage267")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 4', 'ZERO_PHASE_DIRS_LIVE 26', 'NONZERO_TOTAL_BYTES_DEPTH2 7615140', 'NONZERO_TOTAL_BYTES_DU 1366762164', 'ALL_PHASE_DU_TOTAL 1367084995', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7615140-7622135=-6995', '1366762164-1366769159=-6995', '1367084995-1367091990=-6995', '30-31=-1', '4-6=-2', '26-25=1', '3275+3720=6995', '0-6995=-6995', '1668659+11997+5816676+117808=7615140', '430722241+929689528+6232587+117808=1366762164', '1366762164+322831=1367084995', '7014395904-7026245632=-11849728', '7014293504-7014395904=-102400', '7014293504-7026245632=-11952128', '7014293504-7026077696=-11784192', '7014395904', '7026245632', 'DF_FREE_LIVE 7014395904', 'DF_FREE_END 7014293504', '929689528', '430722241', '6232587', '117808', '322831', '3275', '3720', '7622135', '1366769159', '1367091990', '-11849728', '-102400', '-11952128', '-11784192', '-6995', '61145', '16984', '10859', '15.821', '15.199', '15.075', '12.964', '2026-12-12T10:54:42+02:00', '2026-12-11T10:54:42+02:00', '2026-12-12T10:53:27+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '9.532', '11.036', '9.536', '9.553', '11.057', '9.557', '9.598', '11.102', '9.602', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS255-AUDIT.md', 'TMPIMAGE266-AUDIT.md', 'tmp/phase-status196', 'tmp/phase-release229', 'tmp/phase-hangsynth181', 'tmp/phase-health245', 'tmp/phase-assets255', 'tmp/phase-stockready50', 'tmp/phase-push294', 'tmp/phase-tmpimage267', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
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
