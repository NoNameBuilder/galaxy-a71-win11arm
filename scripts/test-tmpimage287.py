#!/usr/bin/env python3
"""TMPIMAGE287 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE287-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage287")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 24', 'NONZERO_TOTAL_BYTES_DEPTH2 7619369', 'NONZERO_TOTAL_BYTES_DU 1366766393', 'ALL_PHASE_DU_TOTAL 1367089224', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7619369-7667692=-48323', '1366766393-1366814716=-48323', '1367089224-1367137547=-48323', '30-28=2', '6-5=1', '24-23=1', '3517+712-52552=-48323', '1668659+11997+5816676+117808+3517+712=7619369', '929689528+430722241+6232587+117808+3517+712=1366766393', '1366644356+117808=1366762164', '1366762164+3517=1366765681', '1366765681+712=1366766393', '1366766393+322831=1367089224', '6478135296-6501605376=-23470080', '6476963840-6478135296=-1171456', '6476963840-6501605376=-24641536', '7.900-7.876=0.024', '9.404-9.381=0.023', '7.904-7.880=0.024', '6478135296', '6501605376', '6476963840', 'DF_FREE_LIVE 6478135296', 'DF_FREE_END 6476963840', '929689528', '430722241', '6232587', '117808', '322831', '3517', '712', '52552', '30108', '19243', '24117', '-23470080', '-1171456', '-48323', '7619369', '1366766393', '1367089224', '7667692', '17.477', '16.854', '16.730', '14.619', '2026-12-12T12:34:02+02:00', '2026-12-11T12:34:02+02:00', '2026-12-12T12:32:35+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '7.876', '9.381', '7.880', '7.900', '9.404', '7.904', '7.932', '9.436', '7.936', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS273-AUDIT.md', 'TMPIMAGE286-AUDIT.md', 'tmp/phase-status208', 'tmp/phase-release249', 'tmp/phase-hangsynth195', 'tmp/phase-health264', 'tmp/phase-assets273', 'tmp/phase-devsess52', 'tmp/phase-push306', 'tmp/phase-tmpimage287', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-health265', 'tmp/phase-devsess52', 'tmp/phase-push306', 'tmp/phase-status208', 'tmp/phase-hangsynth194', 'tmp/phase-health264', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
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
