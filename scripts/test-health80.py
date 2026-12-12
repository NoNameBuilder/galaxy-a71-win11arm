#!/usr/bin/env python3
"""HEALTH80 harness. Stdlib only, text tokens only.

default   validate HEALTH80-AUDIT.md counts/HEAD/harness names.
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
    "5697ab052c771dddb8291590d781476292344283",
    "3188f0d043262e27b0ffe9d49d43cc076e34fbf2",
    "f729b9ca40d202533dd0dbd9f7f6de445833b8fd",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=5697ab052c771dddb8291590d781476292344283 HEAD=5697ab052c771dddb8291590d781476292344283 COMMIT=f729b9ca40d202533dd0dbd9f7f6de445833b8fd",
    "PASS remote-eq-HEAD remote=5697ab052c771dddb8291590d781476292344283 HEAD=5697ab052c771dddb8291590d781476292344283 COMMIT=5697ab052c771dddb8291590d781476292344283",
    "RESULT PASS 141/141",
    "RESULT PASS: 0 failure(s), 53 checks",
    "RESULT PASS",
    "PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356",
    "OVERALL PASS (0 fail)",
    "OVERALL PASS",
    "scripts/test-health79.py",
    "scripts/test-health78.py",
    "scripts/test-push148.py",
    "scripts/test-push149.py",
    "scripts/test-push150.py",
    "scripts/test-outcomerc3.py",
    "scripts/test-devsess8.py",
    "scripts/test-hangsynth52.py",
    "scripts/test-release52.py",
    "scripts/test-assets65.py",
    "scripts/test-tmpimage58.py",
    "scripts/test-status60.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "PUSH150-AUDIT.md",
    "scripts/test-outcomerc3.py",
    "OUTCOMERC3-AUDIT.md",
    "OUTCOME3-AUDIT.md",
    "scripts/test-devsess8.py",
    "DEVSESS8-AUDIT.md",
    "scripts/test-hangsynth52.py",
    "HANGSYNTH52-AUDIT.md",
    "acpi/HANGSYNTH52-AUDIT.md",
    "scripts/test-release52.py",
    "RELEASE52-AUDIT.md",
    "scripts/test-assets65.py",
    "ASSETS65-AUDIT.md",
    "scripts/test-tmpimage58.py",
    "TMPIMAGE58-AUDIT.md",
    "scripts/test-status60.py",
    "STATUS60-AUDIT.md",
    "scripts/test-push149.py",
    "PUSH149-AUDIT.md",
    "scripts/test-push148.py",
    "PUSH148-AUDIT.md",
    "scripts/test-stockready2.py",
    "STOCKREADY2-AUDIT.md",
    "HEALTH79-AUDIT.md",
    "HEALTH78-AUDIT.md",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH80-AUDIT.md"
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
