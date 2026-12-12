#!/usr/bin/env python3
"""TMPIMAGE250 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE250-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage250")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 24', 'NONZERO_TOTAL_BYTES_DEPTH2 7620692', 'NONZERO_TOTAL_BYTES_DU 1366767716', 'ALL_PHASE_DU_TOTAL 1367090547', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7620692-7618277=2415', '1366767716-1366765301=2415', '1367090547-1367088132=2415', '30-30=0', '6-5=1', '24-25=-1', '5552-3137=2415', '398+5154=5552', '11997+1668659+398+5154+117808+5816676=7620692', '430722241+929689528+398+5154+117808+6232587=1366767716', '1366767716+322831=1367090547', '7300665344-7301431296=-765952', '7300276224-7301300224=-1024000', '7300665344-7301300224=-634880', '7300276224-7301431296=-1155072', '7300665344', '7301431296', '7300276224', '7301300224', 'DF_FREE_LIVE 7300665344', 'DF_FREE_END 7300276224', '929689528', '430722241', '6232587', '117808', '322831', '398', '5154', '5552', '3137', '7618277', '1366765301', '1367088132', '-765952', '-1024000', '2415', '53084', '36993', '20571', '15.230', '14.607', '14.484', '12.373', '2026-12-12T10:19:13+02:00', '2026-12-11T10:19:13+02:00', '2026-12-12T10:17:57+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '10.123', '11.627', '10.127', '10.144', '11.649', '10.148', '10.171', '11.675', '10.175', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS239-AUDIT.md', 'TMPIMAGE249-AUDIT.md', 'tmp/phase-status186', 'tmp/phase-release212', 'tmp/phase-hangsynth172', 'tmp/phase-health230', 'tmp/phase-assets239', 'tmp/phase-pitgate41', 'tmp/phase-push284', 'tmp/phase-tmpimage250', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 24(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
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
        # only rmdir if empty; scratch may hold census scripts pre-cleanup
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
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
