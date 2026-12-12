#!/usr/bin/env python3
"""TMPIMAGE285 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE285-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage285")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 24', 'NONZERO_TOTAL_BYTES_DEPTH2 7619498', 'NONZERO_TOTAL_BYTES_DU 1366766522', 'ALL_PHASE_DU_TOTAL 1367089353', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7619498-7618896=602', '1366766522-1366765920=602', '1367089353-1367088751=602', '30-30=0', '6-5=1', '24-25=-1', '2993+1365-3756=602', '1668659+11997+5816676+117808+2993+1365=7619498', '929689528+430722241+6232587+117808+2993+1365=1366766522', '1366644356+117808=1366762164', '1366762164+2993=1366765157', '1366765157+1365=1366766522', '1366766522+322831=1367089353', '6519803904-6545985536=-26181632', '6519803904-6519803904=0', '7.964-7.932=0.032', '9.469-9.436=0.033', '7.968-7.936=0.032', '6519803904', '6545985536', 'DF_FREE_LIVE 6519803904', 'DF_FREE_END 6519803904', '929689528', '430722241', '6232587', '117808', '322831', '2993', '1365', '3756', '56705', '18232', '22970', '4335', '-26181632', '602', '7619498', '1366766522', '1367089353', '7618896', '17.421', '16.799', '16.675', '14.564', '2026-12-12T12:30:43+02:00', '2026-12-11T12:30:43+02:00', '2026-12-12T12:28:45+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '7.932', '9.436', '7.936', '7.964', '9.469', '7.968', '8.016', '9.520', '8.020', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS272-AUDIT.md', 'TMPIMAGE284-AUDIT.md', 'tmp/phase-status207', 'tmp/phase-release248', 'tmp/phase-hangsynth194', 'tmp/phase-health263', 'tmp/phase-assets272', 'tmp/phase-stocksess53', 'tmp/phase-push305', 'tmp/phase-tmpimage285', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-health263', 'tmp/phase-status207', 'tmp/phase-stocksess53', 'tmp/phase-assets271', 'tmp/phase-release247', 'tmp/phase-stockready54', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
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
        try: os.remove(seed)
        except FileNotFoundError: pass
        if fails:
            print(f"SEED_EXPECTED_FAIL fails={fails}")
            return 1
        print("SEED_UNEXPECTED_PASS")
        return 0
    fails = check(AUDIT) + live_fails()
    if fails:
        print(f"FAIL fails={fails}")
        return 1
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
