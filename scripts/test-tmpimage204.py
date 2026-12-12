#!/usr/bin/env python3
"""TMPIMAGE204 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE204-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage204")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 32', 'NONZERO_PHASE_DIRS_LIVE 7', 'ZERO_PHASE_DIRS_LIVE 25', 'NONZERO_TOTAL_BYTES_DEPTH2 7674756', 'NONZERO_TOTAL_BYTES_DU 1366821780', 'ALL_PHASE_DU_TOTAL 1367144611', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7674756-7615140=59616', '1366821780-1366762164=59616', '1367144611-1367084995=59616', '32-28=4', '7-4=3', '25-24=1', '7615140+59616=7674756', '3385+50340+5891=59616', '3385+11997+1668659+50340+117808+5816676+5891=7674756', '1366821780+322831=1367144611', '7601770496-7609696256=-7925760', '7601770496-7616290816=-14520320', '7601770496-7625621504=-23851008', '7601770496-7628812288=-27041792', '7601770496-7632617472=-30846976', '7601770496-7644282880=-42512384', '7601770496-7643394048=-41623552', '7601770496-7655653376=-53882880', '7601770496-7659597824=-57827328', '7601770496-7668420608=-66650112', '7601770496-7670980608=-69210112', '7601770496-7678676992=-76906496', '7601770496-7659601920=-57831424', '7601770496-7688757248=-86986752', '7601770496-7702106112=-100335616', '7601770496-7712190464=-110419968', '7601770496-7719309312=-117538816', '7601770496-7721402368=-119631872', '7601770496-7729848320=-128077824', '7601770496-7729963008=-128192512', '7601770496-7738093568=-136323072', '7601770496-7739711488=-137940992', '7601770496-7757783040=-156012544', '7601770496-7763193856=-161423360', '7601770496', '7609696256', '7616290816', '7625621504', '7628812288', '7632617472', '7644282880', '7643394048', '7655653376', '7659597824', '7668420608', '7670980608', '7678676992', '7659601920', '7688757248', '7702106112', '7712190464', '7719309312', '7721402368', '7729848320', '7729963008', '7738093568', '7739711488', '7757783040', '7763193856', 'DF_FREE_LIVE 7601770496', '929689528', '430722241', '6232587', '117808', '322831', '3385', '50340', '5891', '59616', '-7925760', '23143', '30378', '19463', '13.330', '12.708', '12.584', '10.473', '2026-12-12T08:25:14+02:00', '2026-12-11T08:25:14+02:00', '2026-12-12T08:23:03+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '12.023', '13.527', '12.027', '12.059', '13.564', '12.063', '12.083', '13.588', '12.087', '12.110', '13.614', '12.114', '12.138', '13.642', '12.142', '12.159', '13.663', '12.163', '12.183', '13.688', '12.187', '12.212', '13.716', '12.216', '12.245', '13.749', '12.249', '12.282', '13.786', '12.286', '12.323', '13.827', '12.327', '12.354', '13.858', '12.358', '12.405', '13.909', '12.409', '12.441', '13.945', '12.445', '12.464', '13.969', '12.468', '12.499', '14.003', '12.502', '12.540', '14.044', '12.544', '12.565', '14.069', '12.569', '12.606', '14.110', '12.610', '12.631', '14.135', '12.635', '12.668', '14.172', '12.672', '12.696', '14.200', '12.700', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS197-AUDIT.md', 'TMPIMAGE203-AUDIT.md', 'tmp/phase-status158', 'tmp/phase-release173', 'tmp/phase-hangsynth144', 'tmp/phase-health191', 'tmp/phase-assets197', 'tmp/phase-devsess35', 'tmp/phase-push250', 'tmp/phase-tmpimage204', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-push249', 'tmp/phase-status157', 'tmp/phase-assets198', 'tmp/phase-release174', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 25(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 32(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 32 NONZERO_PHASE_DIRS_LIVE 7 "
          "ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
