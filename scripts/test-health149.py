#!/usr/bin/env python3
"""HEALTH149 harness. Stdlib only, text tokens only.

default   validate HEALTH149-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (1): scripts/test-hangsynth111.py"
ABSENT_LINE = "ABSENT harnesses (2): scripts/test-push213.py, scripts/test-push214.py"
NEEDLES = [
    "PASS: 9",
    "FAIL-STATE: 1",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 2",
    "TOTAL: 13",
    "437b933caa2ab39f2e68739c390f9240540a5a6b",
    "009c477a449a1fbaadc9e71482cc885f16ab98ff",
    "9b82943028066302ccad63b343d586807c9932da",
    "253b0e49796818e2684e4449d04b18ab2a030281",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "FAIL-STATE harnesses (1): scripts/test-hangsynth111.py",
    "TRANSIENT-RACE harnesses (0): (none)",
    ABSENT_LINE,
    "PASS7/ABSENT5-push212,push213,stocksess25,hangsynth111,assets145",
    "PASS9/FAIL-STATE1/ABSENT2",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "MISSING token: STOCKSESS25-AUDIT.md",
    "RESULT FAIL 1077/1079",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS 758/758",
    "scripts/test-hangsynth109.py`: TRANSIENT-RACE / in-flight script-or-audit-tail, no edit (SHAFIX53-74 pattern)",
    "scripts/test-assets141.py`: TRANSIENT-RACE / in-flight script-or-audit-tail, no edit (SHAFIX53-74 pattern)",
    "both rc0x2 TRANSIENT-RACE script/audit-tail, no edits",
    "rc0x2 TRANSIENT-RACE script-or-audit-tail, no edits",
    "rc0×2 TRANSIENT-RACE script-or-audit-tail, no edits",
    "Stable reruns rc0 twice now (STEP0) plus twice post-poll for each subject on settled files at HEAD",
    "RESULT PASS",
    "ABSENT-SKIP scripts/test-push213.py absent at turn",
    "ABSENT-SKIP scripts/test-push214.py absent at turn",
    "MISSING token: PITGATE20-AUDIT.md",
    "MISSING token: test-pitgate20.py",
    "MISSING token: 8543 B",
    "MISSING token: 7511 B",
    "MISSING token: STOCKSESS23-AUDIT.md",
    "MISSING token: test-stocksess23.py",
    "MISSING token: 14605 B",
    "MISSING token: 12870 B",
    "MISSING token: RELEASE119-AUDIT.md",
    "seed: flipped count PASS: 9->7 rejected",
    "PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356",
    "ok   seed: flipped count PASS: 7->5 rejected",
    "ok   seed: flipped count PASS: 6->4 rejected",
    "ok   seed: flipped count PASS: 9->7 rejected",
    "ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected",
    "PASS",
    "scripts/test-health148.py",
    "scripts/test-health147.py",
    "scripts/test-push213.py",
    "scripts/test-push214.py",
    "scripts/test-shafix75.py",
    "scripts/test-stockready27.py",
    "scripts/test-hangsynth111.py",
    "scripts/test-release123.py",
    "scripts/test-assets145.py",
    "scripts/test-tmpimage149.py",
    "scripts/test-status122.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH148-AUDIT.md",
    "HEALTH147-AUDIT.md",
    "PUSH213-AUDIT.md",
    "PUSH214-AUDIT.md",
    "SHAFIX75-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "STOCKREADY27-AUDIT.md",
    "HANGSYNTH111-AUDIT.md",
    "acpi/HANGSYNTH111-AUDIT.md",
    "HANGSYNTH109-AUDIT.md",
    "RELEASE123-AUDIT.md",
    "ASSETS145-AUDIT.md",
    "ASSETS144-AUDIT.md",
    "scripts/test-assets144.py",
    "ASSETS141-AUDIT.md",
    "TMPIMAGE149-AUDIT.md",
    "STATUS122-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH149-AUDIT.md"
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
