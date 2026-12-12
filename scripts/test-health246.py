#!/usr/bin/env python3
"""HEALTH246 harness. Stdlib only, text tokens only.

default   validate HEALTH246-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 7",
    "FAIL: 0",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 5",
    "TOTAL: 13",
    "83b26d76eb5294a1666d985582b7bcd3c1f9f8b2",
    "052739acc5e0033be362b0cd9f55ceedf240a307",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (5): scripts/test-push295.py, scripts/test-hangsynth182.py, scripts/test-release230.py, scripts/test-assets256.py, scripts/test-status197.py",
    "PASS harnesses (7): scripts/test-health245.py, scripts/test-health244.py, scripts/test-push294.py, scripts/test-shafix97.py, scripts/test-pitgate45.py, scripts/test-tmpimage268.py, scripts/test-safety1.py",
    "PASS9 FAIL1 ABSENT2",
    "PASS7 FAIL0 ABSENT5",
    "PASS7/FAIL0/ABSENT5-push295,hangsynth182,release230,assets256,status197",
    "PASS9/FAIL1/ABSENT2-push294,status196",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "HEALTH245 HEAD 052739acc5e0033be362b0cd9f55ceedf240a307\u219283b26d76eb5294a1666d985582b7bcd3c1f9f8b2 PASS9/FAIL1/ABSENT2",
    "HEALTH245 HEAD 052739acc5e0033be362b0cd9f55ceedf240a307 stable PASS9/FAIL1/ABSENT2",
    "ok  live assets254 PASS-live rc=0 PASS=True",
    "ok  live status194 PASS-live rc=0 PASS=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS: 0 failure(s), 68 checks",
    "RESULT PASS",
    "OVERALL PASS",
    "OVERALL PASS (0 fail)",
    "PASS remote-eq-HEAD remote=83b26d76eb5294a1666d985582b7bcd3c1f9f8b2 HEAD=83b26d76eb5294a1666d985582b7bcd3c1f9f8b2 COMMIT=83b26d76eb5294a1666d985582b7bcd3c1f9f8b2",
    "PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356",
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
    "ABSENT-SKIP scripts/test-push295.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth182.py absent at turn",
    "ABSENT-SKIP scripts/test-release230.py absent at turn",
    "ABSENT-SKIP scripts/test-assets256.py absent at turn",
    "ABSENT-SKIP scripts/test-status197.py absent at turn",
    "ok   seed: flipped count PASS: 7->6 rejected",
    "ok   seed: flipped count PASS: 9->8 rejected",
    "ok   seed: flipped count PASS: 6->5 rejected",
    "ok   seed: flipped count PASS: 8->7 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected",
    "ok   seed: flipped CP-PRESENT: NO token rejected",
    "STATUS197/RELEASE230/HANGSYNTH182/ASSETS256/TMPIMAGE268/PITGATE45/PUSH294",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health245.py",
    "scripts/test-health244.py",
    "scripts/test-push294.py",
    "scripts/test-push295.py",
    "scripts/test-shafix97.py",
    "scripts/test-pitgate45.py",
    "scripts/test-hangsynth182.py",
    "scripts/test-release230.py",
    "scripts/test-assets256.py",
    "scripts/test-tmpimage268.py",
    "scripts/test-status197.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH245-AUDIT.md",
    "HEALTH244-AUDIT.md",
    "PUSH294-AUDIT.md",
    "PUSH295-AUDIT.md",
    "SHAFIX97-AUDIT.md",
    "PITGATE45-AUDIT.md",
    "HANGSYNTH182-AUDIT.md",
    "RELEASE230-AUDIT.md",
    "ASSETS256-AUDIT.md",
    "TMPIMAGE268-AUDIT.md",
    "STATUS197-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH246-AUDIT.md"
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
