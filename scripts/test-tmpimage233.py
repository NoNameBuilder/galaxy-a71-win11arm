#!/usr/bin/env python3
"""TMPIMAGE233 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE233-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage233")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 31', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 25', 'NONZERO_TOTAL_BYTES_DEPTH2 7650033', 'NONZERO_TOTAL_BYTES_DU 1366797057', 'ALL_PHASE_DU_TOTAL 1367119888', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7650033-7615140=34893', '1366797057-1366762164=34893', '1367119888-1367084995=34893', '31-28=3', '6-4=2', '25-24=1', '34893-34893=0', '11997+1668659+117808+5816676+29181+5712=7650033', '430722241+929689528+117808+6232587+29181+5712=1366797057', '1366797057+322831=1367119888', '29181+5712=34893', '7402692608-7413473280=-10780672', '7402676224-7402692608=-16384', '7401353216-7402676224=-1323008', '7402692608-7421775872=-19083264', '7402692608', '7413473280', 'DF_FREE_LIVE 7402692608', 'DF_FREE_END 7402676224', '929689528', '430722241', '6232587', '117808', '322831', '29181', '5712', '34893', '20639', '29987', '50384', '29105', '13363', '-10780672', '-16384', '-1323008', '14.653', '14.030', '13.906', '11.796', '2026-12-12T09:44:36+02:00', '2026-12-11T09:44:36+02:00', '2026-12-12T09:42:42+02:00', '2026-12-12T09:44:48+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '10.700', '12.204', '10.704', '10.732', '12.236', '10.736', '10.784', '12.288', '10.788', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS220-AUDIT.md', 'TMPIMAGE232-AUDIT.md', 'tmp/phase-status177', 'tmp/phase-release197', 'tmp/phase-hangsynth160', 'tmp/phase-health212', 'tmp/phase-assets220', 'tmp/phase-photorec38', 'tmp/phase-push272', 'tmp/phase-tmpimage233', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 25(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
