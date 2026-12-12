#!/usr/bin/env python3
"""TMPIMAGE191 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE191-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage191")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 31', 'NONZERO_PHASE_DIRS_LIVE 8', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7661558', 'NONZERO_TOTAL_BYTES_DU 1366808582', 'ALL_PHASE_DU_TOTAL 1367131413', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7661558-7625075=36483', '1366808582-1366772099=36483', '1367131413-1367094930=36483', '31-29=2', '8-7=1', '23-22=1', '7625075+36483=7661558', '-2710+38183+1010=36483', '38183-2710=35473', '35473+1010=36483', '3196+34987=38183', '1323-313=1010', '3196+11997+1668659+117808+5816676+1323+34987+6912=7661558', '3196+430722241+929689528+117808+6232587+1323+34987+6912=1366808582', '1366808582+322831=1367131413', '7659601920-7688757248=-29155328', '7659601920-7702106112=-42504192', '7659601920-7712190464=-52588544', '7659601920-7719309312=-59707392', '7659601920-7721402368=-61800448', '7659601920-7729848320=-70246400', '7659601920-7729963008=-70361088', '7659601920-7738093568=-78491648', '7659601920-7739711488=-80109568', '7659601920-7763193856=-103591936', '7659601920-7757783040=-98181120', '7659601920', '7688757248', '7702106112', '7712190464', '7719309312', '7721402368', '7729848320', '7729963008', '7738093568', '7739711488', '7757783040', '7763193856', 'DF_FREE_LIVE 7659601920', '929689528', '430722241', '6232587', '117808', '322831', '2710', '3196', '34987', '1323', '6912', '38183', '36483', '56031', '28923', '23140', '22174', '10471', '-29155328', '12.912', '12.290', '12.166', '10.055', '2026-12-12T08:00:10+02:00', '2026-12-11T08:00:10+02:00', '2026-12-12T07:58:45+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '12.441', '13.945', '12.445', '12.464', '13.969', '12.468', '12.499', '14.003', '12.502', '12.540', '14.044', '12.544', '12.565', '14.069', '12.569', '12.606', '14.110', '12.610', '12.631', '14.135', '12.635', '12.668', '14.172', '12.672', '12.696', '14.200', '12.700', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS184-AUDIT.md', 'TMPIMAGE190-AUDIT.md', 'tmp/phase-status147', 'tmp/phase-release160', 'tmp/phase-hangsynth135', 'tmp/phase-health177', 'tmp/phase-assets184', 'tmp/phase-phoneready32', 'tmp/phase-push240', 'tmp/phase-tmpimage191', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-health176', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 23(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 8(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 8 "
          "ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
