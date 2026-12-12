#!/usr/bin/env python3
"""TMPIMAGE320 harness: audit tokens + stockxbl present + trio absent.
Seed: flip size token 68240 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE320-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage320")
SIZE_TOKEN = "68240"
SIZE_FLIPPED = "68241"
TOKENS = ['PHASE_DIRS_EXCL_OWN 4', 'NONZERO_PHASE_DIRS_LIVE 4', 'ZERO_PHASE_DIRS_LIVE 0', 'NONZERO_TOTAL_BYTES_DEPTH2 68240', 'NONZERO_TOTAL_BYTES_DU 68240', 'ALL_PHASE_DU_TOTAL 68240', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '68240', '68240-23418=44822', '23418-68240=-44822', '4-5=-1', '49161068544-49178812416=-17743872', '49161068544-6454370304=42706698240', '23418', '44822', '49161068544', '49178812416', '49160908800', '6454370304', '-17743872', '42706698240', 'DF_FREE_LIVE 49161068544', 'DF_FREE_END 49160908800', '2024-02-29T09:57:41+02:00', '2026-12-12T13:57:25+02:00', '2026-12-11T13:57:25+02:00', 'TRIO_ABSENT True', 'tmp/phase-fd10 ABSENT', 'tmp/phase-drivers2 ABSENT', 'tmp/phase-pack10 ABSENT', 'tmp/phase-ipa ABSENT', 'tmp/phase-muperfect ABSENT', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', '389', 'tmp/phase-flash-pit.txt', 'TMPIMAGE319-AUDIT.md', 'tmp/phase-status224', 'tmp/phase-release280', 'tmp/phase-hangsynth212', 'tmp/phase-health287', 'tmp/phase-assets301', 'tmp/phase-fuzz1', 'tmp/phase-push324', 'tmp/phase-tmpimage320', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-muperfect', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', '32462', '18483', '28241', '13895', 'MOOT']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 0,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 4,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 4,
    r"68240(?!\d)",
    r"TRIO_ABSENT True(?!\d)",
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
    for n in ["phase-fd10", "phase-drivers2", "phase-pack10"]:
        if os.path.exists(os.path.join(ROOT, "tmp", n)):
            fails.append(f"tmp/{n} unexpectedly present (TRIO_ABSENT)")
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
        # only rmdir if empty (census.py may still be there pre-cleanup; seed copy self-cleans)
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
    print("PASS PHASE_DIRS_EXCL_OWN 4 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 0 STALE_CANDIDATE_COUNT 0 68240 TRIO_ABSENT True")
    return 0
if __name__ == "__main__":
    sys.exit(main())
