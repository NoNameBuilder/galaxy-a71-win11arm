#!/usr/bin/env python3
"""TMPIMAGE312 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE312-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage312")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 28', 'NONZERO_PHASE_DIRS_LIVE 5', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7620887', 'NONZERO_TOTAL_BYTES_DU 1366767911', 'ALL_PHASE_DU_TOTAL 1367090742', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '7620887-7673178=-52291', '1366767911-1366820202=-52291', '1367090742-1367143033=-52291', '28-29=-1', '5-6=-1', '23-23=0', '2841+55197=58038', '5747-58038=-52291', '7673178+5747-58038=7620887', '11997+1668659+117808+5816676+5747=7620887', '430722241+929689528+117808+6232587+5747=1366767911', '1366767911+322831=1367090742', '23+5=28', '117808+5747=123555', '7620887-7497332=123555', '1366767911-1366644356=123555', '1366644356+123555=1366767911', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '6437011456-6471856128=-34844672', '6437072896-6437011456=61440', '6437072896-6471856128=-34783232', '6437072896-6471520256=-34447360', '6.925-6.849=0.076', '8.430-8.353=0.077', '6.929-6.853=0.076', '5747-0=5747', '2841-0=2841', '55197-0=55197', '6437011456', '6471856128', '6437072896', '6471520256', '-34844672', '61440', '-34783232', 'DF_FREE_LIVE 6437011456', 'DF_FREE_END 6437072896', '929689528', '430722241', '6232587', '117808', '322831', '5747', '55197', '2841', '58038', '123555', '-52291', '2024-02-29T09:57:41+02:00', '6.849', '8.353', '6.853', '6.925', '8.430', '6.929', '7.007', '8.512', '7.011', '2026-12-12T13:35:40+02:00', '2026-12-11T13:35:40+02:00', '2026-12-12T13:31:05+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS295-AUDIT.md', 'TMPIMAGE311-AUDIT.md', 'tmp/phase-status220', 'tmp/phase-release274', 'tmp/phase-hangsynth208', 'tmp/phase-shafix107', 'tmp/phase-assets295', 'tmp/phase-stocksess58', 'tmp/phase-push320', 'tmp/phase-tmpimage312', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', '18.504', '17.881', '17.758', '15.647', '62537', '31032', '4445', '28505', '15696', '4569', 'ASSETS295']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 23,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 5,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 28,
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
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
