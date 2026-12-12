#!/usr/bin/env python3
"""HEALTH197 harness. Stdlib only, text tokens only.

default   validate HEALTH197-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 9",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 3",
    "TOTAL: 13",
    "602e99cc7348bc19f929ecffda51e51e50c3ee0b",
    "284f6d29fdc953532a21600ef5806147f109bac4",
    "627871049c702d252f444767e810e6df7c1eb1ca",
    "f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2",
    "8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4",
    "8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e",
    "9e44f179874847c369589714d11e4745a37d5726",
    "21bbaf8a2caf9f324c745787262741a194301691",
    "159c2d4fe1cc7454448015c3d9ad5a972ec7b77b",
    "36925baae5644921d928475fb7de253ab37776fd",
    "ceb62d36a35f3e13f57d17ab534cae2bcde97ac4",
    "43511cb63f493157bea60e95539d6c957073e8ad",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (3): scripts/test-push257.py, scripts/test-push258.py, scripts/test-assets205.py",
    "PASS7/ABSENT5-push256,push257,hangsynth148,release180,tmpimage211",
    "PASS9/ABSENT3-push257,push258,assets205",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "HEALTH196 HEAD end 602e99cc; actual start governs",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "ok    live release174 PASS-live rc=0 RESULT PASS=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "OVERALL PASS",
    "RESULT passes=171 fails=0 scratch_absent=True",
    "PASS hangsynth148: chain PASS-L5, STOCKREADY38+STOCKSESS36 folded (DELTA-ROWS 2) closure words flash STOP unchanged, RUNBOOK-CURRENT, residuals/tree/obsolete confirmed",
    "PASS PHASE_DIRS_EXCL_OWN 32 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS hangsynth146: chain PASS-L5, PHOTOREC33 folded (DELTA-ROWS 1) closure words flash STOP unchanged, PHOTO-CURRENT, residuals/tree/obsolete confirmed",
    "PHOTO-CURRENT",
    "SPEC-CURRENT",
    "RUNBOOK-CURRENT",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push257.py absent at turn",
    "ABSENT-SKIP scripts/test-push258.py absent at turn",
    "ABSENT-SKIP scripts/test-assets205.py absent at turn",
    "seed: flipped count PASS: 9->3 rejected",
    "ok   seed: flipped count PASS: 9->3 rejected",
    "ok   seed: flipped count PASS: 7->3 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "PASS",
    "STATUS163/RELEASE181/HANGSYNTH148/ASSETS205/TMPIMAGE212/STOCKREADY39/PUSH257",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health196.py",
    "scripts/test-health195.py",
    "scripts/test-push257.py",
    "scripts/test-push258.py",
    "scripts/test-shafix84.py",
    "scripts/test-phoneready36.py",
    "scripts/test-hangsynth148.py",
    "scripts/test-release181.py",
    "scripts/test-assets205.py",
    "scripts/test-tmpimage212.py",
    "scripts/test-status163.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH196-AUDIT.md",
    "HEALTH195-AUDIT.md",
    "HEALTH194-AUDIT.md",
    "PUSH256-AUDIT.md",
    "PUSH257-AUDIT.md",
    "PUSH258-AUDIT.md",
    "SHAFIX84-AUDIT.md",
    "PHONEREADY36-AUDIT.md",
    "HANGSYNTH148-AUDIT.md",
    "RELEASE181-AUDIT.md",
    "ASSETS205-AUDIT.md",
    "TMPIMAGE212-AUDIT.md",
    "STATUS163-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "scripts/test-push256.py",
    "scripts/test-health194.py",
    "scripts/test-release180.py",
    "RELEASE180-AUDIT.md",
    "scripts/test-assets203.py",
    "ASSETS203-AUDIT.md",
    "scripts/test-tmpimage211.py",
    "TMPIMAGE211-AUDIT.md",
    "scripts/test-status162.py",
    "STATUS162-AUDIT.md",
    "scripts/test-photorec34.py",
    "PHOTOREC34-AUDIT.md",
    "scripts/test-stockready39.py",
    "STOCKREADY39-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH197-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 9", "PASS: 3")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 9->3 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
