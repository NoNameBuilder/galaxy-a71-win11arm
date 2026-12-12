#!/usr/bin/env python3
"""TMPIMAGE321 harness: audit tokens + stockxbl present + trio absent.
Seed: flip size token 11712 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE321-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage321")
SIZE_TOKEN = "11712"
SIZE_FLIPPED = "11713"
TOKENS = ['PHASE_DIRS_EXCL_OWN 1', 'NONZERO_PHASE_DIRS_LIVE 1', 'ZERO_PHASE_DIRS_LIVE 0', 'NONZERO_TOTAL_BYTES_DEPTH2 11712', 'NONZERO_TOTAL_BYTES_DU 11712', 'ALL_PHASE_DU_TOTAL 11712', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '11712', '11712-68240=-56528', '68240-11712=56528', '1-4=-3', '4-1=3', '48895975424-49161068544=-265093120', '48895975424-6454370304=42441605120', '48883335168-48895975424=-12640256', '68240', '-56528', '48895975424', '49161068544', '48883335168', '6454370304', '-265093120', '42441605120', 'DF_FREE_LIVE 48895975424', 'DF_FREE_END 48883335168', '2024-02-29T09:57:41+02:00', '2026-12-12T14:00:00+02:00', '2026-12-11T14:00:00+02:00', '2026-12-12T13:58:39+02:00', 'TRIO_ABSENT True', 'tmp/phase-fd10 ABSENT', 'tmp/phase-drivers2 ABSENT', 'tmp/phase-pack10 ABSENT', 'tmp/phase-ipa ABSENT', 'tmp/phase-muperfect ABSENT', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', '389', 'tmp/phase-flash-pit.txt', 'TMPIMAGE320-AUDIT.md', 'tmp/phase-status224', 'tmp/phase-release280', 'tmp/phase-hangsynth213', 'tmp/phase-health288', 'tmp/phase-assets302', 'tmp/phase-fuzzfix1', 'tmp/phase-push324', 'tmp/phase-tmpimage321', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-muperfect', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', '61818', '32371', '19050', '4577', 'MOOT']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 0,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 1,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 1,
    r"11712(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 1 NONZERO_PHASE_DIRS_LIVE 1 ZERO_PHASE_DIRS_LIVE 0 STALE_CANDIDATE_COUNT 0 11712 TRIO_ABSENT True")
    return 0
if __name__ == "__main__":
    sys.exit(main())
