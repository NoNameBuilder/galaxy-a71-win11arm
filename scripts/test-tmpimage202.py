#!/usr/bin/env python3
"""TMPIMAGE202 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE202-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage202")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 7', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7674899', 'NONZERO_TOTAL_BYTES_DU 1366821923', 'ALL_PHASE_DU_TOTAL 1367144754', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7674899-7619398=55501', '1366821923-1366766422=55501', '1367144754-1367089253=55501', '30-30=0', '7-6=1', '23-24=-1', '7619398+55501=7674899', '3371+49647+6741=59759', '59759-4258=55501', '11997+1668659+117808+5816676+3371+49647+6741=7674899', '430722241+929689528+117808+6232587+3371+49647+6741=1366821923', '1366821923+322831=1367144754', '7616290816-7625621504=-9330688', '7616290816-7628812288=-12521472', '7616290816-7632617472=-16326656', '7616290816-7644282880=-27992064', '7616290816-7643394048=-27103232', '7616290816-7655653376=-39362560', '7616290816-7659597824=-43307008', '7616290816-7668420608=-52129792', '7616290816-7670980608=-54689792', '7616290816-7678676992=-62386176', '7616290816-7659601920=-43311104', '7616290816-7688757248=-72466432', '7616290816-7702106112=-85815296', '7616290816-7712190464=-95899648', '7616290816-7719309312=-103018496', '7616290816-7721402368=-105111552', '7616290816-7729848320=-113557504', '7616290816-7729963008=-113672192', '7616290816-7738093568=-121802752', '7616290816-7739711488=-123420672', '7616290816-7757783040=-141492224', '7616290816-7763193856=-146903040', '7616290816', '7625621504', '7628812288', '7632617472', '7644282880', '7643394048', '7655653376', '7659597824', '7668420608', '7670980608', '7678676992', '7659601920', '7688757248', '7702106112', '7712190464', '7719309312', '7721402368', '7729848320', '7729963008', '7738093568', '7739711488', '7757783040', '7763193856', 'DF_FREE_LIVE 7616290816', '929689528', '430722241', '6232587', '117808', '322831', '3371', '49647', '6741', '59759', '4258', '55501', '-9330688', '22370', '13435', '4507', '13.270', '12.647', '12.523', '10.412', '2026-12-12T08:21:37+02:00', '2026-12-11T08:21:37+02:00', '2026-12-12T08:20:01+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '12.083', '13.588', '12.087', '12.110', '13.614', '12.114', '12.138', '13.642', '12.142', '12.159', '13.663', '12.163', '12.183', '13.688', '12.187', '12.212', '13.716', '12.216', '12.245', '13.749', '12.249', '12.282', '13.786', '12.286', '12.323', '13.827', '12.327', '12.354', '13.858', '12.358', '12.405', '13.909', '12.409', '12.441', '13.945', '12.445', '12.464', '13.969', '12.468', '12.499', '14.003', '12.502', '12.540', '14.044', '12.544', '12.565', '14.069', '12.569', '12.606', '14.110', '12.610', '12.631', '14.135', '12.635', '12.668', '14.172', '12.672', '12.696', '14.200', '12.700', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS195-AUDIT.md', 'TMPIMAGE201-AUDIT.md', 'tmp/phase-status156', 'tmp/phase-release172', 'tmp/phase-hangsynth143', 'tmp/phase-health189', 'tmp/phase-assets195', 'tmp/phase-stocksess35', 'tmp/phase-push248', 'tmp/phase-tmpimage202', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-assets194', 'tmp/phase-health188', 'tmp/phase-release171', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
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
