#!/usr/bin/env python3
"""TMPIMAGE212 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE212-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage212")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 32', 'NONZERO_PHASE_DIRS_LIVE 7', 'ZERO_PHASE_DIRS_LIVE 25', 'NONZERO_TOTAL_BYTES_DEPTH2 7682432', 'NONZERO_TOTAL_BYTES_DU 1366829456', 'ALL_PHASE_DU_TOTAL 1367152287', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7682432-7624966=57466', '1366829456-1366771990=57466', '1367152287-1367094821=57466', '32-30=2', '7-6=1', '25-24=1', '7624966-6867-2959+3969+3479+59844=7682432', '-6867-2959+3969+3479+59844=57466', '6867+2959=9826', '11997+1668659+117808+5816676+3969+3479+59844=7682432', '430722241+929689528+117808+6232587+3969+3479+59844=1366829456', '1366829456+322831=1367152287', '7554625536-7560396800=-5771264', '7554625536', '7560396800', 'DF_FREE_LIVE 7554625536', '929689528', '430722241', '6232587', '117808', '322831', '6867', '67292', '9826', '59844', '3969', '3479', '57466', '-5771264', '26848', '23691', '11650', '29985', '29818', '20310', '13.589', '12.967', '12.843', '10.732', '2026-12-12T08:40:46+02:00', '2026-12-11T08:40:46+02:00', '2026-12-12T08:40:47+02:00', '2026-12-12T08:39:03+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '11.764', '13.268', '11.768', '11.793', '13.297', '11.797', '11.828', '13.332', '11.832', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS204-AUDIT.md', 'TMPIMAGE211-AUDIT.md', 'tmp/phase-status163', 'tmp/phase-release180', 'tmp/phase-hangsynth148', 'tmp/phase-health196', 'tmp/phase-assets204', 'tmp/phase-phoneready36', 'tmp/phase-push256', 'tmp/phase-tmpimage212', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-status162', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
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
    print("PASS PHASE_DIRS_EXCL_OWN 32 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
