#!/usr/bin/env python3
"""TMPIMAGE210 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE210-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage210")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 29', 'NONZERO_PHASE_DIRS_LIVE 5', 'ZERO_PHASE_DIRS_LIVE 24', 'NONZERO_TOTAL_BYTES_DEPTH2 7620104', 'NONZERO_TOTAL_BYTES_DU 1366767128', 'ALL_PHASE_DU_TOTAL 1367089959', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7620104-7708535=-88431', '1366767128-1366855559=-88431', '1367089959-1367178390=-88431', '29-32=-3', '5-7=-2', '24-25=-1', '7708535-93395+4964=7620104', '33884+54753+4758=93395', '4964-0=4964', '4964+11997+1668659+117808+5816676=7620104', '4964+430722241+929689528+117808+6232587=1366767128', '1366767128+322831=1367089959', '7565074432-7570571264=-5496832', '7565074432', '7570571264', 'DF_FREE_LIVE 7565074432', '929689528', '430722241', '6232587', '117808', '322831', '4964', '93395', '88431', '-88431', '-5496832', '30125', '22840', '20719', '13.525', '12.903', '12.779', '10.668', '2026-12-12T08:36:57+02:00', '2026-12-11T08:36:57+02:00', '2026-12-12T08:35:18+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '11.828', '13.332', '11.832', '11.855', '13.359', '11.859', '11.890', '13.394', '11.894', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS203-AUDIT.md', 'TMPIMAGE209-AUDIT.md', 'tmp/phase-status162', 'tmp/phase-release179', 'tmp/phase-hangsynth147', 'tmp/phase-health195', 'tmp/phase-assets203', 'tmp/phase-photorec34', 'tmp/phase-push255', 'tmp/phase-tmpimage210', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-assets202', 'tmp/phase-devsess36', 'tmp/phase-status161', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 24(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 5(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
