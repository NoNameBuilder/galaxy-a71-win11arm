#!/usr/bin/env python3
"""TMPIMAGE206 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE206-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage206")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 29', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7630036', 'NONZERO_TOTAL_BYTES_DU 1366777060', 'ALL_PHASE_DU_TOTAL 1367099891', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7630036-7647313=-17277', '1366777060-1366794337=-17277', '1367099891-1367117168=-17277', '29-30=-1', '6-6=0', '23-24=-1', '7647313-32173+14896=7630036', '41+32132=32173', '8867+6029=14896', '11997+1668659+117808+5816676+8867+6029=7630036', '430722241+929689528+117808+6232587+8867+6029=1366777060', '1366777060+322831=1367099891', '7554146304-7591329792=-37183488', '7554146304-7601770496=-47624192', '7554146304-7609696256=-55549952', '7554146304-7616290816=-62144512', '7554146304-7625621504=-71475200', '7554146304-7628812288=-74665984', '7554146304-7632617472=-78471168', '7554146304-7644282880=-90136576', '7554146304-7643394048=-89247744', '7554146304-7655653376=-101507072', '7554146304-7659597824=-105451520', '7554146304-7668420608=-114274304', '7554146304-7670980608=-116834304', '7554146304-7678676992=-124530688', '7554146304-7659601920=-105455616', '7554146304-7688757248=-134610944', '7554146304-7702106112=-147959808', '7554146304-7712190464=-158044160', '7554146304-7719309312=-165163008', '7554146304-7721402368=-167256064', '7554146304-7729848320=-175702016', '7554146304-7729963008=-175816704', '7554146304-7738093568=-183947264', '7554146304-7739711488=-185565184', '7554146304-7757783040=-203636736', '7554146304-7763193856=-209047552', '7554146304', '7591329792', '7601770496', '7609696256', '7616290816', '7625621504', '7628812288', '7632617472', '7644282880', '7643394048', '7655653376', '7659597824', '7668420608', '7670980608', '7678676992', '7659601920', '7688757248', '7702106112', '7712190464', '7719309312', '7721402368', '7729848320', '7729963008', '7738093568', '7739711488', '7757783040', '7763193856', 'DF_FREE_LIVE 7554146304', '929689528', '430722241', '6232587', '117808', '322831', '41', '32132', '32173', '8867', '6029', '14896', '-37183488', '-17277', '23508', '51102', '30086', '11131', '13.389', '12.767', '12.643', '10.532', '2026-12-12T08:28:46+02:00', '2026-12-11T08:28:46+02:00', '2026-12-12T08:26:57+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '11.964', '13.468', '11.968', '11.994', '13.498', '11.998', '12.023', '13.527', '12.027', '12.059', '13.564', '12.063', '12.083', '13.588', '12.087', '12.110', '13.614', '12.114', '12.138', '13.642', '12.142', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS199-AUDIT.md', 'TMPIMAGE205-AUDIT.md', 'tmp/phase-status159', 'tmp/phase-release175', 'tmp/phase-hangsynth146', 'tmp/phase-shafix84', 'tmp/phase-assets199', 'tmp/phase-phoneready35', 'tmp/phase-push252', 'tmp/phase-tmpimage206', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-push251', 'tmp/phase-hangsynth145', 'tmp/phase-health192', 'tmp/phase-release174', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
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
