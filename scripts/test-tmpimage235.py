#!/usr/bin/env python3
"""TMPIMAGE235 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE235-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage235")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 29', 'NONZERO_PHASE_DIRS_LIVE 7', 'ZERO_PHASE_DIRS_LIVE 22', 'NONZERO_TOTAL_BYTES_DEPTH2 7626594', 'NONZERO_TOTAL_BYTES_DU 1366773618', 'ALL_PHASE_DU_TOTAL 1367096449', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7626594-7627270=-676', '1366773618-1366774294=-676', '1367096449-1367097125=-676', '29-32=-3', '7-7=0', '22-25=-3', '4057-2887=1170', '1776+1170=2946', '2946-3622=-676', '3622-2946=676', '11997+1668659+1776+117808+5816676+4057+5621=7626594', '430722241+929689528+1776+117808+6232587+4057+5621=1366773618', '1366773618+322831=1367096449', '7396134912-7401811968=-5677056', '7396417536-7396134912=282624', '7398973440-7396417536=2555904', '7398973440-7396134912=2838528', '7396417536-7401615360=-5197824', '7396134912-7397789696=-1654784', '7396134912', '7401811968', '7396417536', '7398973440', 'DF_FREE_LIVE 7396134912', 'DF_FREE_END 7396417536', 'DF_FREE_ENDPROBE2 7398973440', '929689528', '430722241', '6232587', '117808', '322831', '1776', '4057', '5621', '3622', '1170', '2946', '-676', '-5677056', '282624', '2555904', '2838528', '-5197824', '-1654784', '22178', '31795', '53344', '31414', '20926', '14526', '21114', '4499', '14.704', '14.082', '13.958', '11.847', '2026-12-12T09:47:41+02:00', '2026-12-11T09:47:41+02:00', '2026-12-12T09:46:09+02:00', '2026-12-12T09:48:01+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '10.649', '12.153', '10.653', '10.674', '12.180', '10.678', '10.700', '12.204', '10.704', '10.643', '12.147', '10.647', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS222-AUDIT.md', 'TMPIMAGE234-AUDIT.md', 'tmp/phase-status178', 'tmp/phase-release199', 'tmp/phase-hangsynth161', 'tmp/phase-health214', 'tmp/phase-assets222', 'tmp/phase-stocksess41', 'tmp/phase-push273', 'tmp/phase-tmpimage235', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-assets223', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 29(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
