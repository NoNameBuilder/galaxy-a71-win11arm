#!/usr/bin/env python3
"""TMPIMAGE308 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE308-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage308")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 29', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7621455', 'NONZERO_TOTAL_BYTES_DU 1366768479', 'ALL_PHASE_DU_TOTAL 1367091310', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '7621455-7617113=4342', '1366768479-1366764137=4342', '1367091310-1367086968=4342', '29-27=2', '6-5=1', '23-22=1', '41+6274=6315', '6315-1973=4342', '11997+1668659+41+117808+5816676+6274=7621455', '430722241+929689528+41+117808+6232587+6274=1366768479', '1366768479+322831=1367091310', '7617113+4342=7621455', '1366764137+4342=1366768479', '1367086968+4342=1367091310', '23+6=29', '117808+41+6274=124123', '7621455-7497332=124123', '1366768479-1366644356=124123', '1366644356+124123=1366768479', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '6312239104-6367358976=-55119872', '6311362560-6312239104=-876544', '6311362560-6367010816=-55648256', '6312239104-6367010816=-54771712', '7.277-7.230=0.047', '8.781-8.734=0.047', '7.281-7.234=0.047', '6312239104', '6367358976', '6311362560', '6367010816', '-55119872', '-876544', '-55648256', '-54771712', 'DF_FREE_LIVE 6312239104', 'DF_FREE_END 6311362560', '929689528', '430722241', '6232587', '117808', '322831', '6274', '1973', '6315', '124123', '2024-02-29T09:57:41+02:00', '7.230', '8.734', '7.234', '7.277', '8.781', '7.281', '7.299', '8.803', '7.303', '2026-12-12T13:12:48+02:00', '2026-12-11T13:12:48+02:00', '2026-12-12T13:10:01+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS291-AUDIT.md', 'TMPIMAGE307-AUDIT.md', 'tmp/phase-status219', 'tmp/phase-release269', 'tmp/phase-hangsynth205', 'tmp/phase-health280', 'tmp/phase-assets291', 'tmp/phase-devsess56', 'tmp/phase-push317', 'tmp/phase-tmpimage308', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', '18.123', '17.500', '17.376', '15.266', '59861', '30070', '22346', '27730', 'ASSETS291']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 23,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 6,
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
