#!/usr/bin/env python3
"""HEALTH90 harness. Stdlib only, text tokens only.

default   validate HEALTH90-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (0): (none)"
NEEDLES = [
    "PASS: 11",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 2",
    "TOTAL: 13",
    "cc38b5bb577b829aeac3ee33512d49beff0aa393",
    "9c3d5ffa410b84f2a90885fe2502bff4c666758b",
    "d8f87e528cec20dd158bd5cbac672e2c0bd57567",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=9c3d5ffa410b84f2a90885fe2502bff4c666758b HEAD=9c3d5ffa410b84f2a90885fe2502bff4c666758b COMMIT=cc38b5bb577b829aeac3ee33512d49beff0aa393",
    "PASS remote-eq-HEAD remote=9c3d5ffa410b84f2a90885fe2502bff4c666758b HEAD=9c3d5ffa410b84f2a90885fe2502bff4c666758b COMMIT=9c3d5ffa410b84f2a90885fe2502bff4c666758b",
    "OVERALL PASS (0 fail)",
    "RESULT PASS",
    "RESULT PASS 170/170",
    "PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS",
    "scripts/test-health89.py",
    "scripts/test-health88.py",
    "scripts/test-push162.py",
    "scripts/test-push163.py",
    "scripts/test-hangrc1.py",
    "scripts/test-shafix58.py",
    "scripts/test-hangsynth60.py",
    "scripts/test-hangsynth62.py",
    "scripts/test-release62.py",
    "scripts/test-assets78.py",
    "scripts/test-tmpimage73.py",
    "scripts/test-status71.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "scripts/test-status71.py",
    "STATUS71-AUDIT.md",
    "scripts/test-release62.py",
    "RELEASE62-AUDIT.md",
    "scripts/test-hangsynth62.py",
    "HANGSYNTH62-AUDIT.md",
    "acpi/HANGSYNTH62-AUDIT.md",
    "scripts/test-assets78.py",
    "ASSETS78-AUDIT.md",
    "ASSETS77-AUDIT.md",
    "scripts/test-tmpimage73.py",
    "TMPIMAGE73-AUDIT.md",
    "scripts/test-pitgate9.py",
    "PITGATE9-AUDIT.md",
    "scripts/test-push163.py",
    "PUSH163-AUDIT.md",
    "scripts/test-push162.py",
    "PUSH162-AUDIT.md",
    "scripts/test-hangrc1.py",
    "HANGRC1-AUDIT.md",
    "scripts/test-shafix58.py",
    "SHAFIX58-AUDIT.md",
    "scripts/test-hangsynth60.py",
    "HANGSYNTH60-AUDIT.md",
    "acpi/HANGSYNTH60-AUDIT.md",
    "scripts/test-health89.py",
    "HEALTH89-AUDIT.md",
    "scripts/test-health88.py",
    "HEALTH88-AUDIT.md",
    "scripts/test-stockready2.py",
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
    path = Path(arg) if arg else ROOT / "HEALTH90-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 11", "PASS: 10")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 11->10 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
