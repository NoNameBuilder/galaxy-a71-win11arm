#!/usr/bin/env python3
"""TMPIMAGE230 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE230-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage230")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 32', 'NONZERO_PHASE_DIRS_LIVE 8', 'ZERO_PHASE_DIRS_LIVE 24', 'NONZERO_TOTAL_BYTES_DEPTH2 7693071', 'NONZERO_TOTAL_BYTES_DU 1366840095', 'ALL_PHASE_DU_TOTAL 1367162926', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7693071-7622866=70205', '1366840095-1366769890=70205', '1367162926-1367092721=70205', '32-30=2', '8-6=2', '24-24=0', '0-70205=-70205', '70205-70205=0', '7622866-7726+77931=7693071', '77931-7726=70205', '26615+44746+405+6165=77931', '7454+272=7726', '11997+1668659+117808+26615+44746+405+6165+5816676=7693071', '430722241+929689528+117808+26615+44746+405+6165+6232587=1366840095', '1366840095+322831=1367162926', '7431118848-7432847360=-1728512', '7431008256-7431118848=-110592', '7431118848-7432630272=-1511424', '7431118848', '7432847360', 'DF_FREE_LIVE 7431118848', 'DF_FREE_END 7431008256', '929689528', '430722241', '6232587', '117808', '322831', '26615', '44746', '70205', '77931', '7726', '47323', '20958', '29706', '-70205', '-1728512', '-110592', '14.495', '13.873', '13.749', '11.638', '2026-12-12T09:35:09+02:00', '2026-12-11T09:35:09+02:00', '2026-12-12T09:32:54+02:00', '2026-12-12T09:35:53+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '10.858', '12.362', '10.862', '10.895', '12.399', '10.899', '10.991', '12.495', '10.995', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS218-AUDIT.md', 'TMPIMAGE229-AUDIT.md', 'tmp/phase-status175', 'tmp/phase-release195', 'tmp/phase-hangsynth159', 'tmp/phase-shafix89', 'tmp/phase-assets218', 'tmp/phase-pitgate37', 'tmp/phase-push270', 'tmp/phase-tmpimage230', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 24(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 8(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 32 NONZERO_PHASE_DIRS_LIVE 8 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
