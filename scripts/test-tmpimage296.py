#!/usr/bin/env python3
"""TMPIMAGE296 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE296-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage296")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 32', 'NONZERO_PHASE_DIRS_LIVE 7', 'ZERO_PHASE_DIRS_LIVE 25', 'NONZERO_TOTAL_BYTES_DEPTH2 7621887', 'NONZERO_TOTAL_BYTES_DU 1366768911', 'ALL_PHASE_DU_TOTAL 1367091742', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '7621887-8101671=-479784', '1366768911-1367248695=-479784', '1367091742-1367571526=-479784', '32-29=3', '7-6=1', '25-23=2', '2930+11997+1668659+2037+117808+5816676+1780=7621887', '2930+430722241+929689528+2037+117808+6232587+1780=1366768911', '1366768911+322831=1367091742', '1366644356+2930+2037+117808+1780=1366768911', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '6587600896-6617104384=-29503488', '6587600896-6587600896=0', '7.636-7.609=0.027', '9.140-9.113=0.027', '7.640-7.613=0.027', '2930+2037+1780=6747', '2943+483588=486531', '6747-486531=-479784', '8101671-486531+6747=7621887', '1367248695-486531+6747=1366768911', '1367571526-486531+6747=1367091742', '6587600896', '6617104384', 'DF_FREE_LIVE 6587600896', 'DF_FREE_END 6587600896', '929689528', '430722241', '6232587', '117808', '322831', '2930', '2037', '1780', '6747', '486531', '2943', '483588', '2024-02-29T09:57:41+02:00', '7.609', '9.113', '7.613', '7.636', '9.140', '7.640', '7.662', '9.166', '7.665', '2026-12-12T12:50:04+02:00', '2026-12-11T12:50:04+02:00', '2026-12-12T12:48:27+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS281-AUDIT.md', 'TMPIMAGE295-AUDIT.md', 'tmp/phase-status212', 'tmp/phase-release257', 'tmp/phase-hangsynth199', 'tmp/phase-health271', 'tmp/phase-assets281', 'tmp/phase-stockready56', 'tmp/phase-push311', 'tmp/phase-tmpimage296', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', '17.744', '17.121', '16.998', '14.887', '57527', '29756', '8105']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 25,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 7,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 32,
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
    print("PASS PHASE_DIRS_EXCL_OWN 32 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
