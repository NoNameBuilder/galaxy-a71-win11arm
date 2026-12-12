#!/usr/bin/env python3
"""TMPIMAGE326 harness: audit tokens + stockxbl present + trio absent.
Seed: flip size token 25199643 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE326-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage326")
SIZE_TOKEN = "25199643"
SIZE_FLIPPED = "25199644"
TOKENS = ['PHASE_DIRS_EXCL_OWN 4', 'NONZERO_PHASE_DIRS_LIVE 3', 'ZERO_PHASE_DIRS_LIVE 1', 'NONZERO_TOTAL_BYTES_DEPTH2 25199643', 'NONZERO_TOTAL_BYTES_DU 25256993', 'ALL_PHASE_DU_TOTAL 25256993', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '25199643', '25256993', '25199643-25226407=-26764', '25226407-25199643=26764', '25256993-25289901=-32908', '25289901-25256993=32908', '4-4=0', '3-3=0', '48759386112-48160034816=599351296', '48759386112-6454370304=42305015808', '48759414784-48759386112=28672', '25226407', '25289901', '-26764', '26764', '-32908', '32908', '48759386112', '48160034816', '48759414784', '6454370304', '599351296', '42305015808', '28672', 'DF_FREE_LIVE 48759386112', 'DF_FREE_END 48759414784', '2024-02-29T09:57:41+02:00', '2026-12-12T14:16:53+02:00', '2026-12-11T14:16:53+02:00', '2026-12-12T14:16:51+02:00', '2026-12-12T14:16:37+02:00', '2026-12-12T14:09:48+02:00', '2026-12-12T14:14:52+02:00', '2026-12-12T14:13:05+02:00', '2026-12-11T20:10:06+02:00', '2512', '25248324', '25190974', '6157', '57350', 'TRIO_ABSENT True', 'tmp/phase-fd10 ABSENT', 'tmp/phase-drivers2 ABSENT', 'tmp/phase-pack10 ABSENT', 'tmp/phase-ipa ABSENT', 'tmp/phase-muperfect ABSENT', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', '389', 'tmp/phase-flash-pit.txt', 'TMPIMAGE325-AUDIT.md', 'tmp/phase-status228', 'tmp/phase-release285', 'tmp/phase-hangsynth216', 'tmp/phase-health292', 'tmp/phase-assets306', 'tmp/phase-assets307', 'tmp/phase-fuzz2', 'tmp/phase-push328', 'tmp/phase-tmpimage326', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-muperfect', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', '65312', '32066', '18106', '29333', '3892', 'MOOT']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 1,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 3,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 4,
    r"25199643(?!\d)",
    r"25256993(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 4 NONZERO_PHASE_DIRS_LIVE 3 ZERO_PHASE_DIRS_LIVE 1 STALE_CANDIDATE_COUNT 0 25199643 TRIO_ABSENT True")
    return 0
if __name__ == "__main__":
    sys.exit(main())
