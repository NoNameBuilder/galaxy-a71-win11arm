#!/usr/bin/env python3
"""HEALTH58 harness. Stdlib only, text tokens only.

default   validate HEALTH58-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (0): (none)"
NEEDLES = [
    "PASS: 8",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 5",
    "TOTAL: 13",
    "7c05f151f2e9d278df7400ed230eb3ccae8faa78",
    "d588535fab70649c2aecb8de506a7b6cf8a80d44",
    "7e0be3d9ba2eb95cd1dd5998d82441c3dded0982",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "RESULT passes=77 fails=0 scratch_absent=True",
    "PASS remote-eq-HEAD remote=d588535fab70649c2aecb8de506a7b6cf8a80d44 HEAD=d588535fab70649c2aecb8de506a7b6cf8a80d44 COMMIT=d588535fab70649c2aecb8de506a7b6cf8a80d44",
    "scripts/test-health57.py",
    "scripts/test-health56.py",
    "scripts/test-push120.py",
    "scripts/test-push121.py",
    "scripts/test-phoneready3.py",
    "scripts/test-hangsynth35.py",
    "scripts/test-release31.py",
    "scripts/test-assets36.py",
    "scripts/test-tmpimage25.py",
    "scripts/test-status40.py",
    "scripts/test-guide44.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready.py",
    "scripts/test-guide35.py",
    "scripts/test-outcome4.py",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "STATUS40-AUDIT.md",
    "RELEASE31-AUDIT.md",
    "HANGSYNTH35-AUDIT.md",
    "acpi/HANGSYNTH35-AUDIT.md",
    "ASSETS36-AUDIT.md",
    "TMPIMAGE25-AUDIT.md",
    "PUSH121-AUDIT.md",
    "PUSH120-AUDIT.md",
    "scripts/test-devsess3.py",
    "DEVSESS3-AUDIT.md",
    "GUIDE44-AUDIT.md",
    "PHONE-READY.md",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH58-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 8", "PASS: 7")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 8->7 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
