#!/usr/bin/env python3
"""HEALTH105 harness. Stdlib only, text tokens only.

default   validate HEALTH105-AUDIT.md counts/HEAD/harness names.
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
    "ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a",
    "32c1a8d8a76c0588da8f17704df887df88386cb4",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a HEAD=ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a COMMIT=ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a",
    "harness-tail race",
    "SHAFIX65 rc0 STOP no-edit",
    "RESULT PASS: 0 failure(s), 51 checks",
    "PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS 177/177",
    "OVERALL PASS (0 fail)",
    "RESULT PASS",
    "PASS",
    "scripts/test-health104.py",
    "scripts/test-health103.py",
    "scripts/test-push175.py",
    "scripts/test-push176.py",
    "scripts/test-devsess14.py",
    "scripts/test-pitgate12.py",
    "scripts/test-hangsynth74.py",
    "scripts/test-release76.py",
    "scripts/test-assets93.py",
    "scripts/test-tmpimage92.py",
    "scripts/test-status83.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH104-AUDIT.md",
    "HEALTH103-AUDIT.md",
    "PUSH175-AUDIT.md",
    "PUSH176-AUDIT.md",
    "DEVSESS14-AUDIT.md",
    "PITGATE12-AUDIT.md",
    "HANGSYNTH74-AUDIT.md",
    "acpi/HANGSYNTH74-AUDIT.md",
    "RELEASE76-AUDIT.md",
    "ASSETS93-AUDIT.md",
    "TMPIMAGE92-AUDIT.md",
    "STATUS83-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH105-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 10", "PASS: 11")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 10->11 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
