#!/usr/bin/env python3
"""TMPIMAGE304 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE304-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage304")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 5', 'ZERO_PHASE_DIRS_LIVE 25', 'NONZERO_TOTAL_BYTES_DEPTH2 7640483', 'NONZERO_TOTAL_BYTES_DU 1366787507', 'ALL_PHASE_DU_TOTAL 1367110338', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '7640483-7681904=-41421', '1366787507-1366828928=-41421', '1367110338-1367151759=-41421', '30-30=0', '5-7=-2', '25-23=2', '25343-34140-5897-26727=-41421', '25343+11997+1668659+117808+5816676=7640483', '25343+430722241+929689528+117808+6232587=1366787507', '1366787507+322831=1367110338', '7681904-41421=7640483', '1366828928-41421=1366787507', '1367151759-41421=1367110338', '1366644356+117808=1366762164', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '34140+5897+26727=66764', '6341652480-6404911104=-63258624', '6366597120-6341652480=24944640', '6366597120-6404878336=-38281216', '6341652480-6404878336=-63225856', '7.381-7.347=0.034', '8.885-8.851=0.034', '7.385-7.351=0.034', '7640483+41421=7681904', '25+5=30', '6341652480', '6404911104', '6366597120', '6404878336', '-63258624', '24944640', 'DF_FREE_LIVE 6341652480', 'DF_FREE_END 6366597120', '929689528', '430722241', '6232587', '117808', '322831', '25343', '34140', '26727', '5897', '66764', '-41421', '2024-02-29T09:57:41+02:00', '7.347', '8.851', '7.351', '7.381', '8.885', '7.385', '7.415', '8.919', '7.419', '2026-12-12T13:05:48+02:00', '2026-12-11T13:05:48+02:00', '2026-12-12T13:03:45+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS288-AUDIT.md', 'TMPIMAGE303-AUDIT.md', 'tmp/phase-status217', 'tmp/phase-release265', 'tmp/phase-hangsynth203', 'tmp/phase-health276', 'tmp/phase-assets288', 'tmp/phase-photorec53', 'tmp/phase-push315', 'tmp/phase-tmpimage304', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-health277', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', '18.006', '17.384', '17.260', '15.149', '27274', '30556', '19190', '12095', 'ASSETS288']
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
