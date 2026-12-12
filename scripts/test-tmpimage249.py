#!/usr/bin/env python3
"""TMPIMAGE249 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE249-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage249")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 5', 'ZERO_PHASE_DIRS_LIVE 25', 'NONZERO_TOTAL_BYTES_DEPTH2 7618277', 'NONZERO_TOTAL_BYTES_DU 1366765301', 'ALL_PHASE_DU_TOTAL 1367088132', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7618277-7658283=-40006', '1366765301-1366805307=-40006', '1367088132-1367128138=-40006', '30-30=0', '5-7=-2', '25-23=2', '3137-43143=-40006', '28119+12701+2323=43143', '11997+1668659+3137+117808+5816676=7618277', '430722241+929689528+3137+117808+6232587=1366765301', '1366765301+322831=1367088132', '7301431296-7311863808=-10432512', '7301300224-7311769600=-10469376', '7301431296-7311769600=-10338304', '7301300224-7311863808=-10563584', '7301431296', '7311863808', '7301300224', '7311769600', 'DF_FREE_LIVE 7301431296', 'DF_FREE_END 7301300224', '929689528', '430722241', '6232587', '117808', '322831', '3137', '28119', '12701', '2323', '43143', '7658283', '1366805307', '1367128138', '-10432512', '-10469376', '-10338304', '-10563584', '-40006', '30549', '4562', '20596', '15.209', '14.586', '14.462', '12.351', '2026-12-12T10:17:57+02:00', '2026-12-11T10:17:57+02:00', '2026-12-12T10:16:21+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '10.144', '11.649', '10.148', '10.171', '11.675', '10.175', '10.208', '11.712', '10.212', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS239-AUDIT.md', 'TMPIMAGE248-AUDIT.md', 'tmp/phase-status186', 'tmp/phase-release211', 'tmp/phase-hangsynth171', 'tmp/phase-health229', 'tmp/phase-assets239', 'tmp/phase-stocksess45', 'tmp/phase-push283', 'tmp/phase-tmpimage249', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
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
