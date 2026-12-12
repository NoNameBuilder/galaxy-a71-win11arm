#!/usr/bin/env python3
"""TMPIMAGE224 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE224-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage224")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 28', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 22', 'NONZERO_TOTAL_BYTES_DEPTH2 7657084', 'NONZERO_TOTAL_BYTES_DU 1366804108', 'ALL_PHASE_DU_TOTAL 1367126939', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7657084-7657988=-904', '1366804108-1366805012=-904', '1367126939-1367127843=-904', '28-31=-3', '6-6=0', '22-25=-3', '35799+6145=41944', '37252+5596=42848', '41944-42848=-904', '7657988-37252-5596+35799+6145=7657084', '11997+1668659+117808+5816676+35799+6145=7657084', '430722241+929689528+117808+6232587+35799+6145=1366804108', '1366804108+322831=1367126939', '7490752512-7488983040=1769472', '7490752512', '7488983040', 'DF_FREE_LIVE 7490752512', 'DF_FREE_END 7490752512', '929689528', '430722241', '6232587', '117808', '322831', '35799', '6145', '41944', '42848', '-904', '1769472', '30142', '3962', '10772', '4155', '21219', '13.972', '13.350', '13.226', '11.115', '2026-12-12T09:03:45+02:00', '2026-12-11T09:03:45+02:00', '2026-12-12T09:01:50+02:00', '2026-12-12T09:03:46+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '11.381', '12.885', '11.385', '11.413', '12.917', '11.417', '11.445', '12.949', '11.448', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS214-AUDIT.md', 'TMPIMAGE223-AUDIT.md', 'tmp/phase-status172', 'tmp/phase-release191', 'tmp/phase-hangsynth155', 'tmp/phase-shafix87', 'tmp/phase-assets214', 'tmp/phase-stockready41', 'tmp/phase-push264', 'tmp/phase-tmpimage224', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-health205', 'tmp/phase-phoneready38', 'tmp/phase-release190', 'tmp/phase-status171', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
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
        # ponytail: census.py lives in SCRATCH; do not rmdir non-empty here, cleanup lane removes it. Seed dir removal attempted only if empty.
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
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
