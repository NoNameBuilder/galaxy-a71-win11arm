#!/usr/bin/env python3
"""TMPIMAGE254 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE254-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage254")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 24', 'NONZERO_TOTAL_BYTES_DEPTH2 7622103', 'NONZERO_TOTAL_BYTES_DU 1366769127', 'ALL_PHASE_DU_TOTAL 1367091958', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7622103-7618044=4059', '1366769127-1366765068=4059', '1367091958-1367087899=4059', '30-31=-1', '6-5=1', '24-26=-2', '3462+3501-2904=4059', '11997+1668659+3462+3501+117808+5816676=7622103', '430722241+929689528+3462+3501+117808+6232587=1366769127', '1366769127+322831=1367091958', '7267647488-7280447488=-12800000', '7267565568-7280439296=-12873728', '7267647488-7280439296=-12791808', '7267565568-7280447488=-12881920', '7267647488-7267565568=81920', '7267647488', '7280447488', '7267565568', '7280439296', 'DF_FREE_LIVE 7267647488', 'DF_FREE_END 7267565568', '929689528', '430722241', '6232587', '117808', '322831', '3462', '3501', '2904', '7618044', '1366765068', '1367087899', '4059', '-12800000', '-12873728', '-12791808', '-12881920', '81920', '30602', '15394', '15676', '5091', '15.382', '14.760', '14.636', '12.525', '2026-12-12T10:28:23+02:00', '2026-12-11T10:28:23+02:00', '2026-12-12T10:25:39+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '9.971', '11.475', '9.974', '10.016', '11.520', '10.020', '10.057', '11.562', '10.061', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS243-AUDIT.md', 'TMPIMAGE253-AUDIT.md', 'tmp/phase-status189', 'tmp/phase-release216', 'tmp/phase-hangsynth175', 'tmp/phase-health233', 'tmp/phase-assets243', 'tmp/phase-stocksess46', 'tmp/phase-push286', 'tmp/phase-tmpimage254', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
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
