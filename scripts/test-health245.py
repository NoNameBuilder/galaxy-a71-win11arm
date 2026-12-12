#!/usr/bin/env python3
"""HEALTH245 harness. Stdlib only, text tokens only.

default   validate HEALTH245-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 9",
    "FAIL: 1",
    "FAIL-STATE: 1",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 2",
    "TOTAL: 13",
    "052739acc5e0033be362b0cd9f55ceedf240a307",
    "2651c077c5e64a976ab8f81b47167e13b2d0c94b",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (1): scripts/test-assets254.py",
    "FAIL-STATE harnesses (1): scripts/test-assets254.py",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (2): scripts/test-push294.py, scripts/test-status196.py",
    "PASS harnesses (9): scripts/test-health244.py, scripts/test-health243.py, scripts/test-push293.py, scripts/test-shafix96.py, scripts/test-phoneready47.py, scripts/test-hangsynth180.py, scripts/test-release228.py, scripts/test-tmpimage265.py, scripts/test-safety1.py",
    "PASS6 FAIL0 ABSENT6",
    "PASS9 FAIL1 ABSENT2",
    "PASS9/FAIL1/ABSENT2-push294,status196",
    "PASS6/FAIL0/ABSENT6-push293,push294,hangsynth180,assets253,tmpimage264,status195",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "HEALTH244 HEAD 2651c077c5e64a976ab8f81b47167e13b2d0c94b\u2192052739acc5e0033be362b0cd9f55ceedf240a307 PASS6/FAIL0/ABSENT6",
    "HEALTH244 HEAD 2651c077c5e64a976ab8f81b47167e13b2d0c94b stable PASS6/FAIL0/ABSENT6",
    "ok  live hangsynth178 PASS-live rc=0 PASS=True",
    "ok  live status194 PASS-live rc=0 PASS=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "RESULT passes=186 fails=0 scratch_absent=True",
    "OVERALL PASS",
    "OVERALL PASS (0 fail)",
    "PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356",
    "RESULT FAIL missing=['34848.464/40263.464/34862.464', '90108f5aabf8acbd276bb27956e3c9510a58f085', '90108f5a', '90108f5']",
    "RESULT FAIL: 9 checks failed",
    "FAIL audit token missing: 'RUNBOOK-CURRENT'",
    "FAIL audit token missing: '64a3f6bb3488aabe17a65ede97dee20dfbb6fc82'",
    "FAIL audit token missing: 'tmp/phase-push290'",
    "RESULT FAIL (3 fails)",
    "FAIL MISSING token: b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a",
    "FAIL MISSING token: out/Mu-a71-boot12-fd12.img",
    "FAIL MISSING token: MemoryProtectionSupport.c(529)",
    "FAIL MISSING token: Gcd.c(2791)",
    "FAIL audit token missing: 'scripts/test-phoneready45.py'",
    "FAIL audit token missing: 'scripts/test-push287.py'",
    "FAIL audit token missing: 'scripts/test-tmpimage258.py'",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push294.py absent at turn",
    "ABSENT-SKIP scripts/test-status196.py absent at turn",
    "ok   seed: flipped count PASS: 9->8 rejected",
    "ok   seed: flipped count PASS: 6->5 rejected",
    "ok   seed: flipped count PASS: 7->6 rejected",
    "ok   seed: flipped count PASS: 8->7 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected",
    "ok   seed: flipped CP-PRESENT: NO token rejected",
    "STATUS196/RELEASE228/HANGSYNTH180/ASSETS254/TMPIMAGE265/PHONEREADY47/PUSH293",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health244.py",
    "scripts/test-health243.py",
    "scripts/test-push293.py",
    "scripts/test-push294.py",
    "scripts/test-shafix96.py",
    "scripts/test-phoneready47.py",
    "scripts/test-hangsynth180.py",
    "scripts/test-release228.py",
    "scripts/test-assets254.py",
    "scripts/test-tmpimage265.py",
    "scripts/test-status196.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH244-AUDIT.md",
    "HEALTH243-AUDIT.md",
    "PUSH293-AUDIT.md",
    "PUSH294-AUDIT.md",
    "SHAFIX96-AUDIT.md",
    "PHONEREADY47-AUDIT.md",
    "HANGSYNTH180-AUDIT.md",
    "RELEASE228-AUDIT.md",
    "ASSETS254-AUDIT.md",
    "TMPIMAGE265-AUDIT.md",
    "STATUS196-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH245-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 9", "PASS: 8")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 9->8 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
