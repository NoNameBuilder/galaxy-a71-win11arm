#!/usr/bin/env python3
"""TMPIMAGE338 harness: audit tokens + stockxbl present + trio absent.
Seed: flip size token 28319 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE338-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage338")
SIZE_TOKEN = "28319"
SIZE_FLIPPED = "28320"
TOKENS = ['PHASE_DIRS_EXCL_OWN 3', 'NONZERO_PHASE_DIRS_LIVE 2', 'ZERO_PHASE_DIRS_LIVE 1', 'NONZERO_TOTAL_BYTES_DEPTH2 28319', 'NONZERO_TOTAL_BYTES_DU 28319', 'ALL_PHASE_DU_TOTAL 28319', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '28319', '28319-215488=-187169', '215488-28319=187169', '28319-988574=-960255', '988574-28319=960255', '3-5=-2', '5-3=2', '2-5=-3', '5-2=3', '1-0=1', '0-1=-1', '48574853120-48617582592=-42729472', '48617582592-48574853120=42729472', '48597262336-48574853120=22409216', '48574853120-48597262336=-22409216', '48597262336-48617582592=-20320256', '48617582592-48597262336=20320256', '28319-28319=0', '-187169', '187169', '-960255', '960255', '-42729472', '42729472', '22409216', '-22409216', '-20320256', '20320256', 'DF_FREE_LIVE 48574853120', 'DF_FREE_END 48597262336', '48574853120', '48617582592', '48597262336', '2024-02-29T09:57:41+02:00', '2026-12-12T14:41:05+02:00', '2026-12-11T14:41:05+02:00', '2026-12-12T14:40:21+02:00', '2026-12-12T14:40:55+02:00', '2026-12-12T14:40:44+02:00', '2026-12-11T20:10:06+02:00', '215488', '988574', '23639', '4680', '31984', '23976', '32476', '7224', 'TRIO_ABSENT True', 'tmp/phase-fd10 ABSENT', 'tmp/phase-drivers2 ABSENT', 'tmp/phase-pack10 ABSENT', 'tmp/phase-ipa ABSENT', 'tmp/phase-muperfect ABSENT', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', '389', 'tmp/phase-flash-pit.txt', 'TMPIMAGE337-AUDIT.md', 'tmp/phase-status233', 'tmp/phase-release294', 'tmp/phase-hangsynth221', 'tmp/phase-health298', 'tmp/phase-assets316', 'tmp/phase-fuzzfix3', 'tmp/phase-push333', 'tmp/phase-tmpimage338', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-muperfect', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', 'MOOT']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 1,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 2,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 3,
    r"28319(?!\d)",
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
        if fails:
            print(f"SEED_EXPECTED_FAIL fails={fails}")
            return 1
        print("SEED_UNEXPECTED_PASS")
        return 0
    fails = check(AUDIT) + live_fails()
    if fails:
        print(f"FAIL fails={fails}")
        return 1
    print("PASS PHASE_DIRS_EXCL_OWN 3 NONZERO_PHASE_DIRS_LIVE 2 ZERO_PHASE_DIRS_LIVE 1 STALE_CANDIDATE_COUNT 0 28319 TRIO_ABSENT True")
    return 0
if __name__ == "__main__":
    sys.exit(main())
