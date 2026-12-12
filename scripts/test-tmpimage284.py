#!/usr/bin/env python3
"""TMPIMAGE284 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE284-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage284")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 5', 'ZERO_PHASE_DIRS_LIVE 25', 'NONZERO_TOTAL_BYTES_DEPTH2 7618896', 'NONZERO_TOTAL_BYTES_DU 1366765920', 'ALL_PHASE_DU_TOTAL 1367088751', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7618896-7734873=-115977', '1366765920-1366881897=-115977', '1367088751-1367204728=-115977', '30-32=-2', '5-8=-3', '25-24=1', '3756-3038-104472-4195-8028=-115977', '8028-6691=1337', '1668659+11997+5816676+117808+3756=7618896', '929689528+430722241+6232587+117808+3756=1366765920', '1366765920+322831=1367088751', '6545985536-6597664768=-51679232', '6545985536-6545985536=0', '6545985536-6597435392=-51449856', '8.016-7.964=0.052', '9.520-9.469=0.051', '8.020-7.968=0.052', '6545985536', '6597664768', '6597435392', 'DF_FREE_LIVE 6545985536', 'DF_FREE_END 6545985536', '929689528', '430722241', '6232587', '117808', '322831', '3756', '8028', '104472', '4195', '3038', '55204', '30010', '17163', '25230', '11301', '4626', '-51679232', '-51449856', '-115977', '7618896', '1366765920', '1367088751', '7734873', '17.388', '16.766', '16.642', '14.531', '2026-12-12T12:28:45+02:00', '2026-12-11T12:28:45+02:00', '2026-12-12T12:25:39+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '7.964', '9.469', '7.968', '8.016', '9.520', '8.020', '8.057', '9.561', '8.061', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS271-AUDIT.md', 'TMPIMAGE283-AUDIT.md', 'tmp/phase-status206', 'tmp/phase-release246', 'tmp/phase-hangsynth193', 'tmp/phase-health261', 'tmp/phase-assets271', 'tmp/phase-phoneready51', 'tmp/phase-push304', 'tmp/phase-tmpimage284', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-push305', 'tmp/phase-release247', 'tmp/phase-stockready54', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 25(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 5(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
