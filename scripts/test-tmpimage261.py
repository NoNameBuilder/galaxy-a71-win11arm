#!/usr/bin/env python3
"""TMPIMAGE261 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE261-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage261")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 28', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 22', 'NONZERO_TOTAL_BYTES_DEPTH2 7621579', 'NONZERO_TOTAL_BYTES_DU 1366768603', 'ALL_PHASE_DU_TOTAL 1367091434', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7621579-7655376=-33797', '1366768603-1366802400=-33797', '1367091434-1367125231=-33797', '28-31=-3', '6-7=-1', '22-24=-2', '3011+3428=6439', '2752+29554+7930=40236', '6439-40236=-33797', '1668659+11997+5816676+117808+3011+3428=7621579', '430722241+929689528+6232587+117808+3011+3428=1366768603', '1366768603+322831=1367091434', '6157746176-6615363584=-457617408', '6161121280-6157746176=3375104', '6157746176', '6615363584', 'DF_FREE_LIVE 6157746176', 'DF_FREE_END 6161121280', '929689528', '430722241', '6232587', '117808', '322831', '3011', '3428', '2752', '29554', '7930', '7655376', '1366802400', '1367125231', '40236', '6439', '-33797', '-457617408', '3375104', '29640', '15.604', '14.981', '14.857', '12.747', '2026-12-12T10:41:39+02:00', '2026-12-11T10:41:39+02:00', '2026-12-12T10:39:09+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '9.749', '11.254', '9.753', '9.791', '11.295', '9.795', '9.815', '11.319', '9.819', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS250-AUDIT.md', 'TMPIMAGE260-AUDIT.md', 'tmp/phase-status193', 'tmp/phase-release222', 'tmp/phase-hangsynth179', 'tmp/phase-shafix95', 'tmp/phase-assets250', 'tmp/phase-phoneready46', 'tmp/phase-push291', 'tmp/phase-tmpimage261', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 28(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
