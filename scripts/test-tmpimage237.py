#!/usr/bin/env python3
"""TMPIMAGE237 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE237-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage237")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 31', 'NONZERO_PHASE_DIRS_LIVE 8', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7679578', 'NONZERO_TOTAL_BYTES_DU 1366826602', 'ALL_PHASE_DU_TOTAL 1367149433', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7679578-7623641=55937', '1366826602-1366770665=55937', '1367149433-1367093496=55937', '31-31=0', '8-5=3', '23-26=-3', '2897+1849+716+58976-8501=55937', '58976-8501=50475', '50475+2897=53372', '53372+1849=55221', '55221+716=55937', '11997+1668659+2897+1849+716+58976+117808+5816676=7679578', '430722241+929689528+2897+1849+716+58976+117808+6232587=1366826602', '1366826602+322831=1367149433', '7384014848-7395586048=-11571200', '7384014848-7395405824=-11390976', '7384014848', '7395586048', '7395405824', 'DF_FREE_LIVE 7384014848', 'DF_FREE_END 7384014848', '929689528', '430722241', '6232587', '117808', '322831', '2897', '1849', '716', '58976', '8501', '55937', '-11571200', '-11390976', '21056', '32205', '52267', '29675', '19866', '13722', '4253', '14.761', '14.139', '14.015', '11.904', '2026-12-12T09:51:06+02:00', '2026-12-11T09:51:06+02:00', '2026-12-12T09:49:27+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '10.592', '12.096', '10.596', '10.619', '12.123', '10.623', '10.649', '12.153', '10.653', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS224-AUDIT.md', 'TMPIMAGE236-AUDIT.md', 'tmp/phase-status179', 'tmp/phase-release200', 'tmp/phase-hangsynth162', 'tmp/phase-health215', 'tmp/phase-assets224', 'tmp/phase-photorec39', 'tmp/phase-push274', 'tmp/phase-tmpimage237', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-assets225', 'tmp/phase-health216', 'tmp/phase-push275', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 23(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 8(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 8 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
