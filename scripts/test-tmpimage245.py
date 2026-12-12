#!/usr/bin/env python3
"""TMPIMAGE245 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE245-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage245")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 29', 'NONZERO_PHASE_DIRS_LIVE 7', 'ZERO_PHASE_DIRS_LIVE 22', 'NONZERO_TOTAL_BYTES_DEPTH2 7705051', 'NONZERO_TOTAL_BYTES_DU 1366852075', 'ALL_PHASE_DU_TOTAL 1367174906', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7705051-7626888=78163', '1366852075-1366773912=78163', '1367174906-1367096743=78163', '29-32=-3', '7-6=1', '22-26=-4', '50754+31187-3778=78163', '11997+1668659+50754+117808+5816676+31187+7970=7705051', '430722241+929689528+50754+117808+6232587+31187+7970=1366852075', '1366852075+322831=1367174906', '7326175232-7331139584=-4964352', '7326113792-7331086336=-4972544', '7326113792-7331139584=-5025792', '7326113792-7326175232=-61440', '7326175232', '7331139584', '7326113792', '7331086336', 'DF_FREE_LIVE 7326175232', 'DF_FREE_END 7326113792', '929689528', '430722241', '6232587', '117808', '322831', '50754', '31187', '3778', '7970', '7626888', '1366773912', '1367096743', '-4964352', '-4972544', '-5025792', '-61440', '78163', '20849', '64232', '20508', '39498', '9719', '4394', '37470', '15.075', '14.453', '14.329', '12.218', '2026-12-12T10:09:57+02:00', '2026-12-11T10:09:57+02:00', '2026-12-12T10:08:24+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '10.278', '11.782', '10.282', '10.304', '11.808', '10.307', '10.327', '11.831', '10.331', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS235-AUDIT.md', 'TMPIMAGE244-AUDIT.md', 'tmp/phase-status183', 'tmp/phase-release208', 'tmp/phase-hangsynth168', 'tmp/phase-health224', 'tmp/phase-assets235', 'tmp/phase-pitgate40', 'tmp/phase-push280', 'tmp/phase-tmpimage245', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
