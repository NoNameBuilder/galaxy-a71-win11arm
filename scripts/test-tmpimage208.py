#!/usr/bin/env python3
"""TMPIMAGE208 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE208-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage208")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 5', 'ZERO_PHASE_DIRS_LIVE 25', 'NONZERO_TOTAL_BYTES_DEPTH2 7618858', 'NONZERO_TOTAL_BYTES_DU 1366765882', 'ALL_PHASE_DU_TOTAL 1367088713', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7618858-7728727=-109869', '1366765882-1366875751=-109869', '1367088713-1367198582=-109869', '30-32=-2', '5-7=-2', '25-25=0', '7728727-113587+3718=7618858', '2996+103647+6944=113587', '3718+11997+1668659+117808+5816676=7618858', '3718+430722241+929689528+117808+6232587=1366765882', '1366765882+322831=1367088713', '7572897792-7583326208=-10428416', '7572897792', '7583326208', 'DF_FREE_LIVE 7572897792', '929689528', '430722241', '6232587', '117808', '322831', '3718', '2996', '103647', '6944', '113587', '-109869', '109869', '-10428416', '26163', '51728', '30256', '26195', '8879', '20724', '13.463', '12.840', '12.716', '10.605', '2026-12-12T08:33:12+02:00', '2026-12-11T08:33:12+02:00', '2026-12-12T08:30:56+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '11.890', '13.394', '11.894', '11.928', '13.432', '11.932', '11.964', '13.468', '11.968', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS201-AUDIT.md', 'TMPIMAGE207-AUDIT.md', 'tmp/phase-status160', 'tmp/phase-release177', 'tmp/phase-hangsynth146', 'tmp/phase-health193', 'tmp/phase-assets201', 'tmp/phase-pitgate33', 'tmp/phase-push254', 'tmp/phase-tmpimage208', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-assets202', 'tmp/phase-hangsynth147', 'tmp/phase-health194', 'tmp/phase-push253', 'tmp/phase-stocksess36', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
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
        # ponytail: seed harness rmdirs scratch only if empty; census files remain until final cleanup, postclean rerun after cleanup still PASS (seed recreates+removes)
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
