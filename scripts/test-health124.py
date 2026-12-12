#!/usr/bin/env python3
"""HEALTH124 harness. Stdlib only, text tokens only.

default   validate HEALTH124-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (1): scripts/test-release94.py"
NEEDLES = [
    "PASS: 8",
    "FAIL-STATE: 1",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 4",
    "TOTAL: 13",
    "bab4323c622dc8e8413d3308c8aab2bbf9b2e344",
    "734e6ab1271e2e0bb0a49171027612666fdbaa8d",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD",
    "PASS remote-eq-HEAD remote=bab4323c622dc8e8413d3308c8aab2bbf9b2e344 HEAD=bab4323c622dc8e8413d3308c8aab2bbf9b2e344 COMMIT=bab4323c622dc8e8413d3308c8aab2bbf9b2e344",
    "OVERALL PASS (0 fail)",
    "OVERALL PASS",
    "RESULT PASS",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS: 0 failure(s), 66 checks",
    "RESULT PASS 267/267",
    "RESULT passes=79 fails=0 scratch_absent=True",
    "RESULT FAIL: 2 checks failed",
    "FAIL  token 'RELEASE90' present",
    "FAIL  token 'STOCKSESS16' present",
    "PASS",
    "scripts/test-health123.py",
    "scripts/test-health122.py",
    "scripts/test-push188.py",
    "scripts/test-push189.py",
    "scripts/test-photorec16.py",
    "scripts/test-devsess18.py",
    "scripts/test-hangsynth88.py",
    "scripts/test-release94.py",
    "scripts/test-assets111.py",
    "scripts/test-tmpimage114.py",
    "scripts/test-status97.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH123-AUDIT.md",
    "HEALTH122-AUDIT.md",
    "PUSH188-AUDIT.md",
    "PUSH189-AUDIT.md",
    "PHOTOREC16-AUDIT.md",
    "DEVSESS18-AUDIT.md",
    "HANGSYNTH88-AUDIT.md",
    "acpi/HANGSYNTH88-AUDIT.md",
    "RELEASE94-AUDIT.md",
    "ASSETS111-AUDIT.md",
    "TMPIMAGE114-AUDIT.md",
    "STATUS97-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "STOCKREADY2-AUDIT.md",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH124-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 8", "PASS: 9")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 8->9 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
