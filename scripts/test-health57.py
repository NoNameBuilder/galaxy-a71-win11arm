#!/usr/bin/env python3
"""HEALTH57 harness. Stdlib only, text tokens only.

default   validate HEALTH57-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (0): (none)"
NEEDLES = [
    "PASS: 10",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 3",
    "TOTAL: 13",
    "6623a28dc3429570888c9027a68548c1d25acddb",
    "7c05f151f2e9d278df7400ed230eb3ccae8faa78",
    "d588535fab70649c2aecb8de506a7b6cf8a80d44",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "RESULT passes=100 fails=0 scratch_absent=True",
    "PASS remote-eq-HEAD remote=7c05f151f2e9d278df7400ed230eb3ccae8faa78 HEAD=7c05f151f2e9d278df7400ed230eb3ccae8faa78 COMMIT=7c05f151f2e9d278df7400ed230eb3ccae8faa78",
    "scripts/test-health56.py",
    "scripts/test-health55.py",
    "scripts/test-push119.py",
    "scripts/test-push120.py",
    "scripts/test-phoneready2.py",
    "scripts/test-guide44.py",
    "scripts/test-phoneready3.py",
    "scripts/test-hangsynth34.py",
    "scripts/test-release30.py",
    "scripts/test-assets35.py",
    "scripts/test-tmpimage24.py",
    "scripts/test-status39.py",
    "scripts/test-safety1.py",
    "scripts/test-guide35.py",
    "scripts/test-outcome4.py",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "scripts/test-status40.py",
    "STATUS40-AUDIT.md",
    "scripts/test-release31.py",
    "RELEASE31-AUDIT.md",
    "scripts/test-hangsynth35.py",
    "HANGSYNTH35-AUDIT.md",
    "acpi/HANGSYNTH35-AUDIT.md",
    "scripts/test-assets36.py",
    "ASSETS36-AUDIT.md",
    "TMPIMAGE24-AUDIT.md",
    "PHONEREADY3-AUDIT.md",
    "PUSH120-AUDIT.md",
    "GUIDE44-AUDIT.md",
    "PHONE-READY.md",
    "PUSH119-AUDIT.md",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH57-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 10", "PASS: 9")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 10->9 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
