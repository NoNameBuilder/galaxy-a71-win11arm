#!/usr/bin/env python3
"""TMPIMAGE201 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE201-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage201")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 24', 'NONZERO_TOTAL_BYTES_DEPTH2 7619398', 'NONZERO_TOTAL_BYTES_DU 1366766422', 'ALL_PHASE_DU_TOTAL 1367089253', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7619398-7618380=1018', '1366766422-1366765404=1018', '1367089253-1367088235=1018', '30-31=-1', '6-5=1', '24-26=-2', '7618380+1018=7619398', '3094+1164=4258', '4258-3240=1018', '11997+1668659+117808+5816676+3094+1164=7619398', '430722241+929689528+117808+6232587+3094+1164=1366766422', '1366766422+322831=1367089253', '7625621504-7628812288=-3190784', '7625621504-7632617472=-6995968', '7625621504-7644282880=-18661376', '7625621504-7643394048=-17772544', '7625621504-7655653376=-30031872', '7625621504-7659597824=-33976320', '7625621504-7668420608=-42799104', '7625621504-7670980608=-45359104', '7625621504-7678676992=-53055488', '7625621504-7659601920=-33980416', '7625621504-7688757248=-63135744', '7625621504-7702106112=-76484608', '7625621504-7712190464=-86568960', '7625621504-7719309312=-93687808', '7625621504-7721402368=-95780864', '7625621504-7729848320=-104226816', '7625621504-7729963008=-104341504', '7625621504-7738093568=-112472064', '7625621504-7739711488=-114089984', '7625621504-7757783040=-132161536', '7625621504-7763193856=-137572352', '7625621504', '7628812288', '7632617472', '7644282880', '7643394048', '7655653376', '7659597824', '7668420608', '7670980608', '7678676992', '7659601920', '7688757248', '7702106112', '7712190464', '7719309312', '7721402368', '7729848320', '7729963008', '7738093568', '7739711488', '7757783040', '7763193856', 'DF_FREE_LIVE 7625621504', '929689528', '430722241', '6232587', '117808', '322831', '3094', '1164', '4258', '3240', '1018', '-3190784', '53863', '10640', '13.243', '12.621', '12.497', '10.386', '2026-12-12T08:20:01+02:00', '2026-12-11T08:20:01+02:00', '2026-12-12T08:18:19+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '12.110', '13.614', '12.114', '12.138', '13.642', '12.142', '12.159', '13.663', '12.163', '12.183', '13.688', '12.187', '12.212', '13.716', '12.216', '12.245', '13.749', '12.249', '12.282', '13.786', '12.286', '12.323', '13.827', '12.327', '12.354', '13.858', '12.358', '12.405', '13.909', '12.409', '12.441', '13.945', '12.445', '12.464', '13.969', '12.468', '12.499', '14.003', '12.502', '12.540', '14.044', '12.544', '12.565', '14.069', '12.569', '12.606', '14.110', '12.610', '12.631', '14.135', '12.635', '12.668', '14.172', '12.672', '12.696', '14.200', '12.700', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS194-AUDIT.md', 'TMPIMAGE200-AUDIT.md', 'tmp/phase-status155', 'tmp/phase-release171', 'tmp/phase-hangsynth142', 'tmp/phase-health188', 'tmp/phase-assets194', 'tmp/phase-phoneready34', 'tmp/phase-push248', 'tmp/phase-tmpimage201', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-push248', 'tmp/phase-health188', 'tmp/phase-release171', 'tmp/phase-assets193', 'tmp/phase-health187', 'tmp/phase-push247', 'tmp/phase-stockready37', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 24(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 "
          "ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
