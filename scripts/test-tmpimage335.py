#!/usr/bin/env python3
"""TMPIMAGE335 harness: audit tokens + stockxbl present + trio absent.
Seed: flip size token 73772 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE335-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage335")
SIZE_TOKEN = "73772"
SIZE_FLIPPED = "73773"
TOKENS = ['PHASE_DIRS_EXCL_OWN 6', 'NONZERO_PHASE_DIRS_LIVE 5', 'ZERO_PHASE_DIRS_LIVE 1', 'NONZERO_TOTAL_BYTES_DEPTH2 73772', 'NONZERO_TOTAL_BYTES_DU 73772', 'ALL_PHASE_DU_TOTAL 73772', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '73772', '73772-80019=-6247', '80019-73772=6247', '73772-6419364=-6345592', '6419364-73772=6345592', '6-4=2', '4-6=-2', '5-3=2', '3-5=-2', '1-1=0', '48703234048-48703946752=-712704', '48703946752-48703234048=712704', '48703234048-48692748288=10485760', '48692748288-48703234048=-10485760', '48703234048-48715964416=-12730368', '48715964416-48703234048=12730368', '73772-73772=0', '-6247', '6247', '-6345592', '6345592', '-712704', '712704', '10485760', '-10485760', '-12730368', '12730368', 'DF_FREE_LIVE 48703234048', 'DF_FREE_END 48703234048', '48703234048', '48703946752', '48692748288', '48715964416', '2024-02-29T09:57:41+02:00', '2026-12-12T14:37:26+02:00', '2026-12-11T14:37:26+02:00', '2026-12-12T14:36:47+02:00', '2026-12-12T14:37:23+02:00', '2026-12-12T14:36:22+02:00', '2026-12-12T14:37:06+02:00', '2026-12-12T14:37:02+02:00', '2026-12-12T14:36:40+02:00', '2026-12-12T14:36:56+02:00', '2026-12-11T20:10:06+02:00', '6419364', '2920', '8566', '49143', '8871', '4272', '32365', '111464', 'TRIO_ABSENT True', 'tmp/phase-fd10 ABSENT', 'tmp/phase-drivers2 ABSENT', 'tmp/phase-pack10 ABSENT', 'tmp/phase-ipa ABSENT', 'tmp/phase-muperfect ABSENT', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', '389', 'tmp/phase-flash-pit.txt', 'TMPIMAGE334-AUDIT.md', 'tmp/phase-status232', 'tmp/phase-release292', 'tmp/phase-hangsynth219', 'tmp/phase-health297', 'tmp/phase-assets314', 'tmp/phase-fuzzfix3', 'tmp/phase-push333', 'tmp/phase-tmpimage335', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-muperfect', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', 'MOOT']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 1,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 5,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 6,
    r"73772(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 6 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 1 STALE_CANDIDATE_COUNT 0 73772 TRIO_ABSENT True")
    return 0
if __name__ == "__main__":
    sys.exit(main())
