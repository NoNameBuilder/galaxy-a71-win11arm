#!/usr/bin/env python3
"""HEALTH155 harness. Stdlib only, text tokens only.

default   validate HEALTH155-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 6",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 6",
    "TOTAL: 13",
    "e276c21e949809d542cccb3b30e7c306f558fbc9",
    "15978e1ad645d28ea456b66d77dfd1746214739e",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (6): scripts/test-push217.py, scripts/test-push218.py, scripts/test-hangsynth116.py, scripts/test-assets152.py, scripts/test-tmpimage158.py, scripts/test-status127.py",
    "PASS8/FAIL0/ABSENT4-push217,push218,tmpimage157,status127",
    "PASS6/FAIL0/ABSENT6-push217,push218,hangsynth116,assets152,tmpimage158,status127",
    "PASS8/ABSENT4-push217,push218,tmpimage157,status127",
    "PASS6/ABSENT6-push217,push218,hangsynth116,assets152,tmpimage158,status127",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT BLOCKED (audit missing)",
    "RESULT PASS",
    "SUPPLY-SOURCE-FOUND",
    "scripts/test-release129.py`: TRANSIENT-RACE / audit-tail, no edit (SHAFIX53-76 pattern)",
    "rc0x2 TRANSIENT-RACE audit-tail, no edits",
    "ABSENT-SKIP scripts/test-push217.py absent at turn",
    "ABSENT-SKIP scripts/test-push218.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth116.py absent at turn",
    "ABSENT-SKIP scripts/test-assets152.py absent at turn",
    "ABSENT-SKIP scripts/test-tmpimage158.py absent at turn",
    "ABSENT-SKIP scripts/test-status127.py absent at turn",
    "seed: flipped count PASS: 6->4 rejected",
    "ok   seed: flipped count PASS: 6->4 rejected",
    "ok   seed: flipped count PASS: 8->6 rejected",
    "ok   seed: flipped count PASS: 9->7 rejected",
    "ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected",
    "PASS",
    "scripts/test-health154.py",
    "scripts/test-health153.py",
    "scripts/test-push217.py",
    "scripts/test-push218.py",
    "scripts/test-shafix77.py",
    "scripts/test-stockready29.py",
    "scripts/test-hangsynth116.py",
    "scripts/test-release131.py",
    "scripts/test-assets152.py",
    "scripts/test-tmpimage158.py",
    "scripts/test-status127.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH154-AUDIT.md",
    "HEALTH153-AUDIT.md",
    "PUSH217-AUDIT.md",
    "PUSH218-AUDIT.md",
    "SHAFIX77-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "STOCKREADY29-AUDIT.md",
    "HANGSYNTH116-AUDIT.md",
    "RELEASE131-AUDIT.md",
    "ASSETS152-AUDIT.md",
    "TMPIMAGE158-AUDIT.md",
    "STATUS127-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "RELEASE129-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH155-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 6", "PASS: 4")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 6->4 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
