#!/usr/bin/env python3
"""TMPIMAGE299 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE299-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage299")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 5', 'ZERO_PHASE_DIRS_LIVE 25', 'NONZERO_TOTAL_BYTES_DEPTH2 7617649', 'NONZERO_TOTAL_BYTES_DU 1366764673', 'ALL_PHASE_DU_TOTAL 1367087504', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '7617649-7686399=-68750', '1366764673-1366833423=-68750', '1367087504-1367156254=-68750', '30-31=-1', '5-8=-3', '25-23=2', '11997+1668659+117808+5816676+2509=7617649', '430722241+929689528+117808+6232587+2509=1366764673', '1366764673+322831=1367087504', '1366644356+117808+2509=1366764673', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '6514761728-6522474496=-7712768', '6514745344-6514761728=-16384', '6514745344-6522474496=-7729152', '7.545-7.520=0.025', '9.049-9.024=0.025', '7.549-7.523=0.026', '2863+64079+1849=68791', '2509-2468=41', '7686399-68791+41=7617649', '1366833423-68791+41=1366764673', '1367156254-68791+41=1367087504', '6514761728', '6522474496', 'DF_FREE_LIVE 6514761728', 'DF_FREE_END 6514745344', '6514745344', '929689528', '430722241', '6232587', '117808', '322831', '2509', '2468', '68791', '41', '68750', '2024-02-29T09:57:41+02:00', '7.520', '9.024', '7.523', '7.545', '9.049', '7.549', '7.578', '9.083', '7.582', '2026-12-12T12:55:26+02:00', '2026-12-11T12:55:26+02:00', '2026-12-12T12:53:55+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS284-AUDIT.md', 'TMPIMAGE298-AUDIT.md', 'tmp/phase-status214', 'tmp/phase-release260', 'tmp/phase-hangsynth200', 'tmp/phase-health273', 'tmp/phase-assets284', 'tmp/phase-devsess54', 'tmp/phase-push312', 'tmp/phase-tmpimage299', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', '17.833', '17.211', '17.087', '14.976', '20288', 'ASSETS284', '2863', '64079', '1849']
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
