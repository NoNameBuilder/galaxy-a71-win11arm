#!/usr/bin/env python3
"""HEALTH141 harness. Stdlib only, text tokens only.

default   validate HEALTH141-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (1): scripts/test-release113.py"
NEEDLES = [
    "PASS: 7",
    "FAIL-STATE: 1",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 4",
    "TOTAL: 13",
    "ae81de85c30e2a5265484745f43c100df4dfb82a",
    "4481fe66e71a1f7cd4d0548ef80120da930c76ce",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "FAIL-STATE harnesses (1): scripts/test-release113.py",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (4): scripts/test-push205.py, scripts/test-hangsynth105.py, scripts/test-assets134.py, scripts/test-tmpimage137.py",
    "PASS10/ABSENT2",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=ae81de85c30e2a5265484745f43c100df4dfb82a HEAD=ae81de85c30e2a5265484745f43c100df4dfb82a COMMIT=ae81de85c30e2a5265484745f43c100df4dfb82a",
    "OVERALL PASS (0 fail)",
    "RESULT FAIL: 5 checks failed",
    "FAIL  token 'STALE: 0' present",
    "FAIL  token '3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb' present",
    "FAIL  token 'tmp/phase-release112/' present",
    "FAIL  token 'test-release112' present",
    "FAIL  token 'RELEASE111' present",
    "RESULT PASS",
    "RESULT PASS: 0 failure(s), 43 checks",
    "ABSENT-SKIP scripts/test-push205.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth105.py absent at turn",
    "ABSENT-SKIP scripts/test-assets134.py absent at turn",
    "ABSENT-SKIP scripts/test-tmpimage137.py absent at turn",
    "seed: flipped count PASS: 7->5 rejected",
    "PASS",
    "scripts/test-health140.py",
    "scripts/test-health139.py",
    "scripts/test-push204.py",
    "scripts/test-push205.py",
    "scripts/test-stockready23.py",
    "scripts/test-stocksess23.py",
    "scripts/test-hangsynth105.py",
    "scripts/test-release113.py",
    "scripts/test-assets134.py",
    "scripts/test-tmpimage137.py",
    "scripts/test-status112.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH140-AUDIT.md",
    "HEALTH139-AUDIT.md",
    "PUSH204-AUDIT.md",
    "PUSH205-AUDIT.md",
    "STOCKREADY23-AUDIT.md",
    "STOCKSESS23-AUDIT.md",
    "HANGSYNTH105-AUDIT.md",
    "acpi/HANGSYNTH105-AUDIT.md",
    "RELEASE113-AUDIT.md",
    "ASSETS134-AUDIT.md",
    "TMPIMAGE137-AUDIT.md",
    "STATUS112-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH141-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 7", "PASS: 5")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 7->5 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
