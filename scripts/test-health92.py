#!/usr/bin/env python3
"""HEALTH92 harness. Stdlib only, text tokens only.

default   validate HEALTH92-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (1): scripts/test-hangsynth64.py"
NEEDLES = [
    "PASS: 5",
    "FAIL-STATE: 1",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 7",
    "TOTAL: 13",
    "e2f0f378e48cb02227fdeff5a667e41b9a825358",
    "091054c9523f6d7ae5a0162f50cc8c838f351d98",
    "36cbb9636f2256aaafe85f37249f2a323549e95e",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=e2f0f378e48cb02227fdeff5a667e41b9a825358 HEAD=e2f0f378e48cb02227fdeff5a667e41b9a825358 COMMIT=091054c9523f6d7ae5a0162f50cc8c838f351d98",
    "OVERALL PASS (0 fail)",
    "RESULT PASS 154/154",
    "RESULT FAIL: 1",
    "FAIL  live: DEVSESS11 folded tokens live (D64-01)",
    "PASS",
    "scripts/test-health91.py",
    "scripts/test-health90.py",
    "scripts/test-push165.py",
    "scripts/test-push166.py",
    "scripts/test-phoneready11.py",
    "scripts/test-shafix59.py",
    "scripts/test-shafix60.py",
    "scripts/test-hangsynth64.py",
    "scripts/test-release64.py",
    "scripts/test-assets80.py",
    "scripts/test-tmpimage76.py",
    "scripts/test-status73.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "STATUS73-AUDIT.md",
    "RELEASE64-AUDIT.md",
    "HANGSYNTH64-AUDIT.md",
    "acpi/HANGSYNTH64-AUDIT.md",
    "ASSETS80-AUDIT.md",
    "TMPIMAGE76-AUDIT.md",
    "PHONEREADY11-AUDIT.md",
    "PUSH166-AUDIT.md",
    "PUSH165-AUDIT.md",
    "SHAFIX59-AUDIT.md",
    "SHAFIX60-AUDIT.md",
    "HEALTH91-AUDIT.md",
    "HEALTH90-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH92-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 5", "PASS: 4")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 5->4 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
