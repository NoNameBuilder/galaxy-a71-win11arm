#!/usr/bin/env python3
"""TMPIMAGE257 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE257-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage257")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 29', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7621840', 'NONZERO_TOTAL_BYTES_DU 1366768864', 'ALL_PHASE_DU_TOTAL 1367091695', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7621840-7617916=3924', '1366768864-1366764940=3924', '1367091695-1367087771=3924', '29-30=-1', '6-5=1', '23-25=-2', '2757+3943=6700', '6700-2776=3924', '2776-6700=-3924', '1668659+11997+5816676+117808+2757+3943=7621840', '430722241+929689528+6232587+117808+2757+3943=1366768864', '1366768864+322831=1367091695', '7256064000-7262777344=-6713344', '7256047616-7262367744=-6320128', '7256064000-7262367744=-6303744', '7256047616-7262777344=-6729728', '7256064000-7256047616=16384', '7256064000', '7262777344', '7256047616', '7262367744', 'DF_FREE_LIVE 7256064000', 'DF_FREE_END 7256047616', '929689528', '430722241', '6232587', '117808', '322831', '2757', '3943', '2776', '7617916', '1366764940', '1367087771', '6700', '3924', '-6713344', '-6320128', '-6303744', '-6729728', '16384', '29094', '14197', '15.487', '14.865', '14.741', '12.630', '2026-12-12T10:34:39+02:00', '2026-12-11T10:34:39+02:00', '2026-12-12T10:32:08+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '9.866', '11.370', '9.870', '9.908', '11.412', '9.912', '9.941', '11.445', '9.945', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS246-AUDIT.md', 'TMPIMAGE256-AUDIT.md', 'tmp/phase-status191', 'tmp/phase-release219', 'tmp/phase-hangsynth177', 'tmp/phase-health237', 'tmp/phase-assets246', 'tmp/phase-phoneready45', 'tmp/phase-push289', 'tmp/phase-tmpimage257', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 23(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 29(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
