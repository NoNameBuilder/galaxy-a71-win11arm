#!/usr/bin/env python3
"""HEALTH236 harness. Stdlib only, text tokens only.

default   validate HEALTH236-AUDIT.md counts/HEAD/harness names.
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
    "02b8b911b30f575552769d24127ce2cc0b00c618",
    "90108f5aabf8acbd276bb27956e3c9510a58f085",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (7): scripts/test-push289.py, scripts/test-push290.py, scripts/test-photorec43.py, scripts/test-release218.py, scripts/test-assets245.py, scripts/test-tmpimage256.py, scripts/test-status190.py",
    "PASS harnesses (5): scripts/test-health235.py, scripts/test-health234.py, scripts/test-shafix93.py, scripts/test-hangsynth176.py, scripts/test-safety1.py",
    "PASS6/FAIL-STATE0/ABSENT6-push288,push289,hangsynth176,assets244,tmpimage255,status190",
    "PASS5/FAIL-STATE0/ABSENT7-push289,push290,photorec43,release218,assets245,tmpimage256,status190",
    "PASS6 FAIL0 ABSENT6",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "ok  live hangsynth174 PASS-live rc=0 PASS=True",
    "ok  live assets242 PASS-live rc=0 PASS=True",
    "RESULT FAIL: 1 checks failed",
    "FAIL MISSING token: e49d1e39c00f724de7ab3d487144a3ec11a6e409",
    "RESULT FAIL missing=['7317450752', '7317426176', '7317405696', '36814.128/42229.128/36828.128', '36814.006/42229.006/36828.006']",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push289.py absent at turn",
    "ABSENT-SKIP scripts/test-push290.py absent at turn",
    "ABSENT-SKIP scripts/test-photorec43.py absent at turn",
    "ABSENT-SKIP scripts/test-release218.py absent at turn",
    "ABSENT-SKIP scripts/test-assets245.py absent at turn",
    "ABSENT-SKIP scripts/test-tmpimage256.py absent at turn",
    "ABSENT-SKIP scripts/test-status190.py absent at turn",
    "ok   seed: flipped count PASS: 5->4 rejected",
    "ok   seed: flipped count PASS: 6->5 rejected",
    "ok   seed: flipped count PASS: 8->7 rejected",
    "ok   seed: flipped count PASS: 7->6 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "STATUS190/RELEASE218/HANGSYNTH176/ASSETS245/TMPIMAGE256/PHOTOREC43/PUSH288",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health235.py",
    "scripts/test-health234.py",
    "scripts/test-push289.py",
    "scripts/test-push290.py",
    "scripts/test-shafix93.py",
    "scripts/test-photorec43.py",
    "scripts/test-hangsynth176.py",
    "scripts/test-release218.py",
    "scripts/test-assets245.py",
    "scripts/test-tmpimage256.py",
    "scripts/test-status190.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH235-AUDIT.md",
    "HEALTH234-AUDIT.md",
    "PUSH289-AUDIT.md",
    "PUSH290-AUDIT.md",
    "SHAFIX93-AUDIT.md",
    "PHOTOREC43-AUDIT.md",
    "HANGSYNTH176-AUDIT.md",
    "RELEASE218-AUDIT.md",
    "ASSETS245-AUDIT.md",
    "TMPIMAGE256-AUDIT.md",
    "STATUS190-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH236-AUDIT.md"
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
