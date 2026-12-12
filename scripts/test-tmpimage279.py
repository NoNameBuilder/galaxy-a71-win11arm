#!/usr/bin/env python3
"""TMPIMAGE279 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE279-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage279")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 31', 'NONZERO_PHASE_DIRS_LIVE 7', 'ZERO_PHASE_DIRS_LIVE 24', 'NONZERO_TOTAL_BYTES_DEPTH2 7639022', 'NONZERO_TOTAL_BYTES_DU 1366786046', 'ALL_PHASE_DU_TOTAL 1367108877', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7639022-7671742=-32720', '1366786046-1366818766=-32720', '1367108877-1367141597=-32720', '31-29=2', '7-7=0', '24-22=2', '3355+18293+2234-49811-40-6751=-32720', '1668659+11997+5816676+117808+3355+18293+2234=7639022', '929689528+430722241+6232587+117808+3355+18293+2234=1366786046', '1366786046+322831=1367108877', '1366644356+117808=1366762164', '1366762164+2234=1366764398', '1366764398+3355=1366767753', '1366767753+18293=1366786046', '6757588992-6793539584=-35950592', '6757163008-6757588992=-425984', '6757588992-6793519104=-35930112', '8.199-8.165=0.034', '9.703-9.669=0.034', '8.202-8.169=0.033', '6757588992', '6793539584', '6793519104', '6757163008', 'DF_FREE_LIVE 6757588992', 'DF_FREE_END 6757163008', '929689528', '430722241', '6232587', '117808', '322831', '49811', '40', '6751', '3355', '18293', '2234', '-32720', '-35950592', '-425984', '7639022', '1366786046', '1367108877', '7671742', '61162', '30333', '22822', '20804', '16527', '17.188', '16.566', '16.442', '14.331', '2026-12-12T12:16:42+02:00', '2026-12-11T12:16:42+02:00', '2026-12-12T12:14:42+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '8.165', '9.669', '8.169', '8.199', '9.703', '8.202', '8.232', '9.736', '8.236', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS265-AUDIT.md', 'TMPIMAGE278-AUDIT.md', 'tmp/phase-status202', 'tmp/phase-release240', 'tmp/phase-hangsynth189', 'tmp/phase-health256', 'tmp/phase-assets265', 'tmp/phase-devsess50', 'tmp/phase-push301', 'tmp/phase-tmpimage279', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-hangsynth188', 'tmp/phase-pitgate47', 'tmp/phase-assets263', 'tmp/phase-status201', 'tmp/phase-health254', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 24(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 31(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
