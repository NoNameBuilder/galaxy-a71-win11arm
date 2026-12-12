#!/usr/bin/env python3
"""HEALTH233 harness. Stdlib only, text tokens only.

default   validate HEALTH233-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 6",
    "FAIL-STATE: 2",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 4",
    "TOTAL: 13",
    "cf409d2e149c0891a872f258aa3ba640863dab27",
    "168450908fcc009dd38e9354535186e448ae90c5",
    "a054e7cbd894af1e6326720647ec171a6dc00c55",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (2): scripts/test-hangsynth174.py, scripts/test-assets242.py",
    "FAIL-STATE harnesses (2): scripts/test-hangsynth174.py, scripts/test-assets242.py",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (4): scripts/test-push286.py, scripts/test-push287.py, scripts/test-release216.py, scripts/test-tmpimage253.py",
    "PASS harnesses (6): scripts/test-health232.py, scripts/test-health231.py, scripts/test-shafix92.py, scripts/test-stockready47.py, scripts/test-status188.py, scripts/test-safety1.py",
    "PASS6/FAIL-STATE2/ABSENT4-push285,push286,release214,tmpimage252",
    "PASS6/FAIL-STATE2/ABSENT4-push286,push287,release216,tmpimage253",
    "PASS6 FAIL-STATE2 hangsynth173+assets241 ABSENT4",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "HEALTH232 hangsynth173+assets241 FAILs TRANSIENT-RACE per SHAFIX92 rc0 now",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "ok  live hangsynth173 PASS-live rc=0 PASS=True",
    "ok  live assets241 PASS-live rc=0 PASS=True",
    "RESULT FAIL: 1 checks failed",
    "FAIL MISSING token: e49d1e39c00f724de7ab3d487144a3ec11a6e409",
    "RESULT FAIL missing=['7317450752', '7317426176', '7317405696', '36814.128/42229.128/36828.128', '36814.006/42229.006/36828.006']",
    "snapshot-or-absent PRESENT: RELEASE214-AUDIT.md",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push286.py absent at turn",
    "ABSENT-SKIP scripts/test-push287.py absent at turn",
    "ABSENT-SKIP scripts/test-release216.py absent at turn",
    "ABSENT-SKIP scripts/test-tmpimage253.py absent at turn",
    "ok   seed: flipped count PASS: 6->5 rejected",
    "ok   seed: flipped count PASS: 7->6 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "STATUS188/RELEASE216/HANGSYNTH174/ASSETS242/TMPIMAGE253/STOCKREADY47/PUSH286",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health232.py",
    "scripts/test-health231.py",
    "scripts/test-push286.py",
    "scripts/test-push287.py",
    "scripts/test-shafix92.py",
    "scripts/test-stockready47.py",
    "scripts/test-hangsynth174.py",
    "scripts/test-release216.py",
    "scripts/test-assets242.py",
    "scripts/test-tmpimage253.py",
    "scripts/test-status188.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH232-AUDIT.md",
    "HEALTH231-AUDIT.md",
    "PUSH286-AUDIT.md",
    "PUSH287-AUDIT.md",
    "SHAFIX92-AUDIT.md",
    "STOCKREADY47-AUDIT.md",
    "HANGSYNTH174-AUDIT.md",
    "RELEASE216-AUDIT.md",
    "ASSETS242-AUDIT.md",
    "TMPIMAGE253-AUDIT.md",
    "STATUS188-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH233-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 6", "PASS: 5")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 6->5 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
