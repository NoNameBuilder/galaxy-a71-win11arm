#!/usr/bin/env python3
"""TMPIMAGE229 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE229-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage229")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 24', 'NONZERO_TOTAL_BYTES_DEPTH2 7622866', 'NONZERO_TOTAL_BYTES_DU 1366769890', 'ALL_PHASE_DU_TOTAL 1367092721', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7622866-7663353=-40487', '1366769890-1366810377=-40487', '1367092721-1367133208=-40487', '30-29=1', '6-5=1', '24-24=0', '0-40487=-40487', '40487-40487=0', '7663353-40487+0=7622866', '11997+1668659+117808+272+7454+5816676=7622866', '430722241+929689528+117808+272+7454+6232587=1366769890', '1366769890+322831=1367092721', '7432847360-7440330752=-7483392', '7432630272-7432847360=-217088', '7431917568-7432630272=-712704', '7432847360', '7440330752', 'DF_FREE_LIVE 7432847360', 'DF_FREE_END 7432630272', '929689528', '430722241', '6232587', '117808', '322831', '48213', '40487', '52059', '20570', '30325', '-40487', '-7483392', '-217088', '14.458', '13.836', '13.711', '11.601', '2026-12-12T09:32:54+02:00', '2026-12-11T09:32:54+02:00', '2026-12-12T09:27:10+02:00', '2026-12-12T09:32:56+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '10.895', '12.399', '10.899', '10.991', '12.495', '10.995', '11.213', '12.717', '11.217', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS217-AUDIT.md', 'TMPIMAGE228-AUDIT.md', 'tmp/phase-status174', 'tmp/phase-release195', 'tmp/phase-hangsynth158', 'tmp/phase-shafix88', 'tmp/phase-assets217', 'tmp/phase-stocksess40', 'tmp/phase-push269', 'tmp/phase-tmpimage229', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-health209', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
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
