#!/usr/bin/env python3
"""HEALTH222 harness. Stdlib only, text tokens only.

default   validate HEALTH222-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 11",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 1",
    "TOTAL: 13",
    "8b5323cad066a27b19a7bdfde76b8de566e48cd6",
    "812d238c0b2a8b1291003bcd96236df9684fac51",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (1): scripts/test-push279.py",
    "PASS6/ABSENT6",
    "PASS11/ABSENT1",
    "PASS6/FAIL-STATE0/ABSENT6-push278,push279,devsess42,hangsynth165,assets230,status181",
    "PASS11/FAIL-STATE0/ABSENT1-push279",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=8b5323cad066a27b19a7bdfde76b8de566e48cd6 HEAD=8b5323cad066a27b19a7bdfde76b8de566e48cd6 COMMIT=8b5323cad066a27b19a7bdfde76b8de566e48cd6",
    "OVERALL PASS (0 fail)",
    "HEALTH219 hangsynth163 FAIL was TRANSIENT-RACE per SHAFIX90 rc0 now",
    "a46b3071d168a57264537c157d3ee805ef354f69",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "live hangsynth163 PASS-live rc=0 PASS=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS: 0 failure(s), 101 checks",
    "RESULT PASS",
    "PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push279.py absent at turn",
    "ok   seed: flipped count PASS: 11->10 rejected",
    "ok   seed: flipped count PASS: 6->5 rejected",
    "ok   seed: flipped count PASS: 5->4 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "STATUS181/RELEASE205/HANGSYNTH165/ASSETS231/TMPIMAGE241/DEVSESS42/PUSH278",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health221.py",
    "scripts/test-health220.py",
    "scripts/test-push278.py",
    "scripts/test-push279.py",
    "scripts/test-shafix90.py",
    "scripts/test-devsess42.py",
    "scripts/test-hangsynth165.py",
    "scripts/test-release205.py",
    "scripts/test-assets231.py",
    "scripts/test-tmpimage241.py",
    "scripts/test-status181.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH221-AUDIT.md",
    "HEALTH220-AUDIT.md",
    "PUSH278-AUDIT.md",
    "PUSH279-AUDIT.md",
    "SHAFIX90-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "DEVSESS42-AUDIT.md",
    "HANGSYNTH165-AUDIT.md",
    "RELEASE205-AUDIT.md",
    "ASSETS231-AUDIT.md",
    "TMPIMAGE241-AUDIT.md",
    "STATUS181-AUDIT.md",
    "SAFETY1-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH222-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 11", "PASS: 10")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 11->10 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
