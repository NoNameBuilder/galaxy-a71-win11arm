#!/usr/bin/env python3
"""TMPIMAGE292 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE292-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage292")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 32', 'NONZERO_PHASE_DIRS_LIVE 7', 'ZERO_PHASE_DIRS_LIVE 25', 'NONZERO_TOTAL_BYTES_DEPTH2 7655593', 'NONZERO_TOTAL_BYTES_DU 1366802617', 'ALL_PHASE_DU_TOTAL 1367125448', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7655593-7620749=34844', '1366802617-1366767773=34844', '1367125448-1367090604=34844', '32-28=4', '7-5=2', '25-23=2', '17353+14395+3096=34844', '8705-5609=3096', '1668659+11997+5816676+117808+17353+8705+14395=7655593', '929689528+430722241+6232587+117808+17353+8705+14395=1366802617', '1366802617+322831=1367125448', '1366644356+117808+17353+8705+14395=1366802617', '6387224576-6397624320=-10399744', '6387191808-6387224576=-32768', '6387191808-6397624320=-10432512', '6387191808-6374322176=12869632', '7.758-7.734=0.024', '9.262-9.239=0.023', '7.762-7.738=0.024', '6387224576', '6387191808', '6397624320', '6374322176', 'DF_FREE_LIVE 6387224576', 'DF_FREE_END 6387191808', '929689528', '430722241', '6232587', '117808', '322831', '17353', '14395', '8705', '5609', '34844', '3096', '30238', '20987', '21190', '17766', '-10399744', '-10432512', '-32768', '12869632', '7655593', '1366802617', '1367125448', '17.619', '16.996', '16.872', '14.761', '2026-12-12T12:42:33+02:00', '2026-12-11T12:42:33+02:00', '2026-12-12T12:41:07+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '2024-02-29T09:57:41+02:00', '7.734', '9.239', '7.738', '7.758', '9.262', '7.762', '7.790', '9.294', '7.794', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS277-AUDIT.md', 'TMPIMAGE291-AUDIT.md', 'tmp/phase-status210', 'tmp/phase-release253', 'tmp/phase-hangsynth197', 'tmp/phase-health267', 'tmp/phase-assets277', 'tmp/phase-stocksess54', 'tmp/phase-push308', 'tmp/phase-tmpimage292', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-status209', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 25(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 32(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 32 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
