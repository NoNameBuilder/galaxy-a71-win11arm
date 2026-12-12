#!/usr/bin/env python3
"""HEALTH234 harness. Stdlib only, text tokens only.

default   validate HEALTH234-AUDIT.md counts/HEAD/harness names.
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
    "168450908fcc009dd38e9354535186e448ae90c5",
    "cf409d2e149c0891a872f258aa3ba640863dab27",
    "a054e7cbd894af1e6326720647ec171a6dc00c55",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (4): scripts/test-push287.py, scripts/test-push288.py, scripts/test-hangsynth175.py, scripts/test-release217.py",
    "PASS harnesses (8): scripts/test-health233.py, scripts/test-health232.py, scripts/test-shafix93.py, scripts/test-pitgate42.py, scripts/test-assets243.py, scripts/test-tmpimage254.py, scripts/test-status189.py, scripts/test-safety1.py",
    "PASS6/FAIL-STATE2/ABSENT4-push285,push286,release214,tmpimage252",
    "PASS6/FAIL-STATE2/ABSENT4-push286,push287,release216,tmpimage253",
    "PASS8/FAIL-STATE0/ABSENT4-push287,push288,hangsynth175,release217",
    "PASS6 FAIL-STATE2 hangsynth174+assets242 ABSENT4",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "HEALTH233 hangsynth174+assets242 FAILs TRANSIENT-RACE per SHAFIX93 rc0 now",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "ok  live hangsynth174 PASS-live rc=0 PASS=True",
    "ok  live assets242 PASS-live rc=0 PASS=True",
    "RESULT FAIL: 1 checks failed",
    "FAIL MISSING token: e49d1e39c00f724de7ab3d487144a3ec11a6e409",
    "RESULT FAIL missing=['7317450752', '7317426176', '7317405696', '36814.128/42229.128/36828.128', '36814.006/42229.006/36828.006']",
    "RESULT PASS: 0 failure(s), 58 checks",
    "RESULT PASS: 0 failure(s), 43 checks",
    "PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356",
    "RESULT PASS",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push287.py absent at turn",
    "ABSENT-SKIP scripts/test-push288.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth175.py absent at turn",
    "ABSENT-SKIP scripts/test-release217.py absent at turn",
    "ok   seed: flipped count PASS: 8->7 rejected",
    "ok   seed: flipped count PASS: 6->5 rejected",
    "ok   seed: flipped count PASS: 7->6 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "STATUS189/RELEASE217/HANGSYNTH175/ASSETS243/TMPIMAGE254/PITGATE42/PUSH287",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health233.py",
    "scripts/test-health232.py",
    "scripts/test-push287.py",
    "scripts/test-push288.py",
    "scripts/test-shafix93.py",
    "scripts/test-pitgate42.py",
    "scripts/test-hangsynth175.py",
    "scripts/test-release217.py",
    "scripts/test-assets243.py",
    "scripts/test-tmpimage254.py",
    "scripts/test-status189.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH233-AUDIT.md",
    "HEALTH232-AUDIT.md",
    "PUSH287-AUDIT.md",
    "PUSH288-AUDIT.md",
    "SHAFIX93-AUDIT.md",
    "PITGATE42-AUDIT.md",
    "HANGSYNTH175-AUDIT.md",
    "RELEASE217-AUDIT.md",
    "ASSETS243-AUDIT.md",
    "TMPIMAGE254-AUDIT.md",
    "STATUS189-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH234-AUDIT.md"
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
