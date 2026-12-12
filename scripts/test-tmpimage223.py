#!/usr/bin/env python3
"""TMPIMAGE223 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE223-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage223")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 31', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 25', 'NONZERO_TOTAL_BYTES_DEPTH2 7657988', 'NONZERO_TOTAL_BYTES_DU 1366805012', 'ALL_PHASE_DU_TOTAL 1367127843', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7657988-7615140=42848', '1366805012-1366762164=42848', '1367127843-1367084995=42848', '31-28=3', '6-4=2', '25-24=1', '7615140+37252+5596=7657988', '37252+5596=42848', '11997+1668659+117808+5816676+37252+5596=7657988', '430722241+929689528+117808+6232587+37252+5596=1366805012', '1366805012+322831=1367127843', '7488983040-7494144000=-5160960', '7466065920-7488983040=-22917120', '7488983040', '7494144000', '7466065920', 'DF_FREE_LIVE 7488983040', 'DF_FREE_END 7466065920', '929689528', '430722241', '6232587', '117808', '322831', '37252', '5596', '42848', '-5160960', '49212', '30344', '28624', '20450', '13.940', '13.318', '13.194', '11.083', '2026-12-12T09:01:50+02:00', '2026-12-11T09:01:50+02:00', '2026-12-12T08:59:56+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '11.413', '12.917', '11.417', '11.445', '12.949', '11.448', '11.479', '12.984', '11.483', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS213-AUDIT.md', 'TMPIMAGE222-AUDIT.md', 'tmp/phase-status171', 'tmp/phase-release190', 'tmp/phase-hangsynth155', 'tmp/phase-health205', 'tmp/phase-assets213', 'tmp/phase-phoneready38', 'tmp/phase-push264', 'tmp/phase-tmpimage223', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-health204', 'tmp/phase-push263', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 25(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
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
        # ponytail: census.py lives in SCRATCH; do not rmdir non-empty here, cleanup lane removes it. Seed dir removal attempted only if empty.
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
    print("PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
