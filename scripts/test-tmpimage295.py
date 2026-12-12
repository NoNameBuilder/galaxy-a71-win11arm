#!/usr/bin/env python3
"""TMPIMAGE295 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE295-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage295")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 29', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 8101671', 'NONZERO_TOTAL_BYTES_DU 1367248695', 'ALL_PHASE_DU_TOTAL 1367571526', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '8101671-7627553=474118', '1367248695-1366774577=474118', '1367571526-1367097408=474118', '29-31=-2', '6-7=-1', '23-24=-1', '2943+11997+1668659+483588+117808+5816676=8101671', '2943+430722241+929689528+483588+117808+6232587=1367248695', '1367248695+322831=1367571526', '1366644356+2943+483588+117808=1367248695', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '6617104384-6621458432=-4354048', '6617104384-6617104384=0', '7.662-7.636=0.026', '9.166-9.140=0.026', '7.665-7.640=0.025', '2965+1693+7755=12413', '2943-12413+483588=474118', '7627553+474118=8101671', '1366774577+474118=1367248695', '1367097408+474118=1367571526', '6617104384', '6621458432', 'DF_FREE_LIVE 6617104384', 'DF_FREE_END 6617104384', '929689528', '430722241', '6232587', '117808', '322831', '2943', '483588', '2024-02-29T09:57:41+02:00', '7.636', '9.140', '7.640', '7.662', '9.166', '7.665', '7.699', '9.204', '7.703', '2026-12-12T12:48:27+02:00', '2026-12-11T12:48:27+02:00', '2026-12-12T12:46:55+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS280-AUDIT.md', 'TMPIMAGE294-AUDIT.md', 'tmp/phase-status212', 'tmp/phase-release256', 'tmp/phase-hangsynth198', 'tmp/phase-health270', 'tmp/phase-assets280', 'tmp/phase-phoneready53', 'tmp/phase-push310', 'tmp/phase-tmpimage295', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', '17.717', '17.095', '16.971', '14.860', '30316', '23000', '11586', '4550']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 23,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 6,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 29,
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
