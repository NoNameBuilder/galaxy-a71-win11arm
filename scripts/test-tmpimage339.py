#!/usr/bin/env python3
"""TMPIMAGE339 harness: audit tokens + stockxbl present + trio absent.
Seed: flip size token 126486 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE339-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage339")
SIZE_TOKEN = "126486"
SIZE_FLIPPED = "126487"
TOKENS = ['PHASE_DIRS_EXCL_OWN 4', 'NONZERO_PHASE_DIRS_LIVE 2', 'ZERO_PHASE_DIRS_LIVE 2', 'NONZERO_TOTAL_BYTES_DEPTH2 126486', 'NONZERO_TOTAL_BYTES_DU 324538603', 'ALL_PHASE_DU_TOTAL 324538603', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '126486', '126486-28319=98167', '28319-126486=-98167', '324538603-28319=324510284', '28319-324538603=-324510284', '4-3=1', '3-4=-1', '2-2=0', '2-1=1', '1-2=-1', '48397656064-48574853120=-177197056', '48574853120-48397656064=177197056', '48408055808-48397656064=10399744', '48397656064-48408055808=-10399744', '48408055808-48574853120=-166797312', '48574853120-48408055808=166797312', '48408055808-48597262336=-189206528', '48597262336-48408055808=189206528', '126486-126486=0', '98167', '-98167', '324510284', '-324510284', '-177197056', '177197056', '10399744', '-10399744', '-166797312', '166797312', '-189206528', '189206528', 'DF_FREE_LIVE 48397656064', 'DF_FREE_END 48408055808', '48397656064', '48574853120', '48408055808', '48597262336', '2024-02-29T09:57:41+02:00', '2026-12-12T14:42:58+02:00', '2026-12-11T14:42:58+02:00', '2026-12-12T14:42:50+02:00', '2026-12-12T14:42:48+02:00', '2026-12-12T14:42:54+02:00', '2026-12-12T14:41:45+02:00', '2026-12-11T20:10:06+02:00', '28319', '324438835', '26718', '99768', '53160', '31844', '35217', 'TRIO_ABSENT True', 'tmp/phase-fd10 ABSENT', 'tmp/phase-drivers2 ABSENT', 'tmp/phase-pack10 ABSENT', 'tmp/phase-ipa ABSENT', 'tmp/phase-muperfect ABSENT', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', '389', 'tmp/phase-flash-pit.txt', 'TMPIMAGE338-AUDIT.md', 'tmp/phase-status233', 'tmp/phase-release295', 'tmp/phase-hangsynth221', 'tmp/phase-health299', 'tmp/phase-assets317', 'tmp/phase-fuzz4', 'tmp/phase-push334', 'tmp/phase-tmpimage339', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-muperfect', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', 'MOOT']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 2,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 2,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 4,
    r"126486(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 4 NONZERO_PHASE_DIRS_LIVE 2 ZERO_PHASE_DIRS_LIVE 2 STALE_CANDIDATE_COUNT 0 126486 TRIO_ABSENT True")
    return 0
if __name__ == "__main__":
    sys.exit(main())
