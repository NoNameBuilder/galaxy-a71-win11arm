#!/usr/bin/env python3
"""HEALTH66 harness. Stdlib only, text tokens only.

default   validate HEALTH66-AUDIT.md counts/HEAD/harness names.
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
    "21f52228c47fe68576884334584304d372cc4968",
    "67ce7cfc66987afd50232f12793205ddcb69a432",
    "ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "PASS remote-eq-HEAD remote=21f52228c47fe68576884334584304d372cc4968 HEAD=21f52228c47fe68576884334584304d372cc4968 COMMIT=ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618",
    "PASS remote-eq-HEAD remote=21f52228c47fe68576884334584304d372cc4968 HEAD=21f52228c47fe68576884334584304d372cc4968 COMMIT=21f52228c47fe68576884334584304d372cc4968",
    "RESULT PASS: 0 failure(s), 46 checks",
    "RESULT PASS 121/121",
    "PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356",
    "RESULT PASS: 0 failure(s), 43 checks",
    "OVERALL PASS (0 fail)",
    "scripts/test-health65.py",
    "scripts/test-health64.py",
    "scripts/test-push134.py",
    "scripts/test-push135.py",
    "scripts/test-pitgate3.py",
    "scripts/test-stocksess4.py",
    "scripts/test-hangsynth41.py",
    "scripts/test-release37.py",
    "scripts/test-assets47.py",
    "scripts/test-tmpimage38.py",
    "scripts/test-status46.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "scripts/test-outcome4.py",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "scripts/test-status47.py",
    "STATUS47-AUDIT.md",
    "scripts/test-release38.py",
    "RELEASE38-AUDIT.md",
    "scripts/test-hangsynth42.py",
    "acpi/HANGSYNTH42-AUDIT.md",
    "HANGSYNTH42-AUDIT.md",
    "scripts/test-assets48.py",
    "ASSETS48-AUDIT.md",
    "scripts/test-tmpimage39.py",
    "TMPIMAGE39-AUDIT.md",
    "scripts/test-devsess5.py",
    "DEVSESS5-AUDIT.md",
    "PUSH135-AUDIT.md",
    "PUSH134-AUDIT.md",
    "PITGATE3-AUDIT.md",
    "STOCKSESS4-AUDIT.md",
    "acpi/HANGSYNTH41-AUDIT.md",
    "HANGSYNTH41-AUDIT.md",
    "RELEASE37-AUDIT.md",
    "ASSETS47-AUDIT.md",
    "TMPIMAGE38-AUDIT.md",
    "STATUS46-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "STOCKREADY2-AUDIT.md",
    "HEALTH65-AUDIT.md",
    "HEALTH64-AUDIT.md",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH66-AUDIT.md"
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
