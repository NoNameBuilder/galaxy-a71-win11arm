#!/usr/bin/env python3
"""HEALTH231 harness. Stdlib only, text tokens only.

default   validate HEALTH231-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 7",
    "FAIL-STATE: 2",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 3",
    "TOTAL: 13",
    "a054e7cbd894af1e6326720647ec171a6dc00c55",
    "e49d1e39c00f724de7ab3d487144a3ec11a6e409",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (2): scripts/test-push284.py, scripts/test-hangsynth172.py",
    "FAIL-STATE harnesses (2): scripts/test-push284.py, scripts/test-hangsynth172.py",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (3): scripts/test-push285.py, scripts/test-assets240.py, scripts/test-status187.py",
    "PASS harnesses (7): scripts/test-health230.py, scripts/test-health229.py, scripts/test-shafix90.py, scripts/test-pitgate41.py, scripts/test-release212.py, scripts/test-tmpimage250.py, scripts/test-safety1.py",
    "PASS8/ABSENT4",
    "PASS7/FAIL-STATE2/ABSENT3-push285,assets240,status187",
    "PASS8/FAIL-STATE0/ABSENT4-push284,push285,release212,status186",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=a054e7cbd894af1e6326720647ec171a6dc00c55 HEAD=a054e7cbd894af1e6326720647ec171a6dc00c55 COMMIT=a054e7cbd894af1e6326720647ec171a6dc00c55",
    "OVERALL FAIL (11 fail)",
    "FAIL show-eq-whitelist12",
    "FAIL diff-eq-expected12",
    "FAIL next-lanes-not-in-diff",
    "FAIL push282-in-diff",
    "FAIL status185-in-diff",
    "FAIL release183-in-diff",
    "FAIL health209-in-diff",
    "FAIL assets196-in-diff",
    "FAIL tmpimage184-in-diff",
    "FAIL excluded-absent-diff",
    "FAIL commit-blobs-total-229006B total=214725B",
    "RESULT FAIL: 2 checks failed",
    "FAIL MISSING token: version folded PHOTOREC39 at v165",
    "FAIL MISSING token: version folded PHONEREADY41 at v165",
    "HEALTH219 hangsynth163 FAIL was TRANSIENT-RACE per SHAFIX90 rc0 now",
    "a46b3071d168a57264537c157d3ee805ef354f69",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "live hangsynth163 PASS-live rc=0 PASS=True",
    "RESULT PASS: 0 failure(s), 60 checks",
    "RESULT PASS: 0 failure(s), 43 checks",
    "PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356",
    "RESULT PASS",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push285.py absent at turn",
    "ABSENT-SKIP scripts/test-assets240.py absent at turn",
    "ABSENT-SKIP scripts/test-status187.py absent at turn",
    "ok   seed: flipped count PASS: 7->6 rejected",
    "ok   seed: flipped count PASS: 8->7 rejected",
    "ok   seed: flipped count PASS: 6->5 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "STATUS187/RELEASE212/HANGSYNTH172/ASSETS240/TMPIMAGE250/PITGATE41/PUSH284",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health230.py",
    "scripts/test-health229.py",
    "scripts/test-push284.py",
    "scripts/test-push285.py",
    "scripts/test-shafix90.py",
    "scripts/test-pitgate41.py",
    "scripts/test-hangsynth172.py",
    "scripts/test-release212.py",
    "scripts/test-assets240.py",
    "scripts/test-tmpimage250.py",
    "scripts/test-status187.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH230-AUDIT.md",
    "HEALTH229-AUDIT.md",
    "PUSH284-AUDIT.md",
    "PUSH285-AUDIT.md",
    "SHAFIX90-AUDIT.md",
    "PITGATE41-AUDIT.md",
    "HANGSYNTH172-AUDIT.md",
    "RELEASE212-AUDIT.md",
    "ASSETS240-AUDIT.md",
    "TMPIMAGE250-AUDIT.md",
    "STATUS187-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH231-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 7", "PASS: 6")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 7->6 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
