#!/usr/bin/env python3
"""HEALTH220 harness. Stdlib only, text tokens only.

default   validate HEALTH220-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 5",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 7",
    "TOTAL: 13",
    "812d238c0b2a8b1291003bcd96236df9684fac51",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (7): scripts/test-push277.py, scripts/test-push278.py, scripts/test-pitgate39.py, scripts/test-hangsynth165.py, scripts/test-release203.py, scripts/test-assets229.py, scripts/test-status181.py",
    "PASS6/FAIL-STATE1/ABSENT5",
    "PASS5/ABSENT7",
    "PASS6/FAIL-STATE1/ABSENT5-push276,push277,stocksess42,release202,tmpimage239",
    "PASS5/FAIL-STATE0/ABSENT7-push277,push278,pitgate39,hangsynth165,release203,assets229,status181",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "HEALTH219 hangsynth163 FAIL was TRANSIENT-RACE per SHAFIX90 rc0 now",
    "a46b3071d168a57264537c157d3ee805ef354f69",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "live hangsynth163 PASS-live rc=0 PASS=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push277.py absent at turn",
    "ABSENT-SKIP scripts/test-push278.py absent at turn",
    "ABSENT-SKIP scripts/test-pitgate39.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth165.py absent at turn",
    "ABSENT-SKIP scripts/test-release203.py absent at turn",
    "ABSENT-SKIP scripts/test-assets229.py absent at turn",
    "ABSENT-SKIP scripts/test-status181.py absent at turn",
    "ok   seed: flipped count PASS: 5->4 rejected",
    "ok   seed: flipped count PASS: 6->5 rejected",
    "ok   seed: flipped count PASS: 8->7 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "STATUS181/RELEASE203/HANGSYNTH165/ASSETS229/TMPIMAGE240/PITGATE39/PUSH277",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health219.py",
    "scripts/test-health218.py",
    "scripts/test-push277.py",
    "scripts/test-push278.py",
    "scripts/test-shafix90.py",
    "scripts/test-pitgate39.py",
    "scripts/test-hangsynth165.py",
    "scripts/test-release203.py",
    "scripts/test-assets229.py",
    "scripts/test-tmpimage240.py",
    "scripts/test-status181.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH219-AUDIT.md",
    "HEALTH218-AUDIT.md",
    "PUSH277-AUDIT.md",
    "PUSH278-AUDIT.md",
    "SHAFIX90-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "PITGATE39-AUDIT.md",
    "HANGSYNTH165-AUDIT.md",
    "RELEASE203-AUDIT.md",
    "ASSETS229-AUDIT.md",
    "TMPIMAGE240-AUDIT.md",
    "STATUS181-AUDIT.md",
    "SAFETY1-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH220-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 5", "PASS: 4")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 5->4 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
