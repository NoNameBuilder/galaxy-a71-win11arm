#!/usr/bin/env python3
"""HEALTH230 harness. Stdlib only, text tokens only.

default   validate HEALTH230-AUDIT.md counts/HEAD/harness names.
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
    "e49d1e39c00f724de7ab3d487144a3ec11a6e409",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (4): scripts/test-push284.py, scripts/test-push285.py, scripts/test-release212.py, scripts/test-status186.py",
    "PASS6/ABSENT6",
    "PASS8/ABSENT4",
    "PASS6/FAIL-STATE0/ABSENT6-push284,stocksess45,hangsynth171,release211,assets239,status186",
    "PASS8/FAIL-STATE0/ABSENT4-push284,push285,release212,status186",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "HEALTH219 hangsynth163 FAIL was TRANSIENT-RACE per SHAFIX90 rc0 now",
    "a46b3071d168a57264537c157d3ee805ef354f69",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "live hangsynth163 PASS-live rc=0 PASS=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356",
    "RESULT PASS",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push284.py absent at turn",
    "ABSENT-SKIP scripts/test-push285.py absent at turn",
    "ABSENT-SKIP scripts/test-release212.py absent at turn",
    "ABSENT-SKIP scripts/test-status186.py absent at turn",
    "ok   seed: flipped count PASS: 8->7 rejected",
    "ok   seed: flipped count PASS: 6->5 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected",
    "STATUS186/RELEASE212/HANGSYNTH171/ASSETS239/TMPIMAGE249/STOCKSESS45/PUSH284",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health229.py",
    "scripts/test-health228.py",
    "scripts/test-push284.py",
    "scripts/test-push285.py",
    "scripts/test-shafix90.py",
    "scripts/test-stocksess45.py",
    "scripts/test-hangsynth171.py",
    "scripts/test-release212.py",
    "scripts/test-assets239.py",
    "scripts/test-tmpimage249.py",
    "scripts/test-status186.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH229-AUDIT.md",
    "HEALTH228-AUDIT.md",
    "PUSH284-AUDIT.md",
    "PUSH285-AUDIT.md",
    "SHAFIX90-AUDIT.md",
    "STOCKSESS45-AUDIT.md",
    "HANGSYNTH171-AUDIT.md",
    "RELEASE212-AUDIT.md",
    "ASSETS239-AUDIT.md",
    "TMPIMAGE249-AUDIT.md",
    "STATUS186-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH230-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 8", "PASS: 7")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 8->7 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
