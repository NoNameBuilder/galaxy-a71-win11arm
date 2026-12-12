#!/usr/bin/env python3
"""TMPIMAGE205 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE205-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage205")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 24', 'NONZERO_TOTAL_BYTES_DEPTH2 7647313', 'NONZERO_TOTAL_BYTES_DU 1366794337', 'ALL_PHASE_DU_TOTAL 1367117168', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7647313-7674756=-27443', '1366794337-1366821780=-27443', '1367117168-1367144611=-27443', '30-32=-2', '6-7=-1', '24-25=-1', '7674756-59616+41+32132=7647313', '3385+50340+5891=59616', '11997+1668659+41+117808+5816676+32132=7647313', '430722241+929689528+41+117808+6232587+32132=1366794337', '1366794337+322831=1367117168', '7591329792-7601770496=-10440704', '7591329792-7609696256=-18366464', '7591329792-7616290816=-24961024', '7591329792-7625621504=-34291712', '7591329792-7628812288=-37482496', '7591329792-7632617472=-41287680', '7591329792-7644282880=-52953088', '7591329792-7643394048=-52064256', '7591329792-7655653376=-64323584', '7591329792-7659597824=-68268032', '7591329792-7668420608=-77090816', '7591329792-7670980608=-79650816', '7591329792-7678676992=-87347200', '7591329792-7659601920=-68272128', '7591329792-7688757248=-97427456', '7591329792-7702106112=-110776320', '7591329792-7712190464=-120860672', '7591329792-7719309312=-127979520', '7591329792-7721402368=-130072576', '7591329792-7729848320=-138518528', '7591329792-7729963008=-138633216', '7591329792-7738093568=-146763776', '7591329792-7739711488=-148381696', '7591329792-7757783040=-166453248', '7591329792-7763193856=-171864064', '7591329792', '7601770496', '7609696256', '7616290816', '7625621504', '7628812288', '7632617472', '7644282880', '7643394048', '7655653376', '7659597824', '7668420608', '7670980608', '7678676992', '7659601920', '7688757248', '7702106112', '7712190464', '7719309312', '7721402368', '7729848320', '7729963008', '7738093568', '7739711488', '7757783040', '7763193856', 'DF_FREE_LIVE 7591329792', '929689528', '430722241', '6232587', '117808', '322831', '3385', '50340', '5891', '59616', '-10440704', '-27443', '24161', '48872', '32132', '12519', '13.359', '12.736', '12.612', '10.501', '2026-12-12T08:26:57+02:00', '2026-12-11T08:26:57+02:00', '2026-12-12T08:25:14+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '11.994', '13.498', '11.998', '12.023', '13.527', '12.027', '12.059', '13.564', '12.063', '12.083', '13.588', '12.087', '12.110', '13.614', '12.114', '12.138', '13.642', '12.142', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS198-AUDIT.md', 'TMPIMAGE204-AUDIT.md', 'tmp/phase-status158', 'tmp/phase-release174', 'tmp/phase-hangsynth145', 'tmp/phase-health192', 'tmp/phase-assets198', 'tmp/phase-photorec33', 'tmp/phase-push251', 'tmp/phase-tmpimage205', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-push250', 'tmp/phase-assets198', 'tmp/phase-hangsynth144', 'tmp/phase-health191', 'tmp/phase-hangsynth145', 'tmp/phase-health192', 'tmp/phase-push251', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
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
