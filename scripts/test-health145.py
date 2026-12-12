#!/usr/bin/env python3
"""HEALTH145 harness. Stdlib only, text tokens only.

default   validate HEALTH145-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (1): scripts/test-hangsynth108.py"
NEEDLES = [
    "PASS: 8",
    "FAIL-STATE: 1",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 3",
    "TOTAL: 13",
    "ee6509f2b4ad563c4187b2c5ebf3a6d566f79510",
    "fba9b95da71113e90fa38c6813ecdde2b51949cd",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "FAIL-STATE harnesses (1): scripts/test-hangsynth108.py",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (3): scripts/test-push209.py, scripts/test-tmpimage142.py, scripts/test-status117.py",
    "PASS8/FAIL-STATE1-release116-rc2-audit-missing/ABSENT3",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "MISSING token: test-pitgate21.py",
    "RESULT BLOCKED (audit missing)",
    "RESULT PASS 1024/1024",
    "RESULT PASS: 0 failure(s), 43 checks",
    "scripts/test-release116.py`: TRANSIENT-RACE / audit-tail or HEAD-move, no edit (SHAFIX53-72 pattern)",
    "rc0×2 TRANSIENT-RACE audit-tail ~6.6s, no edits",
    "RESULT PASS",
    "ABSENT-SKIP scripts/test-push209.py absent at turn",
    "ABSENT-SKIP scripts/test-tmpimage142.py absent at turn",
    "ABSENT-SKIP scripts/test-status117.py absent at turn",
    "seed: flipped count PASS: 8->6 rejected",
    "PASS remote-eq-HEAD remote=fba9b95da71113e90fa38c6813ecdde2b51949cd",
    "PASS",
    "scripts/test-health144.py",
    "scripts/test-health143.py",
    "scripts/test-push208.py",
    "scripts/test-push209.py",
    "scripts/test-shafix73.py",
    "scripts/test-stockready25.py",
    "scripts/test-hangsynth108.py",
    "scripts/test-release118.py",
    "scripts/test-assets139.py",
    "scripts/test-tmpimage142.py",
    "scripts/test-status117.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH144-AUDIT.md",
    "HEALTH143-AUDIT.md",
    "PUSH208-AUDIT.md",
    "PUSH209-AUDIT.md",
    "SHAFIX73-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "STOCKREADY25-AUDIT.md",
    "HANGSYNTH108-AUDIT.md",
    "acpi/HANGSYNTH108-AUDIT.md",
    "RELEASE118-AUDIT.md",
    "RELEASE116-AUDIT.md",
    "ASSETS139-AUDIT.md",
    "TMPIMAGE142-AUDIT.md",
    "STATUS117-AUDIT.md",
    "SAFETY1-AUDIT.md",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH145-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 8", "PASS: 6")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 8->6 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
