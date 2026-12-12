#!/usr/bin/env python3
"""TMPIMAGE327 harness: audit tokens + stockxbl present + trio absent.
Seed: flip size token 2756 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE327-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage327")
SIZE_TOKEN = "2756"
SIZE_FLIPPED = "2757"
TOKENS = ['PHASE_DIRS_EXCL_OWN 4', 'NONZERO_PHASE_DIRS_LIVE 1', 'ZERO_PHASE_DIRS_LIVE 3', 'NONZERO_TOTAL_BYTES_DEPTH2 2756', 'NONZERO_TOTAL_BYTES_DU 2756', 'ALL_PHASE_DU_TOTAL 2756', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '2756', '2756-25199643=-25196887', '25199643-2756=25196887', '2756-25256993=-25254237', '25256993-2756=25254237', '4-4=0', '1-3=-2', '3-1=2', '48691466240-48759386112=-67919872', '48759386112-48691466240=67919872', '48691466240-48691466240=0', '48691466240-6454370304=42237095936', '25199643', '25256993', '-25196887', '25196887', '-25254237', '25254237', '48691466240', '48759386112', '6454370304', '-67919872', '67919872', '42237095936', 'DF_FREE_LIVE 48691466240', 'DF_FREE_END 48691466240', '2024-02-29T09:57:41+02:00', '2026-12-12T14:20:01+02:00', '2026-12-11T14:20:01+02:00', '2026-12-12T14:19:47+02:00', '2026-12-12T14:19:28+02:00', '2026-12-12T14:19:24+02:00', '2026-12-12T14:19:01+02:00', '2026-12-11T20:10:06+02:00', 'TRIO_ABSENT True', 'tmp/phase-fd10 ABSENT', 'tmp/phase-drivers2 ABSENT', 'tmp/phase-pack10 ABSENT', 'tmp/phase-ipa ABSENT', 'tmp/phase-muperfect ABSENT', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', '389', 'tmp/phase-flash-pit.txt', 'TMPIMAGE326-AUDIT.md', 'tmp/phase-status228', 'tmp/phase-release287', 'tmp/phase-hangsynth216', 'tmp/phase-health293', 'tmp/phase-assets308', 'tmp/phase-fuzzfix2', 'tmp/phase-push329', 'tmp/phase-tmpimage327', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-muperfect', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', '65312', '32467', '18225', 'MOOT']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 3,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 1,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 4,
    r"2756(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 4 NONZERO_PHASE_DIRS_LIVE 1 ZERO_PHASE_DIRS_LIVE 3 STALE_CANDIDATE_COUNT 0 2756 TRIO_ABSENT True")
    return 0
if __name__ == "__main__":
    sys.exit(main())
