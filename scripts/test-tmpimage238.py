#!/usr/bin/env python3
"""TMPIMAGE238 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE238-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage238")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 31', 'NONZERO_PHASE_DIRS_LIVE 8', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7677338', 'NONZERO_TOTAL_BYTES_DU 1366824362', 'ALL_PHASE_DU_TOTAL 1367147193', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7677338-7679578=-2240', '1366824362-1366826602=-2240', '1367147193-1367149433=-2240', '31-31=0', '8-8=0', '23-23=0', '31011+2995+9377+18099-63722=-2240', '31011+2995=34006', '34006+9377=43383', '43383+18099=61482', '61482-63722=-2240', '11997+1668659+31011+2995+117808+5816676+18815+9377=7677338', '430722241+929689528+31011+2995+117808+6232587+18815+9377=1366824362', '1366824362+322831=1367147193', '7381749760-7384014848=-2265088', '7381499904-7384014848=-2514944', '7381749760', '7384014848', '7381499904', 'DF_FREE_LIVE 7381749760', 'DF_FREE_END 7381499904', '929689528', '430722241', '6232587', '117808', '322831', '31011', '2995', '9377', '18815', '18099', '43383', '63722', '-2265088', '-2514944', '-2240', '21241', '33881', '30041', '21193', '11980', '14.796', '14.173', '14.049', '11.938', '2026-12-12T09:53:10+02:00', '2026-12-11T09:53:10+02:00', '2026-12-12T09:51:06+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '10.558', '12.062', '10.561', '10.592', '12.096', '10.596', '10.619', '12.123', '10.623', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS226-AUDIT.md', 'TMPIMAGE237-AUDIT.md', 'tmp/phase-status180', 'tmp/phase-release201', 'tmp/phase-hangsynth162', 'tmp/phase-health217', 'tmp/phase-assets226', 'tmp/phase-phoneready41', 'tmp/phase-push275', 'tmp/phase-tmpimage238', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-hangsynth163', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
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
        # ponytail: keep scratch (census.py) until final cleanup; rmdir fails silently if non-empty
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
