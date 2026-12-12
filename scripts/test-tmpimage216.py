#!/usr/bin/env python3
"""TMPIMAGE216 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE216-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage216")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 31', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 25', 'NONZERO_TOTAL_BYTES_DEPTH2 7623357', 'NONZERO_TOTAL_BYTES_DU 1366770381', 'ALL_PHASE_DU_TOTAL 1367093212', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7623357-7675862=-52505', '1366770381-1366822886=-52505', '1367093212-1367145717=-52505', '31-30=1', '6-6=0', '25-24=1', '7675862-54962-5760+6301+1916=7623357', '-54962-5760+6301+1916=-52505', '6301+1916=8217', '54962+5760=60722', '11997+1668659+6301+117808+5816676+1916=7623357', '430722241+929689528+6301+117808+6232587+1916=1366770381', '1366770381+322831=1367093212', '7536984064-7537676288=-692224', '7536984064', '7537676288', 'DF_FREE_LIVE 7536984064', '929689528', '430722241', '6232587', '117808', '322831', '6301', '1916', '54962', '5760', '-52505', '-692224', '30738', '22613', '30336', '12411', '20660', '13.722', '13.100', '12.976', '10.865', '2026-12-12T08:48:45+02:00', '2026-12-11T08:48:45+02:00', '2026-12-12T08:46:57+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '11.631', '13.135', '11.635', '11.661', '13.165', '11.665', '11.698', '13.202', '11.702', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS207-AUDIT.md', 'TMPIMAGE215-AUDIT.md', 'tmp/phase-status166', 'tmp/phase-release183', 'tmp/phase-hangsynth151', 'tmp/phase-health199', 'tmp/phase-assets207', 'tmp/phase-photorec35', 'tmp/phase-push259', 'tmp/phase-tmpimage216', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-hangsynth150', 'tmp/phase-status165', 'tmp/phase-push258', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 25(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 31(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
