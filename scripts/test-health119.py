#!/usr/bin/env python3
"""HEALTH119 harness. Stdlib only, text tokens only.

default   validate HEALTH119-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (0): (none)"
NEEDLES = [
    "PASS: 9",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 4",
    "TOTAL: 13",
    "6ba012e9a1378bd96f3a83325801fcd8ab7e1f35",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD",
    "PASS remote-eq-HEAD remote=6ba012e9a1378bd96f3a83325801fcd8ab7e1f35 HEAD=6ba012e9a1378bd96f3a83325801fcd8ab7e1f35 COMMIT=6ba012e9a1378bd96f3a83325801fcd8ab7e1f35",
    "OVERALL PASS (0 fail)",
    "OVERALL PASS",
    "RESULT PASS",
    "RESULT PASS: 0 failure(s), 43 checks",
    "PASS hangsynth84: chain PASS-L5, D84-01 STOCKSESS16 SPEC-CURRENT f126b66, residuals/tree/obsolete confirmed",
    "PASS",
    "scripts/test-health118.py",
    "scripts/test-health117.py",
    "scripts/test-push186.py",
    "scripts/test-push187.py",
    "scripts/test-photorec15.py",
    "scripts/test-phoneready16.py",
    "scripts/test-hangsynth84.py",
    "scripts/test-release90.py",
    "scripts/test-assets108.py",
    "scripts/test-tmpimage109.py",
    "scripts/test-status93.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH118-AUDIT.md",
    "HEALTH117-AUDIT.md",
    "PUSH186-AUDIT.md",
    "PUSH187-AUDIT.md",
    "PHOTOREC15-AUDIT.md",
    "PHONEREADY16-AUDIT.md",
    "HANGSYNTH84-AUDIT.md",
    "acpi/HANGSYNTH84-AUDIT.md",
    "RELEASE90-AUDIT.md",
    "ASSETS108-AUDIT.md",
    "TMPIMAGE109-AUDIT.md",
    "STATUS93-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH119-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 9", "PASS: 10")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 9->10 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
