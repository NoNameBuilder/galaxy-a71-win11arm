#!/usr/bin/env python3
"""TMPIMAGE310 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE310-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage310")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 5', 'ZERO_PHASE_DIRS_LIVE 25', 'NONZERO_TOTAL_BYTES_DEPTH2 7617705', 'NONZERO_TOTAL_BYTES_DU 1366764729', 'ALL_PHASE_DU_TOTAL 1367087560', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '7617705-7623478=-5773', '1366764729-1366770502=-5773', '1367087560-1367093333=-5773', '30-30=0', '5-6=-1', '25-24=1', '3064+5274=8338', '2565-3064-5274=-5773', '8338-2565=5773', '1668659+11997+5816676+117808+2565=7617705', '929689528+430722241+6232587+117808+2565=1366764729', '1366764729+322831=1367087560', '7623478-5773=7617705', '1366770502-5773=1366764729', '1367093333-5773=1367087560', '25+5=30', '117808+2565=120373', '7617705-7497332=120373', '1366764729-1366644356=120373', '1366644356+120373=1366764729', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '6485032960-6559227904=-74194944', '6484570112-6485032960=-462848', '6484570112-6545244160=-60674048', '6485032960-6545244160=-60211200', '7.081-7.007=0.074', '8.585-8.512=0.073', '7.084-7.011=0.073', '2565-0=2565', '6485032960', '6559227904', '6484570112', '6545244160', '-74194944', '-462848', '-60674048', '-60211200', 'DF_FREE_LIVE 6485032960', 'DF_FREE_END 6484570112', '929689528', '430722241', '6232587', '117808', '322831', '2565', '3064', '5274', '8338', '120373', '-5773', '5773', '2024-02-29T09:57:41+02:00', '7.007', '8.512', '7.011', '7.081', '8.585', '7.084', '7.230', '8.734', '7.234', '2026-12-12T13:26:10+02:00', '2026-12-11T13:26:10+02:00', '2026-12-12T13:21:47+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS294-AUDIT.md', 'TMPIMAGE309-AUDIT.md', 'tmp/phase-status219', 'tmp/phase-release272', 'tmp/phase-hangsynth206', 'tmp/phase-shafix106', 'tmp/phase-assets294', 'tmp/phase-phoneready56', 'tmp/phase-push319', 'tmp/phase-tmpimage310', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-hangsynth207', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', '18.346', '17.723', '17.599', '15.488', '58096', '30619', '4181', '10945', '4566', 'ASSETS294']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 25,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 5,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 30,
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
