#!/usr/bin/env python3
"""TMPIMAGE207 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE207-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage207")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 32', 'NONZERO_PHASE_DIRS_LIVE 7', 'ZERO_PHASE_DIRS_LIVE 25', 'NONZERO_TOTAL_BYTES_DEPTH2 7728727', 'NONZERO_TOTAL_BYTES_DU 1366875751', 'ALL_PHASE_DU_TOTAL 1367198582', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7728727-7630036=98691', '1366875751-1366777060=98691', '1367198582-1367099891=98691', '32-29=3', '7-6=1', '25-23=2', '7630036-14896+113587=7728727', '8867+6029=14896', '2996+103647+6944=113587', '11997+1668659+117808+5816676+6944+2996+103647=7728727', '430722241+929689528+117808+6232587+6944+2996+103647=1366875751', '1366875751+322831=1367198582', '7583326208-7554146304=29179904', '7583326208', '7554146304', 'DF_FREE_LIVE 7583326208', '929689528', '430722241', '6232587', '117808', '322831', '8867', '6029', '14896', '2996', '103647', '6944', '113587', '98691', '29179904', '25161', '30402', '7583', '13.425', '12.803', '12.679', '10.568', '2026-12-12T08:30:56+02:00', '2026-12-11T08:30:56+02:00', '2026-12-12T08:28:46+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '11.928', '13.432', '11.932', '11.964', '13.468', '11.968', '11.994', '13.498', '11.998', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS200-AUDIT.md', 'TMPIMAGE206-AUDIT.md', 'tmp/phase-status160', 'tmp/phase-release176', 'tmp/phase-hangsynth146', 'tmp/phase-shafix84', 'tmp/phase-assets201', 'tmp/phase-stocksess36', 'tmp/phase-push253', 'tmp/phase-tmpimage207', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-health193', 'tmp/phase-push252', 'tmp/phase-release175', 'tmp/phase-status159', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 25(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 32(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 32 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
