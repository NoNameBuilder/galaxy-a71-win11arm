#!/usr/bin/env python3
"""TMPIMAGE318 harness: audit tokens + stockxbl present + trio absent.
Seed: flip size token 29724 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE318-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage318")
SIZE_TOKEN = "29724"
SIZE_FLIPPED = "29725"
TOKENS = ['PHASE_DIRS_EXCL_OWN 2', 'NONZERO_PHASE_DIRS_LIVE 2', 'ZERO_PHASE_DIRS_LIVE 0', 'NONZERO_TOTAL_BYTES_DEPTH2 29724', 'NONZERO_TOTAL_BYTES_DU 29724', 'ALL_PHASE_DU_TOTAL 29724', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '29724', '29724-5522=24202', '5522-29724=-24202', '2-3=-1', '49162252288-49264680960=-102428672', '49162252288-6454370304=42707881984', '5522', '24202', '49162252288', '49264680960', '49140101120', '6454370304', '-102428672', '42707881984', 'DF_FREE_LIVE 49162252288', 'DF_FREE_END 49140101120', '2024-02-29T09:57:41+02:00', '2026-12-12T13:54:00+02:00', '2026-12-11T13:54:00+02:00', 'TRIO_ABSENT True', 'tmp/phase-fd10 ABSENT', 'tmp/phase-drivers2 ABSENT', 'tmp/phase-pack10 ABSENT', 'tmp/phase-ipa ABSENT', 'tmp/phase-muperfect ABSENT', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', '389', 'tmp/phase-flash-pit.txt', 'TMPIMAGE317-AUDIT.md', 'tmp/phase-status223', 'tmp/phase-release278', 'tmp/phase-hangsynth212', 'tmp/phase-health286', 'tmp/phase-assets300', 'tmp/phase-fuzz1', 'tmp/phase-push323', 'tmp/phase-tmpimage318', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-muperfect', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', '57043', '32426', '18320', '28144', '4464', 'MOOT']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 0,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 2,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 2,
    r"29724(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 2 NONZERO_PHASE_DIRS_LIVE 2 ZERO_PHASE_DIRS_LIVE 0 STALE_CANDIDATE_COUNT 0 29724 TRIO_ABSENT True")
    return 0
if __name__ == "__main__":
    sys.exit(main())
