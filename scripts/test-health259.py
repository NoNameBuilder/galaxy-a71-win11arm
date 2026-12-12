#!/usr/bin/env python3
"""HEALTH259 harness. Stdlib only, text tokens only.

default   validate HEALTH259-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 6",
    "FAIL: 2",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 4",
    "TOTAL: 13",
    "31625b10a5c3c1c4945df1c90d28f764ba30c9ce",
    "954e2cfba64019f82c70ec0ead31e60fdf25ffc0",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (2): scripts/test-hangsynth190.py, scripts/test-release243.py",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (4): scripts/test-push303.py, scripts/test-stockready53.py, scripts/test-assets267.py, scripts/test-status204.py",
    "PASS harnesses (6): scripts/test-health258.py, scripts/test-health257.py, scripts/test-push302.py, scripts/test-shafix98.py, scripts/test-tmpimage280.py, scripts/test-safety1.py",
    "PASS8 FAIL0 ABSENT4",
    "PASS6 FAIL2 ABSENT4",
    "PASS8/FAIL0/ABSENT4",
    "PASS6/FAIL2/ABSENT4",
    "PASS6/FAIL2/ABSENT4-push303,stockready53,assets267,status204",
    "PASS8/FAIL0/ABSENT4-push302,push303,hangsynth190,tmpimage280",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "HEALTH258 HEAD start 31625b10a5c3c1c4945df1c90d28f764ba30c9ce",
    "ok  live assets260 PASS-live rc=0 PASS=True",
    "ok  live assets254 PASS-live rc=0 PASS=True",
    "ok  live status194 PASS-live rc=0 PASS=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS remote-eq-HEAD remote=954e2cfba64019f82c70ec0ead31e60fdf25ffc0 HEAD=954e2cfba64019f82c70ec0ead31e60fdf25ffc0 COMMIT=954e2cfba64019f82c70ec0ead31e60fdf25ffc0",
    "OVERALL PASS (0 fail)",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push303.py absent at turn",
    "ABSENT-SKIP scripts/test-stockready53.py absent at turn",
    "ABSENT-SKIP scripts/test-assets267.py absent at turn",
    "ABSENT-SKIP scripts/test-status204.py absent at turn",
    "RESULT FAIL: 9 checks failed",
    "FAIL MISSING token: PHOTOREC46-FOLDED-V186-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
    "FAIL MISSING token: PHONEREADY48-FOLDED-V186-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
    "FAIL MISSING token: OUTCOME-CURRENT",
    "FAIL MISSING token: 651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe",
    "FAIL MISSING token: CHANGED: 0",
    "FAIL MISSING token: UNCHANGED: 7",
    "FAIL MISSING token: 8472 B",
    "FAIL MISSING token: 7047 B",
    "FAIL MISSING token: logs/phase-devsess49-*",
    "RESULT BLOCKED (audit missing)",
    "IndentationError: expected an indented block after 'for' statement on line 29",
    "ok   seed: flipped count PASS: 6->5 rejected",
    "ok   seed: flipped count PASS: 8->7 rejected",
    "ok   seed: flipped count PASS: 7->6 rejected",
    "ok   seed: flipped count PASS: 5->4 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "STATUS204/RELEASE243/HANGSYNTH190/ASSETS267/TMPIMAGE280/STOCKREADY53/PUSH302",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health258.py",
    "scripts/test-health257.py",
    "scripts/test-push302.py",
    "scripts/test-push303.py",
    "scripts/test-shafix98.py",
    "scripts/test-stockready53.py",
    "scripts/test-hangsynth190.py",
    "scripts/test-release243.py",
    "scripts/test-assets267.py",
    "scripts/test-tmpimage280.py",
    "scripts/test-status204.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH258-AUDIT.md",
    "HEALTH257-AUDIT.md",
    "PUSH302-AUDIT.md",
    "PUSH303-AUDIT.md",
    "SHAFIX98-AUDIT.md",
    "STOCKREADY53-AUDIT.md",
    "HANGSYNTH190-AUDIT.md",
    "RELEASE243-AUDIT.md",
    "ASSETS267-AUDIT.md",
    "TMPIMAGE280-AUDIT.md",
    "STATUS204-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "RESULT FAIL missing=['34848.464/40263.464/34862.464', '90108f5aabf8acbd276bb27956e3c9510a58f085', '90108f5a', '90108f5']",
    "RESULT FAIL (3 fails)",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH259-AUDIT.md"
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
