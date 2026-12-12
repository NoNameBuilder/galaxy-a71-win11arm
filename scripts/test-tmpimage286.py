#!/usr/bin/env python3
"""TMPIMAGE286 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE286-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage286")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 28', 'NONZERO_PHASE_DIRS_LIVE 5', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7667692', 'NONZERO_TOTAL_BYTES_DU 1366814716', 'ALL_PHASE_DU_TOTAL 1367137547', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7667692-7619498=48194', '1366814716-1366766522=48194', '1367137547-1367089353=48194', '28-30=-2', '5-6=-1', '23-24=-1', '52552-2993-1365=48194', '1668659+11997+5816676+117808+52552=7667692', '929689528+430722241+6232587+117808+52552=1366814716', '1366644356+117808=1366762164', '1366762164+52552=1366814716', '1366814716+322831=1367137547', '6501605376-6519803904=-18198528', '6501507072-6501605376=-98304', '6501507072-6519803904=-18296832', '7.932-7.900=0.032', '9.436-9.404=0.032', '7.936-7.904=0.032', '6501605376', '6519803904', '6501507072', 'DF_FREE_LIVE 6501605376', 'DF_FREE_END 6501507072', '929689528', '430722241', '6232587', '117808', '322831', '52552', '2993', '1365', '57594', '30271', '17516', '-18198528', '-98304', '48194', '7667692', '1366814716', '1367137547', '7619498', '17.453', '16.830', '16.706', '14.595', '2026-12-12T12:32:35+02:00', '2026-12-11T12:32:35+02:00', '2026-12-12T12:30:43+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '7.900', '9.404', '7.904', '7.932', '9.436', '7.936', '7.964', '9.469', '7.968', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS273-AUDIT.md', 'TMPIMAGE285-AUDIT.md', 'tmp/phase-status207', 'tmp/phase-release248', 'tmp/phase-hangsynth194', 'tmp/phase-health264', 'tmp/phase-assets273', 'tmp/phase-stocksess53', 'tmp/phase-push306', 'tmp/phase-tmpimage286', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-hangsynth194', 'tmp/phase-health264', 'tmp/phase-assets272', 'tmp/phase-health263', 'tmp/phase-status207', 'tmp/phase-stocksess53', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 23(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 5(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 28(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
