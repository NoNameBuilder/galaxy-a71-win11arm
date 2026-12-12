#!/usr/bin/env python3
"""HEALTH157 harness. Stdlib only, text tokens only.

default   validate HEALTH157-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 8",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 4",
    "TOTAL: 13",
    "2a64f82874cc876a5285328833c4f2f6d7e3f73a",
    "debe2b90149ce9f3cb9ed2e55775b64c36700bc6",
    "e276c21e949809d542cccb3b30e7c306f558fbc9",
    "15978e1ad645d28ea456b66d77dfd1746214739e",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (4): scripts/test-push219.py, scripts/test-devsess27.py, scripts/test-hangsynth118.py, scripts/test-status129.py",
    "PASS7/FAIL0/ABSENT5-push218,push219,hangsynth117,tmpimage159,status128",
    "PASS8/FAIL0/ABSENT4-push219,devsess27,hangsynth118,status129",
    "PASS7/ABSENT5-push218,push219,hangsynth117,tmpimage159,status128",
    "PASS8/ABSENT4-push219,devsess27,hangsynth118,status129",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "RESULT PASS: 0 failure(s), 43 checks",
    "OVERALL PASS (0 fail)",
    "RESULT PASS 1077/1077",
    "PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356",
    "RESULT BLOCKED (audit missing)",
    "RESULT PASS",
    "scripts/test-release129.py`: TRANSIENT-RACE / audit-tail, no edit (SHAFIX53-76 pattern)",
    "rc0x2 TRANSIENT-RACE audit-tail, no edits",
    "ABSENT-SKIP scripts/test-push219.py absent at turn",
    "ABSENT-SKIP scripts/test-devsess27.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth118.py absent at turn",
    "ABSENT-SKIP scripts/test-status129.py absent at turn",
    "seed: flipped count PASS: 8->6 rejected",
    "ok   seed: flipped count PASS: 8->6 rejected",
    "ok   seed: flipped count PASS: 7->5 rejected",
    "ok   seed: flipped count PASS: 6->4 rejected",
    "ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "PASS",
    "scripts/test-health156.py",
    "scripts/test-health155.py",
    "scripts/test-push218.py",
    "scripts/test-push219.py",
    "scripts/test-shafix77.py",
    "scripts/test-devsess27.py",
    "scripts/test-hangsynth118.py",
    "scripts/test-release133.py",
    "scripts/test-assets154.py",
    "scripts/test-tmpimage160.py",
    "scripts/test-status129.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH156-AUDIT.md",
    "HEALTH155-AUDIT.md",
    "PUSH218-AUDIT.md",
    "PUSH219-AUDIT.md",
    "SHAFIX77-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "DEVSESS27-AUDIT.md",
    "HANGSYNTH118-AUDIT.md",
    "RELEASE133-AUDIT.md",
    "ASSETS154-AUDIT.md",
    "TMPIMAGE160-AUDIT.md",
    "STATUS129-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "RELEASE129-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH157-AUDIT.md"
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
