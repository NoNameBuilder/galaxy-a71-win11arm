#!/usr/bin/env python3
"""TMPIMAGE219 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE219-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage219")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 24', 'NONZERO_TOTAL_BYTES_DEPTH2 7619896', 'NONZERO_TOTAL_BYTES_DU 1366766920', 'ALL_PHASE_DU_TOTAL 1367089751', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7619896-7668347=-48451', '1366766920-1366815371=-48451', '1367089751-1367138202=-48451', '30-31=-1', '6-7=-1', '24-24=0', '7668347-16138-32259-4810+2868+1888=7619896', '-16138-32259-4810=-53207', '2868+1888=4756', '4756-53207=-48451', '11997+1668659+117808+2868+1888+5816676=7619896', '430722241+929689528+117808+2868+1888+6232587=1366766920', '1366766920+322831=1367089751', '7516893184-7522009088=-5115904', '7516893184', '7522009088', 'DF_FREE_LIVE 7516893184', '929689528', '430722241', '6232587', '117808', '322831', '2868', '1888', '16138', '32259', '4810', '-48451', '-5115904', '44903', '30057', '3438', '14097', '21188', '13.812', '13.189', '13.065', '10.954', '2026-12-12T08:54:08+02:00', '2026-12-11T08:54:08+02:00', '2026-12-12T08:52:50+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '11.541', '13.046', '11.545', '11.563', '13.067', '11.567', '11.607', '13.112', '11.611', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS210-AUDIT.md', 'TMPIMAGE218-AUDIT.md', 'tmp/phase-status168', 'tmp/phase-release186', 'tmp/phase-hangsynth153', 'tmp/phase-shafix86', 'tmp/phase-assets210', 'tmp/phase-stocksess38', 'tmp/phase-push261', 'tmp/phase-tmpimage219', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-assets209', 'tmp/phase-hangsynth152', 'tmp/phase-health201', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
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
