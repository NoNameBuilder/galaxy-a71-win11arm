#!/usr/bin/env python3
"""TMPIMAGE244 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE244-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage244")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 32', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 26', 'NONZERO_TOTAL_BYTES_DEPTH2 7626888', 'NONZERO_TOTAL_BYTES_DU 1366773912', 'ALL_PHASE_DU_TOTAL 1367096743', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7626888-7617943=8945', '1366773912-1366764967=8945', '1367096743-1367087798=8945', '32-28=4', '6-5=1', '26-23=3', '3778+7970-2803=8945', '11997+1668659+3778+117808+5816676+7970=7626888', '430722241+929689528+3778+117808+6232587+7970=1366773912', '1366773912+322831=1367096743', '7331139584-7337414656=-6275072', '7331086336-7337394176=-6307840', '7331086336-7337414656=-6328320', '7331139584', '7337414656', '7331086336', '7337394176', 'DF_FREE_LIVE 7331139584', 'DF_FREE_END 7331086336', '929689528', '430722241', '6232587', '117808', '322831', '3778', '7970', '2803', '7617943', '1366764967', '1367087798', '-6275072', '-6307840', '-6328320', '8945', '20398', '31183', '20697', '14949', '37470', '15.049', '14.427', '14.303', '12.192', '2026-12-12T10:08:24+02:00', '2026-12-11T10:08:24+02:00', '2026-12-12T10:07:01+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '10.304', '11.808', '10.307', '10.327', '11.831', '10.331', '10.363', '11.867', '10.367', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS234-AUDIT.md', 'TMPIMAGE243-AUDIT.md', 'tmp/phase-status183', 'tmp/phase-release207', 'tmp/phase-hangsynth168', 'tmp/phase-health223', 'tmp/phase-assets234', 'tmp/phase-stocksess44', 'tmp/phase-push280', 'tmp/phase-tmpimage244', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-health224', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 26(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 32 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 26 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
