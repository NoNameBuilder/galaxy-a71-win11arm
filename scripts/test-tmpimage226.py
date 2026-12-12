#!/usr/bin/env python3
"""TMPIMAGE226 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE226-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage226")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 31', 'NONZERO_PHASE_DIRS_LIVE 7', 'ZERO_PHASE_DIRS_LIVE 24', 'NONZERO_TOTAL_BYTES_DEPTH2 7627834', 'NONZERO_TOTAL_BYTES_DU 1366774858', 'ALL_PHASE_DU_TOTAL 1367097689', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7627834-7679683=-51849', '1366774858-1366826707=-51849', '1367097689-1367149538=-51849', '31-30=1', '7-6=1', '24-24=0', '4500+1513=6013', '6013-57862=-51849', '7679683-57862+4500+1513=7627834', '11997+1668659+117808+4500+1513+5816676+6681=7627834', '430722241+929689528+117808+4500+1513+6232587+6681=1366774858', '1366774858+322831=1367097689', '7480999936-7474868224=6131712', '7481430016-7480999936=430080', '7480999936', '7474868224', 'DF_FREE_LIVE 7480999936', 'DF_FREE_END 7481430016', '929689528', '430722241', '6232587', '117808', '322831', '4500', '1513', '6681', '6013', '57862', '-51849', '6131712', '29569', '20657', '19589', '21207', '14.092', '13.470', '13.346', '11.235', '2026-12-12T09:10:58+02:00', '2026-12-11T09:10:58+02:00', '2026-12-12T09:05:59+02:00', '2026-12-12T09:11:00+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '11.261', '12.765', '11.265', '11.344', '12.848', '11.348', '11.381', '12.885', '11.385', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS216-AUDIT.md', 'TMPIMAGE225-AUDIT.md', 'tmp/phase-status173', 'tmp/phase-release192', 'tmp/phase-hangsynth156', 'tmp/phase-health207', 'tmp/phase-assets216', 'tmp/phase-devsess39', 'tmp/phase-push266', 'tmp/phase-tmpimage226', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-health208', 'tmp/phase-release193', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 24(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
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
        # ponytail: seed scratch may contain census files pre-cleanup; only rmdir if empty, else leave for cleanup step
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
    print("PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
