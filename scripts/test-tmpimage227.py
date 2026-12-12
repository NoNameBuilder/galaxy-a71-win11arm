#!/usr/bin/env python3
"""TMPIMAGE227 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE227-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage227")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 29', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7670034', 'NONZERO_TOTAL_BYTES_DU 1366817058', 'ALL_PHASE_DU_TOTAL 1367139889', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7670034-7627834=42200', '1366817058-1366774858=42200', '1367139889-1367097689=42200', '29-31=-2', '6-7=-1', '23-24=-1', '48213-6013=42200', '6013-57862=-51849', '7627834-6013+48213=7670034', '11997+1668659+117808+48213+5816676+6681=7670034', '430722241+929689528+117808+48213+6232587+6681=1366817058', '1366817058+322831=1367139889', '7453732864-7480999936=-27267072', '7457427456-7453732864=3694592', '7453732864', '7480999936', 'DF_FREE_LIVE 7453732864', 'DF_FREE_END 7457427456', '929689528', '430722241', '6232587', '117808', '322831', '48213', '6681', '6013', '4500', '1513', '42200', '-51849', '-27267072', '30265', '21447', '13012', '21161', '14.140', '13.518', '13.394', '11.283', '2026-12-12T09:13:51+02:00', '2026-12-11T09:13:51+02:00', '2026-12-12T09:10:58+02:00', '2026-12-12T09:13:52+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '11.213', '12.717', '11.217', '11.261', '12.765', '11.265', '11.344', '12.848', '11.348', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS216-AUDIT.md', 'TMPIMAGE226-AUDIT.md', 'tmp/phase-status173', 'tmp/phase-release194', 'tmp/phase-hangsynth157', 'tmp/phase-health208', 'tmp/phase-assets216', 'tmp/phase-photorec37', 'tmp/phase-push267', 'tmp/phase-tmpimage227', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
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
