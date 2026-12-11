#!/usr/bin/env python3
"""TMPIMAGE3 harness: audit tokens (6 count + each unknown dirname).
Seed: flip count token in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE3-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage3")
TOKENS = [
    "UNKNOWN_NONZERO_COUNT 6",
    "OWNER_FOUND_STALE_COUNT 2",
    "OWNER_FOUND_ACTIVE_COUNT 2",
    "STILL_UNKNOWN_COUNT 2",
    "ZERO_PHASE_DIRS_LIVE 22",
    "TMPRM2_AUDIT_ABSENT",
    "tmp/phase-pack10",
    "tmp/phase-fd10",
    "tmp/phase-sectouch",
    "tmp/phase-ipa",
    "tmp/phase-fvsize",
    "tmp/phase-drivers2",
    "REPORT ONLY",
]

def check(path):
    text = open(path, encoding="utf-8", errors="replace").read()
    fails = [t for t in TOKENS if t not in text]
    if not re.search(r"UNKNOWN_NONZERO_COUNT 6(?!\d)", text):
        fails.append("UNKNOWN_NONZERO_COUNT 6")
    return fails

def main():
    if "--seed" in sys.argv:
        os.makedirs(SCRATCH, exist_ok=True)
        seed = os.path.join(SCRATCH, "seed-audit.md")
        text = open(AUDIT, encoding="utf-8").read().replace(
            "UNKNOWN_NONZERO_COUNT 6", "UNKNOWN_NONZERO_COUNT 999")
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
    fails = check(AUDIT)
    if fails:
        print(f"FAIL fails={fails}")
        return 1
    print("PASS UNKNOWN_NONZERO_COUNT 6 OWNER_FOUND_STALE_COUNT 2 "
          "OWNER_FOUND_ACTIVE_COUNT 2 STILL_UNKNOWN_COUNT 2 "
          "ZERO_PHASE_DIRS_LIVE 22")
    return 0

if __name__ == "__main__":
    sys.exit(main())
