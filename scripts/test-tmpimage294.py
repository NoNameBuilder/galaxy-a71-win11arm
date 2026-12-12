#!/usr/bin/env python3
"""TMPIMAGE294 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE294-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage294")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 31', 'NONZERO_PHASE_DIRS_LIVE 7', 'ZERO_PHASE_DIRS_LIVE 24', 'NONZERO_TOTAL_BYTES_DEPTH2 7627553', 'NONZERO_TOTAL_BYTES_DU 1366774577', 'ALL_PHASE_DU_TOTAL 1367097408', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '7627553-7685514=-57961', '1366774577-1366832538=-57961', '1367097408-1367155369=-57961', '31-29=2', '7-6=1', '24-23=1', '11997+1668659+117808+5816676+2965+1693+7755=7627553', '430722241+929689528+117808+6232587+2965+1693+7755=1366774577', '1366774577+322831=1367097408', '1366644356+117808+2965+1693+7755=1366774577', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '6621458432-6674833408=-53374976', '6633951232-6621458432=12492800', '6633951232-6674833408=-40882176', '7.699-7.662=0.037', '9.204-9.166=0.038', '7.703-7.665=0.038', '68379+1995=70374', '2965+1693+7755=12413', '12413-70374=-57961', '1995=1995', '6621458432', '6674833408', '6633951232', 'DF_FREE_LIVE 6621458432', 'DF_FREE_END 6633951232', '929689528', '430722241', '6232587', '117808', '322831', '2965', '1693', '7755', '2024-02-29T09:57:41+02:00', '7.662', '9.166', '7.665', '7.699', '9.204', '7.703', '7.734', '9.239', '7.738', '2026-12-12T12:46:55+02:00', '2026-12-11T12:46:55+02:00', '2026-12-12T12:44:39+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS279-AUDIT.md', 'TMPIMAGE293-AUDIT.md', 'tmp/phase-status211', 'tmp/phase-release256', 'tmp/phase-hangsynth198', 'tmp/phase-shafix101', 'tmp/phase-assets279', 'tmp/phase-photorec51', 'tmp/phase-push310', 'tmp/phase-tmpimage294', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', '17.691', '17.069', '16.945', '14.834', '56172', '30205', '4297', '12901']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 24,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 7,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 31,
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
    print("PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
