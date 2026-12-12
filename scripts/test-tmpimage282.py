#!/usr/bin/env python3
"""TMPIMAGE282 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE282-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage282")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 27', 'NONZERO_PHASE_DIRS_LIVE 5', 'ZERO_PHASE_DIRS_LIVE 22', 'NONZERO_TOTAL_BYTES_DEPTH2 7621831', 'NONZERO_TOTAL_BYTES_DU 1366768855', 'ALL_PHASE_DU_TOTAL 1367091686', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7621831-7650833=-29002', '1366768855-1366797857=-29002', '1367091686-1367120688=-29002', '27-30=-3', '5-7=-2', '22-23=-1', '6691-3179-2582-29932=-29002', '1668659+11997+5816676+117808+6691=7621831', '929689528+430722241+6232587+117808+6691=1366768855', '1366768855+322831=1367091686', '1366644356+117808=1366762164', '1366762164+6691=1366768855', '6642286592-6678147072=-35860480', '6620573696-6642286592=-21712896', '6642286592-6716620800=-74334208', '8.088-8.057=0.031', '9.592-9.561=0.031', '8.091-8.061=0.030', '6642286592', '6678147072', '6716620800', '6620573696', 'DF_FREE_LIVE 6642286592', 'DF_FREE_END 6620573696', '929689528', '430722241', '6232587', '117808', '322831', '3179', '6691', '2582', '29932', '-35860480', '-21712896', '-74334208', '-29002', '7621831', '1366768855', '1367091686', '7650833', '24472', '4275', '11293', '4711', '17.296', '16.674', '16.550', '14.439', '2026-12-12T12:23:12+02:00', '2026-12-11T12:23:12+02:00', '2026-12-12T12:21:21+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '8.057', '9.561', '8.061', '8.088', '9.592', '8.091', '8.127', '9.631', '8.131', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS268-AUDIT.md', 'TMPIMAGE281-AUDIT.md', 'tmp/phase-status205', 'tmp/phase-release244', 'tmp/phase-hangsynth191', 'tmp/phase-shafix99', 'tmp/phase-assets268', 'tmp/phase-pitgate48', 'tmp/phase-push303', 'tmp/phase-tmpimage282', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-health259', 'tmp/phase-release243', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 5(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 27(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
