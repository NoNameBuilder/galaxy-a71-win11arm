#!/usr/bin/env python3
"""TMPIMAGE255 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE255-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage255")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 31', 'NONZERO_PHASE_DIRS_LIVE 8', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7709868', 'NONZERO_TOTAL_BYTES_DU 1366856892', 'ALL_PHASE_DU_TOTAL 1367179723', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7709868-7622103=87765', '1366856892-1366769127=87765', '1367179723-1367091958=87765', '31-30=1', '8-6=2', '23-24=-1', '59561+30747+667+3753-3501-3462=87765', '11997+1668659+59561+30747+117808+5816676+667+3753=7709868', '430722241+929689528+59561+30747+117808+6232587+667+3753=1366856892', '1366856892+322831=1367179723', '7265751040-7267647488=-1896448', '7265091584-7267565568=-2473984', '7265751040-7267565568=-1814528', '7265091584-7267647488=-2555904', '7265751040-7265091584=659456', '7265751040', '7267647488', '7265091584', '7267565568', 'DF_FREE_LIVE 7265751040', 'DF_FREE_END 7265091584', '929689528', '430722241', '6232587', '117808', '322831', '59561', '30747', '667', '3753', '3501', '3462', '7622103', '1366769127', '1367091958', '87765', '-1896448', '-2473984', '-1814528', '-2555904', '659456', '53534', '38974', '9177', '15.412', '14.790', '14.666', '12.555', '2026-12-12T10:30:09+02:00', '2026-12-11T10:30:09+02:00', '2026-12-12T10:28:23+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '9.941', '11.445', '9.945', '9.971', '11.475', '9.974', '10.016', '11.520', '10.020', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS243-AUDIT.md', 'TMPIMAGE254-AUDIT.md', 'tmp/phase-status189', 'tmp/phase-release217', 'tmp/phase-hangsynth175', 'tmp/phase-health234', 'tmp/phase-assets243', 'tmp/phase-pitgate42', 'tmp/phase-push287', 'tmp/phase-tmpimage255', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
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
