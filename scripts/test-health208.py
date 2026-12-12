#!/usr/bin/env python3
"""HEALTH208 harness. Stdlib only, text tokens only.

default   validate HEALTH208-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 6",
    "FAIL-STATE: 1",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 5",
    "TOTAL: 13",
    "feb60d108e2e7c20cf703b6fd4b6ed97dd92158b",
    "8aa079a3f3e44afeeba4351f2322b1c39e68e6ea",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (1): scripts/test-release193.py",
    "FAIL-STATE harnesses (1): scripts/test-release193.py",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (5): scripts/test-push266.py, scripts/test-push267.py, scripts/test-assets216.py, scripts/test-tmpimage226.py, scripts/test-status173.py",
    "PASS6/ABSENT6-push266,hangsynth156,release192,assets216,tmpimage225,status173",
    "PASS6/FAIL-STATE1/ABSENT5-push266,push267,assets216,tmpimage226,status173",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=feb60d108e2e7c20cf703b6fd4b6ed97dd92158b HEAD=feb60d108e2e7c20cf703b6fd4b6ed97dd92158b COMMIT=feb60d108e2e7c20cf703b6fd4b6ed97dd92158b",
    "HEALTH207 HEAD feb60d108e2e7c20cf703b6fd4b6ed97dd92158b stable PASS6/ABSENT6; actual start governs",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "ok    live release190 PASS-live rc=0 PASS=True",
    "RESULT PASS: 0 failure(s), 94 checks",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT FAIL: 2 checks failed",
    "FAIL  token 'f84f38cf356fcb10d8dc0ec121b129b1e02f12b5' present",
    "FAIL  token 'f84f38c' present",
    "RESULT PASS",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push266.py absent at turn",
    "ABSENT-SKIP scripts/test-push267.py absent at turn",
    "ABSENT-SKIP scripts/test-assets216.py absent at turn",
    "ABSENT-SKIP scripts/test-tmpimage226.py absent at turn",
    "ABSENT-SKIP scripts/test-status173.py absent at turn",
    "seed: flipped count PASS: 6->3 rejected",
    "ok   seed: flipped count PASS: 7->3 rejected",
    "ok   seed: flipped count PASS: 6->3 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "STATUS173/RELEASE193/HANGSYNTH156/ASSETS216/TMPIMAGE226/DEVSESS39/PUSH266",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health207.py",
    "scripts/test-health206.py",
    "scripts/test-push266.py",
    "scripts/test-push267.py",
    "scripts/test-shafix87.py",
    "scripts/test-devsess39.py",
    "scripts/test-hangsynth156.py",
    "scripts/test-release193.py",
    "scripts/test-assets216.py",
    "scripts/test-tmpimage226.py",
    "scripts/test-status173.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH207-AUDIT.md",
    "HEALTH206-AUDIT.md",
    "PUSH266-AUDIT.md",
    "PUSH267-AUDIT.md",
    "SHAFIX87-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "DEVSESS39-AUDIT.md",
    "HANGSYNTH156-AUDIT.md",
    "RELEASE193-AUDIT.md",
    "ASSETS216-AUDIT.md",
    "TMPIMAGE226-AUDIT.md",
    "STATUS173-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "HEALTH205 release190 FAIL was TRANSIENT-RACE per SHAFIX87 rc0 now",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH208-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 6", "PASS: 3")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 6->3 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
