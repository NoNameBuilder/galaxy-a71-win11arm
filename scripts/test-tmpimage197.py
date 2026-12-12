#!/usr/bin/env python3
"""TMPIMAGE197 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE197-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage197")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 29', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7632380', 'NONZERO_TOTAL_BYTES_DU 1366779404', 'ALL_PHASE_DU_TOTAL 1367102235', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7632380-7615140=17240', '1366779404-1366762164=17240', '1367102235-1367084995=17240', '29-29=0', '6-4=2', '23-25=-2', '7615140+17240=7632380', '2793+14447=17240', '11997+1668659+117808+5816676+2793+14447=7632380', '430722241+929689528+117808+6232587+2793+14447=1366779404', '1366779404+322831=1367102235', '7643394048-7655653376=-12259328', '7643394048-7659597824=-16203776', '7643394048-7668420608=-25026560', '7643394048-7670980608=-27586560', '7643394048-7678676992=-35282944', '7643394048-7659601920=-16207872', '7643394048-7688757248=-45363200', '7643394048-7702106112=-58712064', '7643394048-7712190464=-68796416', '7643394048-7719309312=-75915264', '7643394048-7721402368=-78008320', '7643394048-7729848320=-86454272', '7643394048-7729963008=-86568960', '7643394048-7738093568=-94699520', '7643394048-7739711488=-96317440', '7643394048-7757783040=-114388992', '7643394048-7763193856=-119799808', '7643394048', '7655653376', '7659597824', '7668420608', '7670980608', '7678676992', '7659601920', '7688757248', '7702106112', '7712190464', '7719309312', '7721402368', '7729848320', '7729963008', '7738093568', '7739711488', '7757783040', '7763193856', 'DF_FREE_LIVE 7643394048', '929689528', '430722241', '6232587', '117808', '322831', '2793', '14447', '17240', '-12259328', '55664', '30572', '14860', '13.141', '12.519', '12.395', '10.284', '2026-12-12T08:13:55+02:00', '2026-12-11T08:13:55+02:00', '2026-12-12T08:11:55+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '12.212', '13.716', '12.216', '12.245', '13.749', '12.249', '12.282', '13.786', '12.286', '12.323', '13.827', '12.327', '12.354', '13.858', '12.358', '12.405', '13.909', '12.409', '12.441', '13.945', '12.445', '12.464', '13.969', '12.468', '12.499', '14.003', '12.502', '12.540', '14.044', '12.544', '12.565', '14.069', '12.569', '12.606', '14.110', '12.610', '12.631', '14.135', '12.635', '12.668', '14.172', '12.672', '12.696', '14.200', '12.700', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS190-AUDIT.md', 'TMPIMAGE196-AUDIT.md', 'tmp/phase-status152', 'tmp/phase-release166', 'tmp/phase-hangsynth140', 'tmp/phase-health185', 'tmp/phase-assets190', 'tmp/phase-stocksess34', 'tmp/phase-push245', 'tmp/phase-tmpimage197', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-assets189', 'tmp/phase-health184', 'tmp/phase-push244', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 "
          "ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
