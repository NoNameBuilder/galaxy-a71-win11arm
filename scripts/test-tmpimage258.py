#!/usr/bin/env python3
"""TMPIMAGE258 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE258-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage258")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 31', 'NONZERO_PHASE_DIRS_LIVE 7', 'ZERO_PHASE_DIRS_LIVE 24', 'NONZERO_TOTAL_BYTES_DEPTH2 7633978', 'NONZERO_TOTAL_BYTES_DU 1366781002', 'ALL_PHASE_DU_TOTAL 1367103833', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7633978-7621840=12138', '1366781002-1366768864=12138', '1367103833-1367091695=12138', '31-29=2', '7-6=1', '24-23=1', '3119+1267+14452=18838', '18838-6700=12138', '2757+3943=6700', '1668659+11997+5816676+117808+3119+1267+14452=7633978', '430722241+929689528+6232587+117808+3119+1267+14452=1366781002', '1366781002+322831=1367103833', '7252668416-7256064000=-3395584', '7252668416-7256047616=-3379200', '7252668416', '7256064000', '7256047616', 'DF_FREE_LIVE 7252668416', 'DF_FREE_END 7252668416', '929689528', '430722241', '6232587', '117808', '322831', '3119', '1267', '14452', '2757', '3943', '7621840', '1366768864', '1367091695', '6700', '12138', '18838', '-3395584', '-3379200', '56268', '29348', '14688', '4213', '15.518', '14.896', '14.772', '12.661', '2026-12-12T10:36:32+02:00', '2026-12-11T10:36:32+02:00', '2026-12-12T10:34:39+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '9.835', '11.339', '9.839', '9.866', '11.370', '9.870', '9.908', '11.412', '9.912', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS247-AUDIT.md', 'TMPIMAGE257-AUDIT.md', 'tmp/phase-status191', 'tmp/phase-release220', 'tmp/phase-hangsynth178', 'tmp/phase-health238', 'tmp/phase-assets247', 'tmp/phase-stocksess47', 'tmp/phase-push289', 'tmp/phase-tmpimage258', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 24(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
