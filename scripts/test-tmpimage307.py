#!/usr/bin/env python3
"""TMPIMAGE307 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE307-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage307")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 27', 'NONZERO_PHASE_DIRS_LIVE 5', 'ZERO_PHASE_DIRS_LIVE 22', 'NONZERO_TOTAL_BYTES_DEPTH2 7617113', 'NONZERO_TOTAL_BYTES_DU 1366764137', 'ALL_PHASE_DU_TOTAL 1367086968', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '7617113-7623183=-6070', '1366764137-1366770207=-6070', '1367086968-1367093038=-6070', '27-31=-4', '5-6=-1', '22-25=-3', '3214+4829=8043', '1973-8043=-6070', '3214+4829+1973=10016', '11997+1668659+1973+117808+5816676=7617113', '430722241+929689528+1973+117808+6232587=1366764137', '1366764137+322831=1367086968', '7623183-6070=7617113', '1366770207-6070=1366764137', '1367093038-6070=1367086968', '22+5=27', '117808+1973=119781', '7617113-7497332=119781', '1366764137-1366644356=119781', '1366644356+119781=1366764137', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '6367358976-6390804480=-23445504', '6367010816-6367358976=-348160', '6367010816-6378074112=-11063296', '6367358976-6378074112=-10715136', '7.299-7.277=0.022', '8.803-8.781=0.022', '7.303-7.281=0.022', '6367358976', '6390804480', '6367010816', '6378074112', '-23445504', '-348160', '-11063296', '-10715136', 'DF_FREE_LIVE 6367358976', 'DF_FREE_END 6367010816', '929689528', '430722241', '6232587', '117808', '322831', '1973', '3214', '4829', '8043', '119781', '2024-02-29T09:57:41+02:00', '7.277', '8.781', '7.281', '7.299', '8.803', '7.303', '7.323', '8.827', '7.327', '2026-12-12T13:10:01+02:00', '2026-12-11T13:10:01+02:00', '2026-12-12T13:08:42+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS290-AUDIT.md', 'TMPIMAGE306-AUDIT.md', 'tmp/phase-status218', 'tmp/phase-release269', 'tmp/phase-hangsynth204', 'tmp/phase-shafix104', 'tmp/phase-assets290', 'tmp/phase-stocksess57', 'tmp/phase-push316', 'tmp/phase-tmpimage307', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-hangsynth205', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', '18.076', '17.454', '17.330', '15.219', '58340', '4741', '27257', '15415', '4577', 'ASSETS290']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 22,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 5,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 27,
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
    print("PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
