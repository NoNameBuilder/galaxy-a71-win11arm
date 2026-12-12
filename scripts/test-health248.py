#!/usr/bin/env python3
"""HEALTH248 harness. Stdlib only, text tokens only.

default   validate HEALTH248-AUDIT.md counts/HEAD/harness names.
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
    "1c025a60d27608f4427fccb4072dd4f9fe483401",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (5): scripts/test-push296.py, scripts/test-photorec46.py, scripts/test-hangsynth183.py, scripts/test-assets257.py, scripts/test-status198.py",
    "PASS harnesses (7): scripts/test-health247.py, scripts/test-health246.py, scripts/test-push295.py, scripts/test-shafix97.py, scripts/test-release231.py, scripts/test-tmpimage269.py, scripts/test-safety1.py",
    "PASS8 FAIL0 ABSENT4",
    "PASS7 FAIL0 ABSENT5",
    "PASS7/FAIL0/ABSENT5-push296,photorec46,hangsynth183,assets257,status198",
    "PASS8/FAIL0/ABSENT4-push295,push296,devsess48,tmpimage269",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "HEALTH247 HEAD 83b26d76eb5294a1666d985582b7bcd3c1f9f8b2 stable PASS8/FAIL0/ABSENT4",
    "HEALTH247 HEAD 83b26d76eb5294a1666d985582b7bcd3c1f9f8b2 stable PASS8/ABSENT4; actual start governs",
    "ok  live assets254 PASS-live rc=0 PASS=True",
    "ok  live status194 PASS-live rc=0 PASS=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push296.py absent at turn",
    "ABSENT-SKIP scripts/test-photorec46.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth183.py absent at turn",
    "ABSENT-SKIP scripts/test-assets257.py absent at turn",
    "ABSENT-SKIP scripts/test-status198.py absent at turn",
    "ok   seed: flipped count PASS: 7->6 rejected",
    "ok   seed: flipped count PASS: 8->7 rejected",
    "ok   seed: flipped count PASS: 9->8 rejected",
    "ok   seed: flipped count PASS: 6->5 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected",
    "ok   seed: flipped CP-PRESENT: NO token rejected",
    "STATUS198/RELEASE231/HANGSYNTH183/ASSETS257/TMPIMAGE269/PHOTOREC46/PUSH295",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health247.py",
    "scripts/test-health246.py",
    "scripts/test-push295.py",
    "scripts/test-push296.py",
    "scripts/test-shafix97.py",
    "scripts/test-photorec46.py",
    "scripts/test-hangsynth183.py",
    "scripts/test-release231.py",
    "scripts/test-assets257.py",
    "scripts/test-tmpimage269.py",
    "scripts/test-status198.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH247-AUDIT.md",
    "HEALTH246-AUDIT.md",
    "PUSH295-AUDIT.md",
    "PUSH296-AUDIT.md",
    "SHAFIX97-AUDIT.md",
    "PHOTOREC46-AUDIT.md",
    "HANGSYNTH183-AUDIT.md",
    "RELEASE231-AUDIT.md",
    "ASSETS257-AUDIT.md",
    "TMPIMAGE269-AUDIT.md",
    "STATUS198-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "OVERALL PASS (0 fail)",
    "PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS remote-eq-HEAD remote=1c025a60d27608f4427fccb4072dd4f9fe483401 HEAD=1c025a60d27608f4427fccb4072dd4f9fe483401",
    "RESULT FAIL missing=['34848.464/40263.464/34862.464', '90108f5aabf8acbd276bb27956e3c9510a58f085', '90108f5a', '90108f5']",
    "RESULT FAIL: 9 checks failed",
    "RESULT FAIL (3 fails)",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH248-AUDIT.md"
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
