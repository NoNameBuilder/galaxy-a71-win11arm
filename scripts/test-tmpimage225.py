#!/usr/bin/env python3
"""TMPIMAGE225 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE225-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage225")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 24', 'NONZERO_TOTAL_BYTES_DEPTH2 7679683', 'NONZERO_TOTAL_BYTES_DU 1366826707', 'ALL_PHASE_DU_TOTAL 1367149538', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7679683-7657084=22599', '1366826707-1366804108=22599', '1367149538-1367126939=22599', '30-28=2', '6-6=0', '24-22=2', '57862+6681=64543', '35799+6145=41944', '64543-41944=22599', '7657084-41944+57862+6681=7679683', '11997+1668659+117808+57862+5816676+6681=7679683', '430722241+929689528+117808+57862+6232587+6681=1366826707', '1366826707+322831=1367149538', '7474868224-7490752512=-15884288', '7474868224', '7490752512', 'DF_FREE_LIVE 7474868224', 'DF_FREE_END 7474864128', '929689528', '430722241', '6232587', '117808', '322831', '57862', '6681', '64543', '41944', '22599', '-15884288', '31244', '48164', '30079', '20285', '9156', '21027', '14.009', '13.387', '13.263', '11.152', '2026-12-12T09:05:59+02:00', '2026-12-11T09:05:59+02:00', '2026-12-12T09:03:45+02:00', '2026-12-12T09:06:00+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '11.344', '12.848', '11.348', '11.381', '12.885', '11.385', '11.413', '12.917', '11.417', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS215-AUDIT.md', 'TMPIMAGE224-AUDIT.md', 'tmp/phase-status172', 'tmp/phase-release191', 'tmp/phase-hangsynth156', 'tmp/phase-health206', 'tmp/phase-assets215', 'tmp/phase-pitgate36', 'tmp/phase-push265', 'tmp/phase-tmpimage225', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-assets214', 'tmp/phase-status173', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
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
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
