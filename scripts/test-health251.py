#!/usr/bin/env python3
"""HEALTH251 harness. Stdlib only, text tokens only.

default   validate HEALTH251-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 5",
    "FAIL: 0",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 7",
    "TOTAL: 13",
    "1da7ca692e6807399931b205906b8fea4625cb73",
    "e28abd0a2b9e58a7cf0b262728c19a219999fe2e",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (7): scripts/test-push298.py, scripts/test-push299.py, scripts/test-stocksess50.py, scripts/test-hangsynth185.py, scripts/test-release235.py, scripts/test-assets260.py, scripts/test-status200.py",
    "PASS harnesses (5): scripts/test-health250.py, scripts/test-health249.py, scripts/test-shafix97.py, scripts/test-tmpimage273.py, scripts/test-safety1.py",
    "PASS5 FAIL0 ABSENT7",
    "PASS6 FAIL0 ABSENT6",
    "PASS5/FAIL0/ABSENT7-push298,push299,stocksess50,hangsynth185,release235,assets260,status200",
    "PASS6/FAIL0/ABSENT6-push297,push298,stockready51,hangsynth184,tmpimage272,status199",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "HEALTH250 HEAD e28abd0a2b9e58a7cf0b262728c19a219999fe2e stable PASS6/FAIL0/ABSENT6",
    "ok  live assets254 PASS-live rc=0 PASS=True",
    "ok  live status194 PASS-live rc=0 PASS=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push298.py absent at turn",
    "ABSENT-SKIP scripts/test-push299.py absent at turn",
    "ABSENT-SKIP scripts/test-stocksess50.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth185.py absent at turn",
    "ABSENT-SKIP scripts/test-release235.py absent at turn",
    "ABSENT-SKIP scripts/test-assets260.py absent at turn",
    "ABSENT-SKIP scripts/test-status200.py absent at turn",
    "PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356",
    "ok   seed: flipped count PASS: 5->4 rejected",
    "ok   seed: flipped count PASS: 6->5 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "STATUS200/RELEASE235/HANGSYNTH185/ASSETS260/TMPIMAGE273/STOCKSESS50/PUSH298",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health250.py",
    "scripts/test-health249.py",
    "scripts/test-push298.py",
    "scripts/test-push299.py",
    "scripts/test-shafix97.py",
    "scripts/test-stocksess50.py",
    "scripts/test-hangsynth185.py",
    "scripts/test-release235.py",
    "scripts/test-assets260.py",
    "scripts/test-tmpimage273.py",
    "scripts/test-status200.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH250-AUDIT.md",
    "HEALTH249-AUDIT.md",
    "PUSH298-AUDIT.md",
    "PUSH299-AUDIT.md",
    "SHAFIX97-AUDIT.md",
    "STOCKSESS50-AUDIT.md",
    "HANGSYNTH185-AUDIT.md",
    "RELEASE235-AUDIT.md",
    "ASSETS260-AUDIT.md",
    "TMPIMAGE273-AUDIT.md",
    "STATUS200-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH251-AUDIT.md"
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
