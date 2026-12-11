#!/usr/bin/env python3
"""TMPIMAGE4 harness: audit tokens + TMPRM2 targets absent asserts.
Seed: flip zero-count token in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE4-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage4")
TOKENS = [
    "ZERO_PHASE_DIRS_LIVE 23",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "NONZERO_TOTAL_BYTES 7622662",
    "NONZERO_EXCL_TODAY_ACTIVE 4",
    "STOCKXBL_PRESENT True",
    "TMPRM3_AUDIT_EXISTS True",
    "TMPRM2_TARGETS_ABSENT 3",
    "tmp/phase-sectouch",
    "tmp/phase-fvsize",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-prodimg2",
    "tmp/phase-vendrv",
    "tmp/phase-fd9",
    "tmp/stockxbl",
    "REPORT ONLY",
]
ABSENT = ["phase-prodimg2", "phase-vendrv", "phase-fd9"]

def check(path):
    text = open(path, encoding="utf-8", errors="replace").read()
    fails = [t for t in TOKENS if t not in text]
    if not re.search(r"ZERO_PHASE_DIRS_LIVE 23(?!\d)", text):
        fails.append("ZERO_PHASE_DIRS_LIVE 23")
    return list(dict.fromkeys(fails))

def live_fails():
    fails = []
    for n in ABSENT:
        if os.path.exists(os.path.join(ROOT, "tmp", n)):
            fails.append(f"TMPRM2 target present tmp/{n}")
    if not os.path.isdir(os.path.join(ROOT, "tmp", "stockxbl")):
        fails.append("tmp/stockxbl missing")
    return fails

def main():
    if "--seed" in sys.argv:
        os.makedirs(SCRATCH, exist_ok=True)
        seed = os.path.join(SCRATCH, "seed-audit.md")
        text = open(AUDIT, encoding="utf-8").read().replace(
            "ZERO_PHASE_DIRS_LIVE 23", "ZERO_PHASE_DIRS_LIVE 999")
        open(seed, "w", encoding="utf-8").write(text)
        fails = check(seed)
        os.remove(seed)
        try:
            os.rmdir(SCRATCH)
        except OSError:
            pass
        if fails:
            print(f"SEED_EXPECTED_FAIL fails={fails}")
            return 1
        print("SEED_UNEXPECTED_PASS")
        return 0
    fails = check(AUDIT) + live_fails()
    if fails:
        print(f"FAIL fails={fails}")
        return 1
    print("PASS ZERO_PHASE_DIRS_LIVE 23 NONZERO_PHASE_DIRS_LIVE 6 "
          "NONZERO_TOTAL_BYTES 7622662 TMPRM2_TARGETS_ABSENT 3")
    return 0

if __name__ == "__main__":
    sys.exit(main())
