#!/usr/bin/env python3
"""TMPIMAGE247 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE247-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage247")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 29', 'NONZERO_PHASE_DIRS_LIVE 7', 'ZERO_PHASE_DIRS_LIVE 22', 'NONZERO_TOTAL_BYTES_DEPTH2 7657313', 'NONZERO_TOTAL_BYTES_DU 1366804337', 'ALL_PHASE_DU_TOTAL 1367127168', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7657313-7618476=38837', '1366804337-1366765500=38837', '1367127168-1367088331=38837', '29-28=1', '7-5=2', '22-23=-1', '-3336+31620+3286+7267=38837', '11997+1668659+31620+117808+5816676+3286+7267=7657313', '430722241+929689528+31620+117808+6232587+3286+7267=1366804337', '1366804337+322831=1367127168', '7317950464-7318528000=-577536', '7317786624-7317651456=135168', '7317786624-7318528000=-741376', '7317950464-7317651456=299008', '7317950464', '7318528000', '7317786624', '7317651456', 'DF_FREE_LIVE 7317950464', 'DF_FREE_END 7317786624', '929689528', '430722241', '6232587', '117808', '322831', '31620', '3286', '7267', '3336', '7618476', '1366765500', '1367088331', '-577536', '135168', '-741376', '299008', '38837', '20061', '30647', '20241', '41507', '12280', '15.145', '14.523', '14.399', '12.288', '2026-12-12T10:14:08+02:00', '2026-12-11T10:14:08+02:00', '2026-12-12T10:12:46+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '10.208', '11.712', '10.212', '10.231', '11.735', '10.235', '10.278', '11.782', '10.282', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS237-AUDIT.md', 'TMPIMAGE246-AUDIT.md', 'tmp/phase-status185', 'tmp/phase-release209', 'tmp/phase-hangsynth169', 'tmp/phase-health226', 'tmp/phase-assets237', 'tmp/phase-photorec41', 'tmp/phase-push282', 'tmp/phase-tmpimage247', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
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
