#!/usr/bin/env python3
"""HEALTH118 harness. Stdlib only, text tokens only.

default   validate HEALTH118-AUDIT.md counts/HEAD/harness names.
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
    "fd10e1ea54a120cda0bdddc00d653707e3d911b4",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD",
    "PASS remote-eq-HEAD remote=6ba012e9a1378bd96f3a83325801fcd8ab7e1f35 HEAD=6ba012e9a1378bd96f3a83325801fcd8ab7e1f35 COMMIT=fd10e1ea54a120cda0bdddc00d653707e3d911b4",
    "OVERALL PASS (0 fail)",
    "OVERALL PASS",
    "RESULT PASS",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS: 0 failure(s), 64 checks",
    "RESULT PASS 238/238",
    "PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS",
    "scripts/test-health117.py",
    "scripts/test-health116.py",
    "scripts/test-push185.py",
    "scripts/test-push186.py",
    "scripts/test-photorec15.py",
    "scripts/test-devsess17.py",
    "scripts/test-hangsynth84.py",
    "scripts/test-release89.py",
    "scripts/test-assets107.py",
    "scripts/test-tmpimage108.py",
    "scripts/test-status93.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH117-AUDIT.md",
    "HEALTH116-AUDIT.md",
    "PUSH185-AUDIT.md",
    "PUSH186-AUDIT.md",
    "PHOTOREC15-AUDIT.md",
    "DEVSESS17-AUDIT.md",
    "HANGSYNTH84-AUDIT.md",
    "acpi/HANGSYNTH84-AUDIT.md",
    "RELEASE89-AUDIT.md",
    "ASSETS107-AUDIT.md",
    "TMPIMAGE108-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH118-AUDIT.md"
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
