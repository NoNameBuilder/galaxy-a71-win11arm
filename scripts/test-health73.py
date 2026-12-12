#!/usr/bin/env python3
"""HEALTH73 harness. Stdlib only, text tokens only.

default   validate HEALTH73-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (0): (none)"
NEEDLES = [
    "PASS: 12",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 1",
    "TOTAL: 13",
    "8544b4bd45734b124bad122a0ddce7279c72b3f9",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=8544b4bd45734b124bad122a0ddce7279c72b3f9 HEAD=8544b4bd45734b124bad122a0ddce7279c72b3f9 COMMIT=e3180cbcbdeb660c7423fb1886c77937876f5751",
    "RESULT PASS 129/129",
    "RESULT PASS: 0 failure(s), 49 checks",
    "RESULT PASS: 0 failure(s), 48 checks",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS 159/159",
    "PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356",
    "OVERALL PASS",
    "scripts/test-health72.py",
    "scripts/test-health71.py",
    "scripts/test-push140.py",
    "scripts/test-push141.py",
    "scripts/test-devsess6.py",
    "scripts/test-pitgate4.py",
    "scripts/test-hangsynth45.py",
    "scripts/test-release43.py",
    "scripts/test-assets55.py",
    "scripts/test-tmpimage47.py",
    "scripts/test-status53.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "STATUS53-AUDIT.md",
    "scripts/test-release44.py",
    "RELEASE44-AUDIT.md",
    "scripts/test-release43.py",
    "RELEASE43-AUDIT.md",
    "scripts/test-hangsynth46.py",
    "HANGSYNTH46-AUDIT.md",
    "acpi/HANGSYNTH46-AUDIT.md",
    "scripts/test-assets55.py",
    "ASSETS55-AUDIT.md",
    "scripts/test-tmpimage48.py",
    "TMPIMAGE48-AUDIT.md",
    "scripts/test-devsess6.py",
    "DEVSESS6-AUDIT.md",
    "PUSH141-AUDIT.md",
    "PUSH140-AUDIT.md",
    "PITGATE4-AUDIT.md",
    "HANGSYNTH45-AUDIT.md",
    "acpi/HANGSYNTH45-AUDIT.md",
    "TMPIMAGE47-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "STOCKREADY2-AUDIT.md",
    "HEALTH72-AUDIT.md",
    "HEALTH71-AUDIT.md",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH73-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 12", "PASS: 11")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 12->11 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
