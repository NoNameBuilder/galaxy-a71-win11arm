#!/usr/bin/env python3
"""HEALTH146 harness. Stdlib only, text tokens only.

default   validate HEALTH146-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (2): scripts/test-hangsynth109.py, scripts/test-assets141.py"
NEEDLES = [
    "PASS: 9",
    "FAIL-STATE: 2",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 1",
    "TOTAL: 13",
    "a978ebad7b1bcfffa6ca84c35cf84f5949951e99",
    "253b0e49796818e2684e4449d04b18ab2a030281",
    "fba9b95da71113e90fa38c6813ecdde2b51949cd",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "FAIL-STATE harnesses (2): scripts/test-hangsynth109.py, scripts/test-assets141.py",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (1): scripts/test-push210.py",
    "PASS8/FAIL-STATE1-hangsynth108-MISSING-test-pitgate21/ABSENT3",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "MISSING token: STOCKSESS25-AUDIT.md",
    "MISSING token: DEVSESS23-CARRIED-V107-FOLDED-SPEC-CURRENT-455AC0A-STALE0-FLASH-STOP-UNCHANGED",
    "Execution stays gated (spec-ready ≠ executed)",
    "FAIL 139 start margin in audit :: missing '538951680'",
    "FAIL 139 end margin in audit :: missing '542367744'",
    "RESULT FAIL 1077/1079",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS: 0 failure(s), 65 checks",
    "scripts/test-hangsynth108.py`: TRANSIENT-RACE / in-flight sibling or audit-tail, no edit (SHAFIX53-73 pattern)",
    "rc0×2 TRANSIENT-RACE audit-tail, pitgate21 landed later snapshot-or-absent, no edits",
    "RESULT PASS",
    "ABSENT-SKIP scripts/test-push210.py absent at turn",
    "seed: flipped count PASS: 9->7 rejected",
    "PASS remote-eq-HEAD remote=a978ebad7b1bcfffa6ca84c35cf84f5949951e99",
    "PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 21 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS",
    "scripts/test-health145.py",
    "scripts/test-health144.py",
    "scripts/test-push209.py",
    "scripts/test-push210.py",
    "scripts/test-shafix74.py",
    "scripts/test-devsess24.py",
    "scripts/test-hangsynth109.py",
    "scripts/test-release119.py",
    "scripts/test-assets141.py",
    "scripts/test-tmpimage143.py",
    "scripts/test-status118.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "scripts/test-pitgate21.py",
    "HEALTH145-AUDIT.md",
    "HEALTH144-AUDIT.md",
    "HEALTH143-AUDIT.md",
    "PUSH209-AUDIT.md",
    "PUSH210-AUDIT.md",
    "SHAFIX74-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "DEVSESS24-AUDIT.md",
    "HANGSYNTH109-AUDIT.md",
    "acpi/HANGSYNTH109-AUDIT.md",
    "HANGSYNTH108-AUDIT.md",
    "RELEASE119-AUDIT.md",
    "ASSETS141-AUDIT.md",
    "ASSETS140-AUDIT.md",
    "TMPIMAGE143-AUDIT.md",
    "STATUS118-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "PITGATE21-AUDIT.md",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH146-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 9", "PASS: 7")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 9->7 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
