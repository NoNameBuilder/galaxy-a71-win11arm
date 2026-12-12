#!/usr/bin/env python3
"""TMPIMAGE203 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE203-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage203")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 28', 'NONZERO_PHASE_DIRS_LIVE 4', 'ZERO_PHASE_DIRS_LIVE 24', 'NONZERO_TOTAL_BYTES_DEPTH2 7615140', 'NONZERO_TOTAL_BYTES_DU 1366762164', 'ALL_PHASE_DU_TOTAL 1367084995', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7615140-7674899=-59759', '1366762164-1366821923=-59759', '1367084995-1367144754=-59759', '28-30=-2', '4-7=-3', '24-23=1', '7674899-59759=7615140', '3371+49647+6741=59759', '11997+1668659+117808+5816676=7615140', '430722241+929689528+117808+6232587=1366762164', '1366762164+322831=1367084995', '7609696256-7616290816=-6594560', '7609696256-7625621504=-15925248', '7609696256-7628812288=-19116032', '7609696256-7632617472=-22921216', '7609696256-7644282880=-34586624', '7609696256-7643394048=-33697792', '7609696256-7655653376=-45957120', '7609696256-7659597824=-49901568', '7609696256-7668420608=-58724352', '7609696256-7670980608=-61284352', '7609696256-7678676992=-68980736', '7609696256-7659601920=-49905664', '7609696256-7688757248=-79060992', '7609696256-7702106112=-92409856', '7609696256-7712190464=-102494208', '7609696256-7719309312=-109613056', '7609696256-7721402368=-111706112', '7609696256-7729848320=-120152064', '7609696256-7729963008=-120266752', '7609696256-7738093568=-128397312', '7609696256-7739711488=-130015232', '7609696256-7757783040=-148086784', '7609696256-7763193856=-153497600', '7609696256', '7616290816', '7625621504', '7628812288', '7632617472', '7644282880', '7643394048', '7655653376', '7659597824', '7668420608', '7670980608', '7678676992', '7659601920', '7688757248', '7702106112', '7712190464', '7719309312', '7721402368', '7729848320', '7729963008', '7738093568', '7739711488', '7757783040', '7763193856', 'DF_FREE_LIVE 7609696256', '929689528', '430722241', '6232587', '117808', '322831', '3371', '49647', '6741', '59759', '-6594560', '-59759', '21916', '30876', '8760', '13.294', '12.671', '12.547', '10.436', '2026-12-12T08:23:03+02:00', '2026-12-11T08:23:03+02:00', '2026-12-12T08:21:37+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '12.059', '13.564', '12.063', '12.083', '13.588', '12.087', '12.110', '13.614', '12.114', '12.138', '13.642', '12.142', '12.159', '13.663', '12.163', '12.183', '13.688', '12.187', '12.212', '13.716', '12.216', '12.245', '13.749', '12.249', '12.282', '13.786', '12.286', '12.323', '13.827', '12.327', '12.354', '13.858', '12.358', '12.405', '13.909', '12.409', '12.441', '13.945', '12.445', '12.464', '13.969', '12.468', '12.499', '14.003', '12.502', '12.540', '14.044', '12.544', '12.565', '14.069', '12.569', '12.606', '14.110', '12.610', '12.631', '14.135', '12.635', '12.668', '14.172', '12.672', '12.696', '14.200', '12.700', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS196-AUDIT.md', 'TMPIMAGE202-AUDIT.md', 'tmp/phase-status157', 'tmp/phase-release172', 'tmp/phase-hangsynth143', 'tmp/phase-health190', 'tmp/phase-assets196', 'tmp/phase-pitgate32', 'tmp/phase-push249', 'tmp/phase-tmpimage203', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-assets195', 'tmp/phase-status156', 'tmp/phase-stocksess35', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 24(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 4(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 4 "
          "ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
