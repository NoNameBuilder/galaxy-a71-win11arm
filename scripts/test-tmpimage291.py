#!/usr/bin/env python3
"""TMPIMAGE291 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE291-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage291")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 28', 'NONZERO_PHASE_DIRS_LIVE 5', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7620749', 'NONZERO_TOTAL_BYTES_DU 1366767773', 'ALL_PHASE_DU_TOTAL 1367090604', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7620749-7615140=5609', '1366767773-1366762164=5609', '1367090604-1367084995=5609', '28-30=-2', '5-4=1', '23-26=-3', '1668659+11997+5816676+117808+5609=7620749', '929689528+430722241+6232587+117808+5609=1366767773', '1366767773+322831=1367090604', '1366644356+117808+5609=1366767773', '6397624320-6423859200=-26234880', '6374322176-6397624320=-23302144', '6374322176-6423580672=-49258496', '7.790-7.758=0.032', '9.294-9.262=0.032', '7.794-7.762=0.032', '6397624320', '6374322176', '6423859200', '6423580672', 'DF_FREE_LIVE 6397624320', 'DF_FREE_END 6374322176', '929689528', '430722241', '6232587', '117808', '322831', '5609', '64454', '29901', '26050', '17766', '20885', '-26234880', '-49258496', '-23302144', '7620749', '1366767773', '1367090604', '17.595', '16.972', '16.848', '14.738', '2026-12-12T12:41:07+02:00', '2026-12-11T12:41:07+02:00', '2026-12-12T12:39:12+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '2024-02-29T09:57:41+02:00', '7.758', '9.262', '7.762', '7.790', '9.294', '7.794', '7.814', '9.318', '7.818', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS276-AUDIT.md', 'TMPIMAGE290-AUDIT.md', 'tmp/phase-status209', 'tmp/phase-release252', 'tmp/phase-hangsynth196', 'tmp/phase-health267', 'tmp/phase-assets276', 'tmp/phase-stocksess54', 'tmp/phase-push308', 'tmp/phase-tmpimage291', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-shafix100', 'tmp/phase-stockready55', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 23(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 5(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 28(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
