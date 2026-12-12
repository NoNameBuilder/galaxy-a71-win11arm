#!/usr/bin/env python3
"""TMPIMAGE313 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE313-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage313")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 7', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7760768', 'NONZERO_TOTAL_BYTES_DU 1366907792', 'ALL_PHASE_DU_TOTAL 1367230623', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '7760768-7620887=139881', '1366907792-1366767911=139881', '1367230623-1367090742=139881', '30-28=2', '7-5=2', '23-23=0', '25256+120331+41=145628', '145628-5747=139881', '7620887+145628-5747=7760768', '11997+1668659+117808+5816676+25256+120331+41=7760768', '430722241+929689528+117808+6232587+25256+120331+41=1366907792', '1366907792+322831=1367230623', '23+7=30', '117808+25256+120331+41=263436', '7760768-7497332=263436', '1366907792-1366644356=263436', '1366644356+263436=1366907792', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '6414970880-6437011456=-22040576', '6414991360-6414970880=20480', '6414991360-6437011456=-22020096', '6414991360-6437072896=-22081536', '6.849-6.798=0.051', '8.353-8.302=0.051', '6.853-6.802=0.051', '25256-0=25256', '120331-0=120331', '41-0=41', '5747-0=5747', '6414970880', '6437011456', '6414991360', '6437072896', '-22040576', '20480', '-22020096', '-22081536', 'DF_FREE_LIVE 6414970880', 'DF_FREE_END 6414991360', '929689528', '430722241', '6232587', '117808', '322831', '25256', '120331', '5747', '145628', '139881', '263436', '2024-02-29T09:57:41+02:00', '6.798', '8.302', '6.802', '6.849', '8.353', '6.853', '6.925', '8.430', '6.929', '2026-12-12T13:38:44+02:00', '2026-12-11T13:38:44+02:00', '2026-12-12T13:35:40+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS296-AUDIT.md', 'TMPIMAGE312-AUDIT.md', 'tmp/phase-status221', 'tmp/phase-release275', 'tmp/phase-hangsynth209', 'tmp/phase-health283', 'tmp/phase-assets296', 'tmp/phase-pitgate54', 'tmp/phase-push321', 'tmp/phase-tmpimage313', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', '18.555', '17.933', '17.809', '15.698', '30724', '28935', '10025', '41', 'ASSETS296']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 23,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 7,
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
        # ponytail: census.py remains in scratch during seed runs; only remove dir if empty (cleanup step handles full removal)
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
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
