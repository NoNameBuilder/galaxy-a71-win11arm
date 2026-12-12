#!/usr/bin/env python3
"""TMPIMAGE198 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE198-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage198")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 31', 'NONZERO_PHASE_DIRS_LIVE 7', 'ZERO_PHASE_DIRS_LIVE 24', 'NONZERO_TOTAL_BYTES_DEPTH2 7628005', 'NONZERO_TOTAL_BYTES_DU 1366775029', 'ALL_PHASE_DU_TOTAL 1367097860', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7628005-7632380=-4375', '1366775029-1366779404=-4375', '1367097860-1367102235=-4375', '31-29=2', '7-6=1', '24-23=1', '7632380-4375=7628005', '2855+5887+4123=12865', '2793+14447=17240', '12865-17240=-4375', '11997+1668659+117808+5816676+2855+4123+5887=7628005', '430722241+929689528+117808+6232587+2855+4123+5887=1366775029', '1366775029+322831=1367097860', '7644282880-7643394048=888832', '7644282880-7655653376=-11370496', '7644282880-7659597824=-15314944', '7644282880-7668420608=-24137728', '7644282880-7670980608=-26697728', '7644282880-7678676992=-34394112', '7644282880-7659601920=-15319040', '7644282880-7688757248=-44474368', '7644282880-7702106112=-57823232', '7644282880-7712190464=-67907584', '7644282880-7719309312=-75026432', '7644282880-7721402368=-77119488', '7644282880-7729848320=-85565440', '7644282880-7729963008=-85680128', '7644282880-7738093568=-93810688', '7644282880-7739711488=-95428608', '7644282880-7757783040=-113500160', '7644282880-7763193856=-118910976', '7644282880', '7643394048', '7655653376', '7659597824', '7668420608', '7670980608', '7678676992', '7659601920', '7688757248', '7702106112', '7712190464', '7719309312', '7721402368', '7729848320', '7729963008', '7738093568', '7739711488', '7757783040', '7763193856', 'DF_FREE_LIVE 7644282880', '929689528', '430722241', '6232587', '117808', '322831', '2855', '5887', '4123', '12865', '17240', '-4375', '888832', '51324', '30526', '13.169', '12.547', '12.423', '10.312', '2026-12-12T08:15:36+02:00', '2026-12-11T08:15:36+02:00', '2026-12-12T08:13:55+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '12.183', '13.688', '12.187', '12.212', '13.716', '12.216', '12.245', '13.749', '12.249', '12.282', '13.786', '12.286', '12.323', '13.827', '12.327', '12.354', '13.858', '12.358', '12.405', '13.909', '12.409', '12.441', '13.945', '12.445', '12.464', '13.969', '12.468', '12.499', '14.003', '12.502', '12.540', '14.044', '12.544', '12.565', '14.069', '12.569', '12.606', '14.110', '12.610', '12.631', '14.135', '12.635', '12.668', '14.172', '12.672', '12.696', '14.200', '12.700', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS191-AUDIT.md', 'TMPIMAGE197-AUDIT.md', 'tmp/phase-status153', 'tmp/phase-release167', 'tmp/phase-hangsynth140', 'tmp/phase-health186', 'tmp/phase-assets191', 'tmp/phase-devsess34', 'tmp/phase-push246', 'tmp/phase-tmpimage198', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-release168', 'tmp/phase-assets190', 'tmp/phase-push245', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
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
        try:
            os.remove(seed)
        except FileNotFoundError:
            pass
        # ponytail: seed self-clean must not delete census scratch contents needed later; rmdir only if empty
        try:
            os.rmdir(SCRATCH)
        except OSError:
            pass
        if fails:
            print(f"SEED_EXPECTED_FAIL fails={fails}")
            return 1
        print("SEED_UNEXPECTED_PASS")
        return 0
    fails = check(AUDIT) + live_fails()
    if fails:
        print(f"FAIL fails={fails}")
        return 1
    print("PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 "
          "ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
