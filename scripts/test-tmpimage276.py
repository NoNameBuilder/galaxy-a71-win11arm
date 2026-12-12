#!/usr/bin/env python3
"""TMPIMAGE276 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE276-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage276")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 29', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7626948', 'NONZERO_TOTAL_BYTES_DU 1366773972', 'ALL_PHASE_DU_TOTAL 1367096803', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7626948-7618665=8283', '1366773972-1366765689=8283', '1367096803-1367088520=8283', '29-30=-1', '6-5=1', '23-25=-2', '2190+9618-3525=8283', '1668659+11997+5816676+117808+2190+9618=7626948', '430722241+929689528+6232587+117808+2190+9618=1366773972', '1366773972+322831=1367096803', '1366644356+117808=1366762164', '1366762164+2190=1366764354', '1366764354+9618=1366773972', '6495203328-6518026240=-22822912', '6495088640-6495203328=-114688', '6495203328-6495490048=-286720', '8.292-8.254=0.038', '9.796-9.758=0.038', '8.296-8.258=0.038', '6495203328', '6518026240', '6495490048', '6495088640', 'DF_FREE_LIVE 6495203328', 'DF_FREE_END 6495088640', '929689528', '430722241', '6232587', '117808', '322831', '2190', '9618', '3525', '8283', '-22822912', '-114688', '-286720', '7618665', '1366765689', '1367088520', '30086', '21905', '15329', '12540', '17.099', '16.477', '16.353', '14.242', '2026-12-12T12:11:24+02:00', '2026-12-11T12:11:24+02:00', '2026-12-12T12:09:07+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '8.254', '9.758', '8.258', '8.292', '9.796', '8.296', '8.318', '9.822', '8.321', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS262-AUDIT.md', 'TMPIMAGE275-AUDIT.md', 'tmp/phase-status201', 'tmp/phase-release238', 'tmp/phase-hangsynth186', 'tmp/phase-health253', 'tmp/phase-assets262', 'tmp/phase-photorec47', 'tmp/phase-push299', 'tmp/phase-tmpimage276', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-assets261', 'tmp/phase-shafix98', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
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
