#!/usr/bin/env python3
"""TMPIMAGE325 harness: audit tokens + stockxbl present + trio absent.
Seed: flip size token 25226407 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE325-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage325")
SIZE_TOKEN = "25226407"
SIZE_FLIPPED = "25226408"
TOKENS = ['PHASE_DIRS_EXCL_OWN 4', 'NONZERO_PHASE_DIRS_LIVE 3', 'ZERO_PHASE_DIRS_LIVE 1', 'NONZERO_TOTAL_BYTES_DEPTH2 25226407', 'NONZERO_TOTAL_BYTES_DU 25289901', 'ALL_PHASE_DU_TOTAL 25289901', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '25226407', '25289901', '25226407-16807377=8419030', '16807377-25226407=-8419030', '25289901-16835312=8454589', '16835312-25289901=-8454589', '4-4=0', '3-2=1', '48160034816-48433418240=-273383424', '48160034816-6454370304=41705664512', '48160018432-48160034816=-16384', '16807377', '8419030', '-8419030', '8454589', '-8454589', '48160034816', '48433418240', '48160018432', '6454370304', '-273383424', '41705664512', '-16384', 'DF_FREE_LIVE 48160034816', 'DF_FREE_END 48160018432', '2024-02-29T09:57:41+02:00', '2026-12-12T14:15:01+02:00', '2026-12-11T14:15:01+02:00', '2026-12-12T14:14:19+02:00', '2026-12-12T14:14:53+02:00', '2026-12-12T14:09:48+02:00', '2026-12-12T14:14:52+02:00', '2026-12-12T14:13:05+02:00', '2026-12-11T20:10:06+02:00', '23294', '25260450', '25196956', '6157', '63494', 'TRIO_ABSENT True', 'tmp/phase-fd10 ABSENT', 'tmp/phase-drivers2 ABSENT', 'tmp/phase-pack10 ABSENT', 'tmp/phase-ipa ABSENT', 'tmp/phase-muperfect ABSENT', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', '389', 'tmp/phase-flash-pit.txt', 'TMPIMAGE324-AUDIT.md', 'tmp/phase-status228', 'tmp/phase-release285', 'tmp/phase-hangsynth215', 'tmp/phase-health292', 'tmp/phase-assets306', 'tmp/phase-fuzz2', 'tmp/phase-push327', 'tmp/phase-tmpimage325', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-muperfect', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', '65312', '79766', '29333', '4810', 'MOOT']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 1,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 3,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 4,
    r"25226407(?!\d)",
    r"25289901(?!\d)",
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
        # ponytail: leave scratch for census cleanup; harness seed self-clean of file only if dir empty handled by caller post-cleanup
        if fails:
            print(f"SEED_EXPECTED_FAIL fails={fails}")
            return 1
        print("SEED_UNEXPECTED_PASS")
        return 0
    fails = check(AUDIT) + live_fails()
    if fails:
        print(f"FAIL fails={fails}")
        return 1
    print("PASS PHASE_DIRS_EXCL_OWN 4 NONZERO_PHASE_DIRS_LIVE 3 ZERO_PHASE_DIRS_LIVE 1 STALE_CANDIDATE_COUNT 0 25226407 TRIO_ABSENT True")
    return 0
if __name__ == "__main__":
    sys.exit(main())
