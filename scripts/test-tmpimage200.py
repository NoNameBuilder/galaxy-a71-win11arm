#!/usr/bin/env python3
"""TMPIMAGE200 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE200-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage200")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 31', 'NONZERO_PHASE_DIRS_LIVE 5', 'ZERO_PHASE_DIRS_LIVE 26', 'NONZERO_TOTAL_BYTES_DEPTH2 7618380', 'NONZERO_TOTAL_BYTES_DU 1366765404', 'ALL_PHASE_DU_TOTAL 1367088235', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7618380-7625515=-7135', '1366765404-1366772539=-7135', '1367088235-1367095370=-7135', '31-30=1', '5-6=-1', '26-24=2', '7625515-7135=7618380', '3687+6688=10375', '3240-10375=-7135', '11997+1668659+117808+5816676+3240=7618380', '430722241+929689528+117808+6232587+3240=1366765404', '1366765404+322831=1367088235', '7628812288-7632617472=-3805184', '7628812288-7644282880=-15470592', '7628812288-7643394048=-14581760', '7628812288-7655653376=-26841088', '7628812288-7659597824=-30785536', '7628812288-7668420608=-39608320', '7628812288-7670980608=-42168320', '7628812288-7678676992=-49864704', '7628812288-7659601920=-30789632', '7628812288-7688757248=-59944960', '7628812288-7702106112=-73293824', '7628812288-7712190464=-83378176', '7628812288-7719309312=-90497024', '7628812288-7721402368=-92590080', '7628812288-7729848320=-101036032', '7628812288-7729963008=-101150720', '7628812288-7738093568=-109281280', '7628812288-7739711488=-110899200', '7628812288-7757783040=-128970752', '7628812288-7763193856=-134381568', '7628812288', '7632617472', '7644282880', '7643394048', '7655653376', '7659597824', '7668420608', '7670980608', '7678676992', '7659601920', '7688757248', '7702106112', '7712190464', '7719309312', '7721402368', '7729848320', '7729963008', '7738093568', '7739711488', '7757783040', '7763193856', 'DF_FREE_LIVE 7628812288', '929689528', '430722241', '6232587', '117808', '322831', '3240', '10375', '-7135', '-3805184', '54695', '29989', '22346', '10543', '13.215', '12.592', '12.469', '10.358', '2026-12-12T08:18:19+02:00', '2026-12-11T08:18:19+02:00', '2026-12-12T08:17:04+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '12.138', '13.642', '12.142', '12.159', '13.663', '12.163', '12.183', '13.688', '12.187', '12.212', '13.716', '12.216', '12.245', '13.749', '12.249', '12.282', '13.786', '12.286', '12.323', '13.827', '12.327', '12.354', '13.858', '12.358', '12.405', '13.909', '12.409', '12.441', '13.945', '12.445', '12.464', '13.969', '12.468', '12.499', '14.003', '12.502', '12.540', '14.044', '12.544', '12.565', '14.069', '12.569', '12.606', '14.110', '12.610', '12.631', '14.135', '12.635', '12.668', '14.172', '12.672', '12.696', '14.200', '12.700', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS193-AUDIT.md', 'TMPIMAGE199-AUDIT.md', 'tmp/phase-status154', 'tmp/phase-release170', 'tmp/phase-hangsynth142', 'tmp/phase-health187', 'tmp/phase-assets193', 'tmp/phase-phoneready34', 'tmp/phase-push247', 'tmp/phase-tmpimage200', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-status155', 'tmp/phase-assets192', 'tmp/phase-photorec32', 'tmp/phase-release169', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 26(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 5(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 5 "
          "ZERO_PHASE_DIRS_LIVE 26 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
