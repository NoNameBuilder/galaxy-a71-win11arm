#!/usr/bin/env python3
"""TMPIMAGE260 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE260-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage260")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 31', 'NONZERO_PHASE_DIRS_LIVE 7', 'ZERO_PHASE_DIRS_LIVE 24', 'NONZERO_TOTAL_BYTES_DEPTH2 7655376', 'NONZERO_TOTAL_BYTES_DU 1366802400', 'ALL_PHASE_DU_TOTAL 1367125231', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7655376-7615140=40236', '1366802400-1366762164=40236', '1367125231-1367084995=40236', '31-28=3', '7-4=3', '24-24=0', '2752+29554+7930=40236', '40236-0=40236', '1668659+11997+5816676+117808+2752+29554+7930=7655376', '430722241+929689528+6232587+117808+2752+29554+7930=1366802400', '1366802400+322831=1367125231', '6615363584-7241900032=-626536448', '6582374400-6615363584=-32989184', '6615363584', '7241900032', 'DF_FREE_LIVE 6615363584', 'DF_FREE_END 6582374400', '929689528', '430722241', '6232587', '117808', '322831', '2752', '29554', '7930', '7615140', '1366762164', '1367084995', '40236', '-626536448', '-32989184', '29531', '14786', '43371', '19827', '15.562', '14.940', '14.816', '12.705', '2026-12-12T10:39:09+02:00', '2026-12-11T10:39:09+02:00', '2026-12-12T10:37:42+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '9.791', '11.295', '9.795', '9.815', '11.319', '9.819', '9.835', '11.339', '9.839', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS248-AUDIT.md', 'TMPIMAGE259-AUDIT.md', 'tmp/phase-status192', 'tmp/phase-release222', 'tmp/phase-hangsynth178', 'tmp/phase-health239', 'tmp/phase-assets248', 'tmp/phase-devsess46', 'tmp/phase-push290', 'tmp/phase-tmpimage260', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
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
