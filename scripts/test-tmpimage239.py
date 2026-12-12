#!/usr/bin/env python3
"""TMPIMAGE239 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE239-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage239")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 29', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7654388', 'NONZERO_TOTAL_BYTES_DU 1366801412', 'ALL_PHASE_DU_TOTAL 1367124243', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7654388-7677338=-22950', '1366801412-1366824362=-22950', '1367124243-1367147193=-22950', '29-31=-2', '6-8=-2', '23-23=0', '31011+2995+18815=52821', '31011+2995=34006', '34006+18815=52821', '29871-52821=-22950', '29871+11997=41868', '11997+1668659+29871+117808+5816676+9377=7654388', '430722241+929689528+29871+117808+6232587+9377=1366801412', '1366801412+322831=1367124243', '7374921728-7381749760=-6828032', '7374872576-7381749760=-6877184', '7374921728', '7381749760', '7374872576', 'DF_FREE_LIVE 7374921728', 'DF_FREE_END 7374872576', '929689528', '430722241', '6232587', '117808', '322831', '29871', '9377', '31011', '2995', '18815', '52821', '34006', '41868', '-6828032', '-6877184', '-22950', '21433', '32589', '9243', '4433', '55560', '14.832', '14.210', '14.086', '11.975', '2026-12-12T09:55:22+02:00', '2026-12-11T09:55:22+02:00', '2026-12-12T09:53:10+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '10.521', '12.025', '10.525', '10.558', '12.062', '10.561', '10.592', '12.096', '10.596', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS227-AUDIT.md', 'TMPIMAGE238-AUDIT.md', 'tmp/phase-status180', 'tmp/phase-release202', 'tmp/phase-hangsynth163', 'tmp/phase-health218', 'tmp/phase-assets227', 'tmp/phase-stockready44', 'tmp/phase-push275', 'tmp/phase-tmpimage239', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
