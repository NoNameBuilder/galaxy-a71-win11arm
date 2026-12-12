#!/usr/bin/env python3
"""TMPIMAGE264 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE264-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage264")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 7', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7635145', 'NONZERO_TOTAL_BYTES_DU 1366782169', 'ALL_PHASE_DU_TOTAL 1367105000', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7635145-7629922=5223', '1366782169-1366776946=5223', '1367105000-1367099777=5223', '30-29=1', '7-6=1', '23-23=0', '5223-0=5223', '1668659+11997+5816676+117808+3422+12715+3868=7635145', '430722241+929689528+6232587+117808+3422+12715+3868=1366782169', '1366782169+322831=1367105000', '3422+12715+3868=20005', '3276+11506=14782', '20005-14782=5223', '7042039808-7048478720=-6438912', '7042031616-7042039808=-8192', '7042039808-7044997120=-2957312', '7042039808', '7048478720', 'DF_FREE_LIVE 7042039808', 'DF_FREE_END 7042031616', '929689528', '430722241', '6232587', '117808', '322831', '3422', '12715', '3868', '3276', '11506', '7629922', '1366776946', '1367099777', '-6438912', '-8192', '-2957312', '5223', '60934', '31120', '14994', '17509', '9480', '15.687', '15.065', '14.941', '12.830', '2026-12-12T10:46:40+02:00', '2026-12-11T10:46:40+02:00', '2026-12-12T10:44:49+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '9.666', '11.170', '9.670', '9.696', '11.201', '9.700', '9.728', '11.232', '9.732', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS252-AUDIT.md', 'TMPIMAGE263-AUDIT.md', 'tmp/phase-status194', 'tmp/phase-release225', 'tmp/phase-hangsynth180', 'tmp/phase-health242', 'tmp/phase-assets252', 'tmp/phase-pitgate44', 'tmp/phase-push292', 'tmp/phase-tmpimage264', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 23(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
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
        if fails:
            print(f"SEED_EXPECTED_FAIL fails={fails}")
            return 1
        print("SEED_UNEXPECTED_PASS")
        return 0
    fails = check(AUDIT) + live_fails()
    if fails:
        print(f"FAIL fails={fails}")
        return 1
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
