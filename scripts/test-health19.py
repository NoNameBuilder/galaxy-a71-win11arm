#!/usr/bin/env python3
"""HEALTH19 harness. Stdlib only, text tokens only.

default   validate HEALTH19-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 8",
    "FAIL-STATE: 2",
    "TRANSIENT: 0",
    "ENV: 0",
    "ABSENT: 3",
    "TOTAL: 13",
    "e0712727e63d37a92d0b02495f60bb5413ca32ac",
    "26d5306df357c7a059ed7aec70574463528b26c0",
    "ABSENT-SKIP",
    "FAIL harnesses (2): scripts/test-guide36.py, scripts/test-release10.py",
    "scripts/test-health18.py",
    "scripts/test-push83.py",
    "scripts/test-push84.py",
    "scripts/test-shafix38.py",
    "scripts/test-shafix39.py",
    "scripts/test-guide36.py",
    "scripts/test-status9.py",
    "scripts/test-status10.py",
    "scripts/test-hangsynth12.py",
    "scripts/test-release10.py",
    "scripts/test-assets7.py",
    "scripts/test-fd12build.py",
    "scripts/test-safety1.py",
]
# FAIL harnesses in HEALTH19-AUDIT.md; each must be named in audit.
FAIL_HARNESSES = [
    "scripts/test-guide36.py",
    "scripts/test-release10.py",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    for n in FAIL_HARNESSES:
        if n not in text:
            fails.append(f"missing FAIL harness name: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH19-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    for n in FAIL_HARNESSES:
        print(("ok  " if n in text else "FAIL") + f" fail-harness {n[:80]}")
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
