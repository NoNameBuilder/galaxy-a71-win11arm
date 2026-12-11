#!/usr/bin/env python3
"""TMPIMAGE2 harness: audit tokens + live phase-image-absent / stockxbl.
Seed: flip nonzero count token in a tmp copy -> FAIL rc1 expected."""
import os, re, sys, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE2-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage2")
TOKENS = [
    "NONZERO_PHASE_DIRS_EXCL_SELF 9",
    "NONZERO_TOTAL_B_EXCL_SELF 8042056",
    "STALE_CANDIDATE_COUNT 3",
    "UNKNOWN_NONZERO_COUNT 6",
    "ZERO_PHASE_DIRS 22",
    "PHASE_IMAGE_ABSENT",
    "tmp/phase-prodimg2 | 161718",
    "tmp/phase-vendrv | 77821",
    "tmp/phase-fd9 | 15792",
    "NEVER",
]

def check(path):
    text = open(path, encoding="utf-8", errors="replace").read()
    fails = [t for t in TOKENS if t not in text]
    if not re.search(r"NONZERO_PHASE_DIRS_EXCL_SELF 9(?!\d)", text):
        fails.append("NONZERO_PHASE_DIRS_EXCL_SELF 9")
    if os.path.exists(os.path.join(ROOT, "tmp", "phase-image")):
        fails.append("LIVE:phase-image-present")
    if not os.path.isdir(os.path.join(ROOT, "tmp", "stockxbl")):
        fails.append("LIVE:stockxbl-missing")
    return fails

def main():
    if "--seed" in sys.argv:
        os.makedirs(SCRATCH, exist_ok=True)
        seed = os.path.join(SCRATCH, "seed-audit.md")
        text = open(AUDIT, encoding="utf-8").read().replace(
            "NONZERO_PHASE_DIRS_EXCL_SELF 9", "NONZERO_PHASE_DIRS_EXCL_SELF 999")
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
    print("PASS NONZERO_PHASE_DIRS_EXCL_SELF 9 NONZERO_TOTAL_B_EXCL_SELF 8042056 "
          "STALE_CANDIDATE_COUNT 3 UNKNOWN_NONZERO_COUNT 6 ZERO_PHASE_DIRS 22 "
          "PHASE_IMAGE_ABSENT_OK STOCKXBL_OK")
    return 0

if __name__ == "__main__":
    sys.exit(main())
