#!/usr/bin/env python3
"""HEALTH148 harness. Stdlib only, text tokens only.

default   validate HEALTH148-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (0): (none)"
ABSENT_LINE = "ABSENT harnesses (5): scripts/test-push212.py, scripts/test-push213.py, scripts/test-stocksess25.py, scripts/test-hangsynth111.py, scripts/test-assets145.py"
NEEDLES = [
    "PASS: 7",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 5",
    "TOTAL: 13",
    "437b933caa2ab39f2e68739c390f9240540a5a6b",
    "9b82943028066302ccad63b343d586807c9932da",
    "253b0e49796818e2684e4449d04b18ab2a030281",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    ABSENT_LINE,
    "PASS6/ABSENT6-push212,hangsynth111,release122,assets144,tmpimage148,status121",
    "PASS7/FAIL-STATE0/ABSENT5",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "MISSING token: STOCKSESS25-AUDIT.md",
    "RESULT FAIL 1077/1079",
    "RESULT PASS: 0 failure(s), 43 checks",
    "scripts/test-hangsynth109.py`: TRANSIENT-RACE / in-flight script-or-audit-tail, no edit (SHAFIX53-74 pattern)",
    "scripts/test-assets141.py`: TRANSIENT-RACE / in-flight script-or-audit-tail, no edit (SHAFIX53-74 pattern)",
    "both rc0x2 TRANSIENT-RACE script/audit-tail, no edits",
    "rc0x2 TRANSIENT-RACE script-or-audit-tail, no edits",
    "rc0×2 TRANSIENT-RACE script-or-audit-tail, no edits",
    "Stable reruns rc0 twice now (STEP0) plus twice post-poll for each subject on settled files at HEAD",
    "RESULT PASS",
    "ABSENT-SKIP scripts/test-push212.py absent at turn",
    "ABSENT-SKIP scripts/test-push213.py absent at turn",
    "ABSENT-SKIP scripts/test-stocksess25.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth111.py absent at turn",
    "ABSENT-SKIP scripts/test-assets145.py absent at turn",
    "seed: flipped count PASS: 7->5 rejected",
    "PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356",
    "ok   seed: flipped count PASS: 6->4 rejected",
    "ok   seed: flipped count PASS: 9->7 rejected",
    "ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "PASS",
    "scripts/test-health147.py",
    "scripts/test-health146.py",
    "scripts/test-push212.py",
    "scripts/test-push213.py",
    "scripts/test-shafix75.py",
    "scripts/test-stocksess25.py",
    "scripts/test-hangsynth111.py",
    "scripts/test-release122.py",
    "scripts/test-assets145.py",
    "scripts/test-tmpimage148.py",
    "scripts/test-status121.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH147-AUDIT.md",
    "HEALTH146-AUDIT.md",
    "PUSH212-AUDIT.md",
    "PUSH213-AUDIT.md",
    "SHAFIX75-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "STOCKSESS25-AUDIT.md",
    "HANGSYNTH111-AUDIT.md",
    "acpi/HANGSYNTH111-AUDIT.md",
    "HANGSYNTH109-AUDIT.md",
    "RELEASE122-AUDIT.md",
    "ASSETS145-AUDIT.md",
    "ASSETS144-AUDIT.md",
    "ASSETS141-AUDIT.md",
    "TMPIMAGE148-AUDIT.md",
    "STATUS121-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH148-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 7", "PASS: 5")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 7->5 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
