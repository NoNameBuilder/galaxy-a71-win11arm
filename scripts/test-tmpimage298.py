#!/usr/bin/env python3
"""TMPIMAGE298 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE298-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage298")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 31', 'NONZERO_PHASE_DIRS_LIVE 8', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7686399', 'NONZERO_TOTAL_BYTES_DU 1366833423', 'ALL_PHASE_DU_TOTAL 1367156254', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '7686399-7653580=32819', '1366833423-1366800604=32819', '1367156254-1367123435=32819', '31-31=0', '8-8=0', '23-23=0', '2863+11997+1668659+64079+1849+117808+5816676+2468=7686399', '2863+430722241+929689528+64079+1849+117808+6232587+2468=1366833423', '1366833423+322831=1367156254', '1366644356+2863+64079+1849+117808+2468=1366833423', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '6522474496-6560817152=-38342656', '6534705152-6522474496=12230656', '6534705152-6560817152=-26112000', '7.578-7.545=0.033', '9.083-9.049=0.034', '7.582-7.549=0.033', '2863+64079+1849=68791', '2778+26960+7671=37409', '68791-37409=31382', '2468-1031=1437', '31382+1437=32819', '7653580-37409+68791+1437=7686399', '1366800604-37409+68791+1437=1366833423', '1367123435-37409+68791+1437=1367156254', '6522474496', '6560817152', 'DF_FREE_LIVE 6522474496', 'DF_FREE_END 6534705152', '6534705152', '929689528', '430722241', '6232587', '117808', '322831', '2863', '64079', '1849', '2468', '68791', '37409', '1437', '32819', '2024-02-29T09:57:41+02:00', '7.545', '9.049', '7.549', '7.578', '9.083', '7.582', '7.609', '9.113', '7.613', '2026-12-12T12:53:55+02:00', '2026-12-11T12:53:55+02:00', '2026-12-12T12:51:54+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS282-AUDIT.md', 'TMPIMAGE297-AUDIT.md', 'tmp/phase-status213', 'tmp/phase-release259', 'tmp/phase-hangsynth200', 'tmp/phase-health272', 'tmp/phase-assets282', 'tmp/phase-devsess54', 'tmp/phase-push312', 'tmp/phase-tmpimage298', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-assets283', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', '17.808', '17.186', '17.062', '14.951', '58998', '29992', '29003']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 23,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 8,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 31,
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
    print("PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 8 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
