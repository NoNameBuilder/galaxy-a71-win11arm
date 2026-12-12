#!/usr/bin/env python3
"""TMPIMAGE333 harness: audit tokens + stockxbl present + trio absent.
Seed: flip size token 54097 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE333-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage333")
SIZE_TOKEN = "54097"
SIZE_FLIPPED = "54098"
TOKENS = ['PHASE_DIRS_EXCL_OWN 3', 'NONZERO_PHASE_DIRS_LIVE 1', 'ZERO_PHASE_DIRS_LIVE 2', 'NONZERO_TOTAL_BYTES_DEPTH2 54097', 'NONZERO_TOTAL_BYTES_DU 6403210', 'ALL_PHASE_DU_TOTAL 6403210', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '54097', '54097-70506=-16409', '70506-54097=16409', '6403210-6420126=-16916', '6420126-6403210=16916', '3-5=-2', '5-3=2', '1-4=-3', '4-1=3', '2-1=1', '1-2=-1', '48715964416-48794836992=-78872576', '48794836992-48715964416=78872576', '48731131904-48715964416=15167488', '48715964416-48731131904=-15167488', '48731131904-48794607616=-63475712', '48794607616-48731131904=63475712', '48731131904-48833155072=-102023168', '6403210-54097=6349113', '54097-6403210=-6349113', '-16409', '16409', '-16916', '16916', '-78872576', '78872576', '15167488', '-15167488', '-63475712', '63475712', '-102023168', '6349113', '-6349113', 'DF_FREE_LIVE 48715964416', 'DF_FREE_END 48731131904', '48715964416', '48794836992', '48731131904', '48794607616', '48833155072', '2024-02-29T09:57:41+02:00', '2026-12-12T14:34:29+02:00', '2026-12-11T14:34:29+02:00', '2026-12-12T14:34:20+02:00', '2026-12-12T14:32:56+02:00', '2026-12-12T14:32:14+02:00', '2026-12-11T20:10:06+02:00', '6403210', '52919', '32361', '104473', '20892', '31366', 'TRIO_ABSENT True', 'tmp/phase-fd10 ABSENT', 'tmp/phase-drivers2 ABSENT', 'tmp/phase-pack10 ABSENT', 'tmp/phase-ipa ABSENT', 'tmp/phase-muperfect ABSENT', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', '389', 'tmp/phase-flash-pit.txt', 'TMPIMAGE332-AUDIT.md', 'tmp/phase-status231', 'tmp/phase-release291', 'tmp/phase-hangsynth218', 'tmp/phase-health296', 'tmp/phase-assets312', 'tmp/phase-fuzz3', 'tmp/phase-push332', 'tmp/phase-tmpimage333', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-muperfect', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', 'MOOT']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 2,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 1,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 3,
    r"54097(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 3 NONZERO_PHASE_DIRS_LIVE 1 ZERO_PHASE_DIRS_LIVE 2 STALE_CANDIDATE_COUNT 0 54097 TRIO_ABSENT True")
    return 0
if __name__ == "__main__":
    sys.exit(main())
