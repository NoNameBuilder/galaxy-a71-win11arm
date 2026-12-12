#!/usr/bin/env python3
"""TMPIMAGE305 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE305-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage305")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 29', 'NONZERO_PHASE_DIRS_LIVE 7', 'ZERO_PHASE_DIRS_LIVE 22', 'NONZERO_TOTAL_BYTES_DEPTH2 7621691', 'NONZERO_TOTAL_BYTES_DU 1366768715', 'ALL_PHASE_DU_TOTAL 1367091546', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '7621691-7640483=-18792', '1366768715-1366787507=-18792', '1367091546-1367110338=-18792', '29-30=-1', '7-5=2', '22-25=-3', '2914+3301+336=6551', '6551-25343=-18792', '2914+11997+1668659+117808+5816676+3301+336=7621691', '2914+430722241+929689528+117808+6232587+3301+336=1366768715', '1366768715+322831=1367091546', '7640483-18792=7621691', '1366787507-18792=1366768715', '1367110338-18792=1367091546', '7621691+18792=7640483', '22+7=29', '6551+117808=124359', '7621691-7497332=124359', '1366768715-1366644356=124359', '1366644356+117808=1366762164', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '6415126528-6341652480=73474048', '6414774272-6415126528=-352256', '6414774272-6366597120=48177152', '6415126528-6366597120=48529408', '6415126528-6404911104=10215424', '7.347-7.323=0.024', '8.851-8.827=0.024', '7.351-7.327=0.024', '6415126528', '6341652480', '6414774272', '6366597120', '6404911104', '73474048', '-352256', '48177152', '48529408', '10215424', 'DF_FREE_LIVE 6415126528', 'DF_FREE_END 6414774272', '929689528', '430722241', '6232587', '117808', '322831', '2914', '3301', '336', '6551', '25343', '-18792', '2024-02-29T09:57:41+02:00', '7.323', '8.827', '7.327', '7.347', '8.851', '7.351', '7.381', '8.885', '7.385', '2026-12-12T13:07:15+02:00', '2026-12-11T13:07:15+02:00', '2026-12-12T13:05:48+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS289-AUDIT.md', 'TMPIMAGE304-AUDIT.md', 'tmp/phase-status217', 'tmp/phase-release266', 'tmp/phase-hangsynth204', 'tmp/phase-shafix103', 'tmp/phase-assets289', 'tmp/phase-phoneready55', 'tmp/phase-push316', 'tmp/phase-tmpimage305', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', '18.030', '17.408', '17.284', '15.173', '54947', '30519', '11188', 'ASSETS289']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 22,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 7,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 29,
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
