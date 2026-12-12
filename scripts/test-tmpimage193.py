#!/usr/bin/env python3
"""TMPIMAGE193 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE193-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage193")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 7', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7671026', 'NONZERO_TOTAL_BYTES_DU 1366818050', 'ALL_PHASE_DU_TOTAL 1367140881', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7671026-7634313=36713', '1366818050-1366781337=36713', '1367140881-1367104168=36713', '30-29=1', '7-7=0', '23-22=1', '7634313+36713=7671026', '-19173+55886=36713', '55886-19173=36713', '40288+2597+13001=55886', '3096+2169+13908=19173', '40288+2597+11997+1668659+117808+5816676+13001=7671026', '40288+2597+430722241+929689528+117808+6232587+13001=1366818050', '1366818050+322831=1367140881', '7670980608-7678676992=-7696384', '7670980608-7659601920=11378688', '7670980608-7688757248=-17776640', '7670980608-7702106112=-31125504', '7670980608-7712190464=-41209856', '7670980608-7719309312=-48328704', '7670980608-7721402368=-50421760', '7670980608-7729848320=-58867712', '7670980608-7729963008=-58982400', '7670980608-7738093568=-67112960', '7670980608-7739711488=-68730880', '7670980608-7757783040=-86802432', '7670980608-7763193856=-92213248', '7670980608', '7678676992', '7659601920', '7688757248', '7702106112', '7712190464', '7719309312', '7721402368', '7729848320', '7729963008', '7738093568', '7739711488', '7757783040', '7763193856', 'DF_FREE_LIVE 7670980608', '929689528', '430722241', '6232587', '117808', '322831', '3096', '2169', '13908', '40288', '2597', '13001', '19173', '55886', '36713', '-7696384', '53971', '30462', '20388', '24125', '14610', '4493', '12.998', '12.376', '12.252', '10.141', '2026-12-12T08:05:20+02:00', '2026-12-11T08:05:20+02:00', '2026-12-12T08:02:17+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '12.354', '13.858', '12.358', '12.405', '13.909', '12.409', '12.441', '13.945', '12.445', '12.464', '13.969', '12.468', '12.499', '14.003', '12.502', '12.540', '14.044', '12.544', '12.565', '14.069', '12.569', '12.606', '14.110', '12.610', '12.631', '14.135', '12.635', '12.668', '14.172', '12.672', '12.696', '14.200', '12.700', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS186-AUDIT.md', 'TMPIMAGE192-AUDIT.md', 'tmp/phase-status149', 'tmp/phase-release161', 'tmp/phase-hangsynth137', 'tmp/phase-health180', 'tmp/phase-assets186', 'tmp/phase-stocksess33', 'tmp/phase-push241', 'tmp/phase-tmpimage193', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-push242', 'tmp/phase-assets185', 'tmp/phase-status148', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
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
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 7 "
          "ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
