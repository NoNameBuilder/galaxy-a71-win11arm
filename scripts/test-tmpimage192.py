#!/usr/bin/env python3
"""TMPIMAGE192 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE192-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage192")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 29', 'NONZERO_PHASE_DIRS_LIVE 7', 'ZERO_PHASE_DIRS_LIVE 22', 'NONZERO_TOTAL_BYTES_DEPTH2 7634313', 'NONZERO_TOTAL_BYTES_DU 1366781337', 'ALL_PHASE_DU_TOTAL 1367104168', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7634313-7661558=-27245', '1366781337-1366808582=-27245', '1367104168-1367131413=-27245', '29-31=-2', '7-8=-1', '22-23=-1', '7661558-27245=7634313', '-46418+19173=-27245', '19173-46418=-27245', '3096+2169+13908=19173', '3196+34987+1323+6912=46418', '3096+11997+1668659+117808+5816676+2169+13908=7634313', '3096+430722241+929689528+117808+6232587+2169+13908=1366781337', '1366781337+322831=1367104168', '7678676992-7659601920=19075072', '7678676992-7688757248=-10080256', '7678676992-7702106112=-23429120', '7678676992-7712190464=-33513472', '7678676992-7719309312=-40632320', '7678676992-7721402368=-42725376', '7678676992-7729848320=-51171328', '7678676992-7729963008=-51286016', '7678676992-7738093568=-59416576', '7678676992-7739711488=-61034496', '7678676992-7757783040=-79106048', '7678676992-7763193856=-84516864', '7678676992', '7659601920', '7688757248', '7702106112', '7712190464', '7719309312', '7721402368', '7729848320', '7729963008', '7738093568', '7739711488', '7757783040', '7763193856', 'DF_FREE_LIVE 7678676992', '929689528', '430722241', '6232587', '117808', '322831', '3196', '34987', '1323', '6912', '3096', '2169', '13908', '46418', '19173', '-27245', '19075072', '23445', '23099', '9360', '12.947', '12.325', '12.201', '10.090', '2026-12-12T08:02:17+02:00', '2026-12-11T08:02:17+02:00', '2026-12-12T08:00:10+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '12.405', '13.909', '12.409', '12.441', '13.945', '12.445', '12.464', '13.969', '12.468', '12.499', '14.003', '12.502', '12.540', '14.044', '12.544', '12.565', '14.069', '12.569', '12.606', '14.110', '12.610', '12.631', '14.135', '12.635', '12.668', '14.172', '12.672', '12.696', '14.200', '12.700', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS185-AUDIT.md', 'TMPIMAGE191-AUDIT.md', 'tmp/phase-status148', 'tmp/phase-release161', 'tmp/phase-hangsynth136', 'tmp/phase-health178', 'tmp/phase-assets185', 'tmp/phase-stockready35', 'tmp/phase-push241', 'tmp/phase-tmpimage192', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-assets184', 'tmp/phase-health177', 'tmp/phase-release160', 'tmp/phase-push240', 'tmp/phase-status147', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
