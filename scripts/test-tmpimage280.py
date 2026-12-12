#!/usr/bin/env python3
"""TMPIMAGE280 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE280-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage280")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 29', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7650666', 'NONZERO_TOTAL_BYTES_DU 1366797690', 'ALL_PHASE_DU_TOTAL 1367120521', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7650666-7639022=11644', '1366797690-1366786046=11644', '1367120521-1367108877=11644', '29-31=-2', '6-7=-1', '23-24=-1', '3164+32362-3355-18293-2234=11644', '1668659+11997+5816676+117808+3164+32362=7650666', '929689528+430722241+6232587+117808+3164+32362=1366797690', '1366797690+322831=1367120521', '1366644356+117808=1366762164', '1366762164+3164=1366765328', '1366765328+32362=1366797690', '6716620800-6757588992=-40968192', '6716145664-6716620800=-475136', '6716620800-6757163008=-40542208', '8.165-8.127=0.038', '9.669-9.631=0.038', '8.169-8.131=0.038', '6716620800', '6757588992', '6757163008', '6716145664', 'DF_FREE_LIVE 6716620800', 'DF_FREE_END 6716145664', '929689528', '430722241', '6232587', '117808', '322831', '3355', '3164', '32362', '18293', '2234', '-40968192', '-475136', '-40542208', '11644', '7650666', '1366797690', '1367120521', '7639022', '54409', '29669', '23689', '10892', '16094', '17.226', '16.603', '16.479', '14.368', '2026-12-12T12:18:58+02:00', '2026-12-11T12:18:58+02:00', '2026-12-12T12:16:42+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '8.127', '9.631', '8.131', '8.165', '9.669', '8.169', '8.199', '9.703', '8.202', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS266-AUDIT.md', 'TMPIMAGE279-AUDIT.md', 'tmp/phase-status203', 'tmp/phase-release242', 'tmp/phase-hangsynth190', 'tmp/phase-health257', 'tmp/phase-assets266', 'tmp/phase-phoneready50', 'tmp/phase-push302', 'tmp/phase-tmpimage280', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-assets265', 'tmp/phase-health256', 'tmp/phase-push301', 'tmp/phase-release241', 'tmp/phase-status201', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 23(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
