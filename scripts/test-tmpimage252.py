#!/usr/bin/env python3
"""TMPIMAGE252 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE252-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage252")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 5', 'ZERO_PHASE_DIRS_LIVE 25', 'NONZERO_TOTAL_BYTES_DEPTH2 7617969', 'NONZERO_TOTAL_BYTES_DU 1366764993', 'ALL_PHASE_DU_TOTAL 1367087824', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7617969-7651986=-34017', '1366764993-1366799010=-34017', '1367087824-1367121841=-34017', '30-31=-1', '5-6=-1', '25-25=0', '2829-31692-5154=-34017', '11997+1668659+2829+117808+5816676=7617969', '430722241+929689528+2829+117808+6232587=1366764993', '1366764993+322831=1367087824', '7294062592-7288918016=5144576', '7293861888-7288659968=5201920', '7294062592-7288659968=5402624', '7293861888-7288918016=4943872', '7294062592', '7288918016', '7293861888', '7288659968', 'DF_FREE_LIVE 7294062592', 'DF_FREE_END 7293861888', '929689528', '430722241', '6232587', '117808', '322831', '2829', '31692', '5154', '7651986', '1366799010', '1367121841', '-34017', '5144576', '6382', '20744', '29597', '5023', '20718', '16701', '9312', '53084', '29838', '14827', '36993', '20811', '15.296', '14.673', '14.549', '12.438', '2026-12-12T10:23:10+02:00', '2026-12-11T10:23:10+02:00', '2026-12-12T10:21:45+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '10.057', '11.562', '10.061', '10.081', '11.585', '10.085', '10.123', '11.627', '10.127', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS241-AUDIT.md', 'TMPIMAGE251-AUDIT.md', 'tmp/phase-status187', 'tmp/phase-release213', 'tmp/phase-hangsynth173', 'tmp/phase-shafix91', 'tmp/phase-assets241', 'tmp/phase-devsess44', 'tmp/phase-push285', 'tmp/phase-tmpimage252', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 25(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 5(?!\d)",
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
        try: os.remove(seed)
        except FileNotFoundError: pass
        try: os.rmdir(SCRATCH)
        except OSError: pass
        if fails:
            print(f"SEED_EXPECTED_FAIL fails={fails}")
            return 1
        print("SEED_UNEXPECTED_PASS")
        return 0
    fails = check(AUDIT) + live_fails()
    if fails:
        print(f"FAIL fails={fails}")
        return 1
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
