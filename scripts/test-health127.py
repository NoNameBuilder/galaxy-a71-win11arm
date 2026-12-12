#!/usr/bin/env python3
"""HEALTH127 harness. Stdlib only, text tokens only.

default   validate HEALTH127-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (0): (none)"
NEEDLES = [
    "PASS: 5",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 8",
    "TOTAL: 13",
    "977939417929662d845c80a97eacc12ce922d913",
    "010b8177d0ba24b3c1a23accaa5e1540a7774f51",
    "734e6ab1271e2e0bb0a49171027612666fdbaa8d",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD",
    "PASS remote-eq-HEAD remote=977939417929662d845c80a97eacc12ce922d913 HEAD=977939417929662d845c80a97eacc12ce922d913 COMMIT=010b8177d0ba24b3c1a23accaa5e1540a7774f51",
    "OVERALL PASS (0 fail)",
    "OVERALL PASS",
    "RESULT PASS",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS: 0 failure(s), 50 checks",
    "seed: flipped count PASS: 8->9 rejected",
    "seed: flipped count PASS: 12->13 rejected",
    "seed: flipped token RELEASE90->RELEASEXX rejected",
    "PASS",
    "scripts/test-health126.py",
    "scripts/test-health125.py",
    "scripts/test-push191.py",
    "scripts/test-push192.py",
    "scripts/test-devsess19.py",
    "scripts/test-pitgate17.py",
    "scripts/test-hangsynth90.py",
    "scripts/test-release96.py",
    "scripts/test-assets114.py",
    "scripts/test-tmpimage117.py",
    "scripts/test-status100.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix68.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH126-AUDIT.md",
    "HEALTH125-AUDIT.md",
    "PUSH191-AUDIT.md",
    "PUSH192-AUDIT.md",
    "DEVSESS19-AUDIT.md",
    "PITGATE17-AUDIT.md",
    "HANGSYNTH90-AUDIT.md",
    "acpi/HANGSYNTH90-AUDIT.md",
    "RELEASE96-AUDIT.md",
    "ASSETS114-AUDIT.md",
    "TMPIMAGE117-AUDIT.md",
    "STATUS100-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX68-AUDIT.md",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH127-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 5", "PASS: 6")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 5->6 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
