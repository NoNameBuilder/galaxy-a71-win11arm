#!/usr/bin/env python3
"""HEALTH250 harness. Stdlib only, text tokens only.

default   validate HEALTH250-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 6",
    "FAIL: 0",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 6",
    "TOTAL: 13",
    "e28abd0a2b9e58a7cf0b262728c19a219999fe2e",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (6): scripts/test-push297.py, scripts/test-push298.py, scripts/test-stockready51.py, scripts/test-hangsynth184.py, scripts/test-tmpimage272.py, scripts/test-status199.py",
    "PASS harnesses (6): scripts/test-health249.py, scripts/test-health248.py, scripts/test-shafix97.py, scripts/test-release233.py, scripts/test-assets258.py, scripts/test-safety1.py",
    "PASS6 FAIL0 ABSENT6",
    "PASS6/FAIL0/ABSENT6-push297,push298,stockready51,hangsynth184,tmpimage272,status199",
    "PASS6/FAIL0/ABSENT6-push296,push297,phoneready48,hangsynth184,assets258,tmpimage271",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "HEALTH249 HEAD e28abd0a2b9e58a7cf0b262728c19a219999fe2e stable PASS6/FAIL0/ABSENT6",
    "HEALTH249 HEAD e28abd0a2b9e58a7cf0b262728c19a219999fe2e stable PASS6/ABSENT6; actual start governs",
    "ok  live assets254 PASS-live rc=0 PASS=True",
    "ok  live status194 PASS-live rc=0 PASS=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push297.py absent at turn",
    "ABSENT-SKIP scripts/test-push298.py absent at turn",
    "ABSENT-SKIP scripts/test-stockready51.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth184.py absent at turn",
    "ABSENT-SKIP scripts/test-tmpimage272.py absent at turn",
    "ABSENT-SKIP scripts/test-status199.py absent at turn",
    "ok   seed: flipped count PASS: 6->5 rejected",
    "ok   seed: flipped count PASS: 7->6 rejected",
    "ok   seed: flipped count PASS: 8->7 rejected",
    "ok   seed: flipped count PASS: 9->8 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected",
    "ok   seed: flipped CP-PRESENT: NO token rejected",
    "STATUS199/RELEASE233/HANGSYNTH184/ASSETS258/TMPIMAGE272/STOCKREADY51/PUSH297",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health249.py",
    "scripts/test-health248.py",
    "scripts/test-push297.py",
    "scripts/test-push298.py",
    "scripts/test-shafix97.py",
    "scripts/test-stockready51.py",
    "scripts/test-hangsynth184.py",
    "scripts/test-release233.py",
    "scripts/test-assets258.py",
    "scripts/test-tmpimage272.py",
    "scripts/test-status199.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH249-AUDIT.md",
    "HEALTH248-AUDIT.md",
    "PUSH297-AUDIT.md",
    "PUSH298-AUDIT.md",
    "SHAFIX97-AUDIT.md",
    "STOCKREADY51-AUDIT.md",
    "HANGSYNTH184-AUDIT.md",
    "RELEASE233-AUDIT.md",
    "ASSETS258-AUDIT.md",
    "TMPIMAGE272-AUDIT.md",
    "STATUS199-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "RESULT FAIL missing=['34848.464/40263.464/34862.464', '90108f5aabf8acbd276bb27956e3c9510a58f085', '90108f5a', '90108f5']",
    "RESULT FAIL: 9 checks failed",
    "RESULT FAIL (3 fails)",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH250-AUDIT.md"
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
