#!/usr/bin/env python3
"""TMPIMAGE316 harness: audit tokens + stockxbl present + trio absent.
Seed: flip size token 2508 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE316-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage316")
SIZE_TOKEN = "2508"
SIZE_FLIPPED = "2509"
TOKENS = ['PHASE_DIRS_EXCL_OWN 3', 'NONZERO_PHASE_DIRS_LIVE 1', 'ZERO_PHASE_DIRS_LIVE 2', 'NONZERO_TOTAL_BYTES_DEPTH2 2508', 'NONZERO_TOTAL_BYTES_DU 2508', 'ALL_PHASE_DU_TOTAL 2508', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '2508', '58504-2508=55996', '7-3=4', '3-7=-4', '4-2=2', '3-1=2', '1366644356-1366644356=0', '49297870848-17368248320=31929622528', '49297870848-6454370304=42843500544', '58504', '55996', '49297870848', '17368248320', '6454370304', '31929622528', '42843500544', 'DF_FREE_LIVE 49297870848', 'DF_FREE_END 49297870848', '2024-02-29T09:57:41+02:00', '2026-12-12T13:47:52+02:00', '2026-12-11T13:47:52+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', 'TRIO_ABSENT True', 'tmp/phase-fd10 ABSENT', 'tmp/phase-drivers2 ABSENT', 'tmp/phase-pack10 ABSENT', 'tmp/phase-ipa ABSENT', 'tmp/phase-muperfect ABSENT', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', '389', 'tmp/phase-flash-pit.txt', 'TMPIMAGE315-AUDIT.md', 'tmp/phase-status222', 'tmp/phase-release277', 'tmp/phase-hangsynth211', 'tmp/phase-health285', 'tmp/phase-assets299', 'tmp/phase-phoneready57', 'tmp/phase-push323', 'tmp/phase-tmpimage316', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-muperfect', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', '59181', '32366', 'MOOT']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 2,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 1,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 3,
    r"2508(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 3 NONZERO_PHASE_DIRS_LIVE 1 ZERO_PHASE_DIRS_LIVE 2 STALE_CANDIDATE_COUNT 0 2508 TRIO_ABSENT True")
    return 0
if __name__ == "__main__":
    sys.exit(main())
