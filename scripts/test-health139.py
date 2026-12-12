#!/usr/bin/env python3
"""HEALTH139 harness. Stdlib only, text tokens only.

default   validate HEALTH139-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (0): (none)"
NEEDLES = [
    "PASS: 12",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 0",
    "TOTAL: 12",
    "4481fe66e71a1f7cd4d0548ef80120da930c76ce",
    "5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e",
    "6231dd3d31c28a9bc84118d822d6ab51a1738b3c",
    "67566c6d297be3c4ddb700d1294692d533bcf411",
    "4eb0bd0302050585f76168a26bdf5b7940336770",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "PASS10/FAIL-STATE1-status110/ABSENT2",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "FAIL remote-eq-HEAD remote=4eb0bd0302050585f76168a26bdf5b7940336770 HEAD=67566c6d297be3c4ddb700d1294692d533bcf411 COMMIT=4eb0bd0302050585f76168a26bdf5b7940336770",
    "PASS remote-eq-HEAD remote=4481fe66e71a1f7cd4d0548ef80120da930c76ce HEAD=4481fe66e71a1f7cd4d0548ef80120da930c76ce COMMIT=5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e",
    "PASS remote-eq-HEAD remote=4481fe66e71a1f7cd4d0548ef80120da930c76ce HEAD=4481fe66e71a1f7cd4d0548ef80120da930c76ce COMMIT=4481fe66e71a1f7cd4d0548ef80120da930c76ce",
    "PASS remote-eq-HEAD remote=5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e HEAD=5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e COMMIT=6231dd3d31c28a9bc84118d822d6ab51a1738b3c",
    "OVERALL FAIL (1 fail)",
    "OVERALL PASS (0 fail)",
    "RESULT FAIL (3 fails)",
    "FAIL audit token missing: '329b31ec'",
    "FAIL audit token missing: '329b31e'",
    "FAIL audit token missing: '329b31ec857478b29510eb0e336f76d547dc5f0b'",
    "RESULT PASS",
    "RESULT PASS 804/804",
    "RESULT PASS: 0 failure(s), 43 checks",
    "PASS hangsynth103: chain PASS-L5, D103-01 PITGATE20-absent PITGATE19-carried flash STOP unchanged, residuals/tree/obsolete confirmed",
    "PASS hangsynth102: chain PASS-L5, D102-01 STOCKSESS22-folded SPEC-CURRENT 7239865 flash STOP unchanged, residuals/tree/obsolete confirmed",
    "PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356",
    "`scripts/test-status110.py`: TRANSIENT-RACE / HEAD-move, no edit (SHAFIX53-70 pattern).",
    "HEALTH138 ran against a pre-final STATUS110 audit tail; final audit landed ~1.2 s after the HEALTH138 test log (mtime_ns below) and the STATUS110 lane post-cleanup PASS rc0 followed. Reruns rc0 twice now on settled files at current HEAD.",
    "rc0×2 TRANSIENT-RACE audit-tail +1.2s",
    "audit/harness-tail TRANSIENT-RACE — STOP, NO EDIT (SHAFIX53-69 pattern),",
    "`scripts/test-status105.py`: TRANSIENT-RACE / HEAD-move, no edit.",
    "the HEALTH133 test log. Reruns rc0 twice on settled files.",
    "`scripts/test-hangsynth97.py`: TRANSIENT-RACE re HEALTH133, no edit.",
    "live PITGATE19 present but audit states carried PITGATE18",
    "status105 rc0 TRANSIENT",
    "hangsynth97 PITGATE19-successor intentional",
    "seed: flipped count PASS: 12->10 rejected",
    "seed: flipped count PASS: 10->8 rejected",
    "seed: flipped count PASS: 8->6 rejected",
    "seed: flipped token TRANSIENT-RACE->TRANSIENTXXXX rejected",
    "PASS",
    "scripts/test-health138.py",
    "scripts/test-health137.py",
    "scripts/test-push202.py",
    "scripts/test-push203.py",
    "scripts/test-stockready22.py",
    "scripts/test-shafix71.py",
    "scripts/test-hangsynth103.py",
    "scripts/test-release111.py",
    "scripts/test-assets131.py",
    "scripts/test-tmpimage134.py",
    "scripts/test-status111.py",
    "scripts/test-safety1.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH138-AUDIT.md",
    "HEALTH137-AUDIT.md",
    "PUSH202-AUDIT.md",
    "PUSH203-AUDIT.md",
    "STOCKREADY22-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "HANGSYNTH103-AUDIT.md",
    "acpi/HANGSYNTH103-AUDIT.md",
    "RELEASE111-AUDIT.md",
    "ASSETS131-AUDIT.md",
    "TMPIMAGE134-AUDIT.md",
    "STATUS111-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "scripts/test-health136.py",
    "scripts/test-push201.py",
    "PUSH201-AUDIT.md",
    "scripts/test-hangsynth102.py",
    "acpi/HANGSYNTH102-AUDIT.md",
    "scripts/test-release110.py",
    "RELEASE110-AUDIT.md",
    "scripts/test-assets130.py",
    "ASSETS130-AUDIT.md",
    "scripts/test-tmpimage133.py",
    "TMPIMAGE133-AUDIT.md",
    "scripts/test-tmpimage131.py",
    "TMPIMAGE131-AUDIT.md",
    "scripts/test-status110.py",
    "STATUS110-AUDIT.md",
    "scripts/test-stockready21.py",
    "STOCKREADY21-AUDIT.md",
    "scripts/test-shafix70.py",
    "SHAFIX70-AUDIT.md",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH139-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 12", "PASS: 10")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 12->10 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
