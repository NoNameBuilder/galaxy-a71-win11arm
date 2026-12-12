#!/usr/bin/env python3
"""HEALTH67 harness. Stdlib only, text tokens only.

default   validate HEALTH67-AUDIT.md counts/HEAD/harness names.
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
    "ABSENT: 0",
    "TOTAL: 12",
    "c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d",
    "d49afff77607e5071d812178de04157ae1e52f20",
    "21f52228c47fe68576884334584304d372cc4968",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "PASS remote-eq-HEAD remote=c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d HEAD=c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d COMMIT=21f52228c47fe68576884334584304d372cc4968",
    "PASS remote-eq-HEAD remote=c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d HEAD=c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d COMMIT=c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d",
    "RESULT PASS: 0 failure(s), 53 checks",
    "RESULT PASS: 0 failure(s), 46 checks",
    "RESULT PASS 132/132",
    "PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356",
    "RESULT PASS: 0 failure(s), 43 checks",
    "OVERALL PASS (0 fail)",
    "scripts/test-health66.py",
    "scripts/test-health65.py",
    "scripts/test-push135.py",
    "scripts/test-push136.py",
    "scripts/test-devsess5.py",
    "scripts/test-pitgate3.py",
    "scripts/test-hangsynth41.py",
    "scripts/test-release37.py",
    "scripts/test-assets48.py",
    "scripts/test-tmpimage39.py",
    "scripts/test-status47.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "scripts/test-status48.py",
    "STATUS48-AUDIT.md",
    "scripts/test-release38.py",
    "RELEASE38-AUDIT.md",
    "scripts/test-hangsynth42.py",
    "acpi/HANGSYNTH42-AUDIT.md",
    "HANGSYNTH42-AUDIT.md",
    "scripts/test-assets49.py",
    "ASSETS49-AUDIT.md",
    "scripts/test-tmpimage40.py",
    "TMPIMAGE40-AUDIT.md",
    "scripts/test-outcomerc1.py",
    "OUTCOMERC1-AUDIT.md",
    "PUSH136-AUDIT.md",
    "PUSH135-AUDIT.md",
    "DEVSESS5-AUDIT.md",
    "PITGATE3-AUDIT.md",
    "acpi/HANGSYNTH41-AUDIT.md",
    "HANGSYNTH41-AUDIT.md",
    "RELEASE37-AUDIT.md",
    "ASSETS48-AUDIT.md",
    "TMPIMAGE39-AUDIT.md",
    "STATUS47-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "STOCKREADY2-AUDIT.md",
    "HEALTH66-AUDIT.md",
    "HEALTH65-AUDIT.md",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH67-AUDIT.md"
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
