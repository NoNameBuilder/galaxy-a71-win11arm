#!/usr/bin/env python3
"""TMPIMAGE281 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE281-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage281")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 7', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7650833', 'NONZERO_TOTAL_BYTES_DU 1366797857', 'ALL_PHASE_DU_TOTAL 1367120688', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7650833-7650666=167', '1366797857-1366797690=167', '1367120688-1367120521=167', '30-29=1', '7-6=1', '23-23=0', '3179+2582+29932-3164-32362=167', '1668659+11997+5816676+117808+3179+2582+29932=7650833', '929689528+430722241+6232587+117808+3179+2582+29932=1366797857', '1366797857+322831=1367120688', '1366644356+117808=1366762164', '1366762164+3179=1366765343', '1366765343+2582=1366767925', '1366767925+29932=1366797857', '6678147072-6716620800=-38473728', '6678056960-6678147072=-90112', '6678147072-6716145664=-37998592', '8.127-8.088=0.039', '9.631-9.592=0.039', '8.131-8.091=0.040', '6678147072', '6716620800', '6716145664', '6678056960', 'DF_FREE_LIVE 6678147072', 'DF_FREE_END 6678056960', '929689528', '430722241', '6232587', '117808', '322831', '3164', '3179', '2582', '29932', '32362', '-38473728', '-90112', '-37998592', '167', '7650833', '1366797857', '1367120688', '7650666', '54330', '30357', '14131', '17.265', '16.643', '16.519', '14.408', '2026-12-12T12:21:21+02:00', '2026-12-11T12:21:21+02:00', '2026-12-12T12:18:58+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '8.088', '9.592', '8.091', '8.127', '9.631', '8.131', '8.165', '9.669', '8.169', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS268-AUDIT.md', 'TMPIMAGE280-AUDIT.md', 'tmp/phase-status204', 'tmp/phase-release243', 'tmp/phase-hangsynth190', 'tmp/phase-health259', 'tmp/phase-assets268', 'tmp/phase-stockready53', 'tmp/phase-push303', 'tmp/phase-tmpimage281', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-assets266', 'tmp/phase-push302', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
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
