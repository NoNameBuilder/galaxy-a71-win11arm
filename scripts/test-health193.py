#!/usr/bin/env python3
"""HEALTH193 harness. Stdlib only, text tokens only.

default   validate HEALTH193-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 6",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 6",
    "TOTAL: 13",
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
    "ABSENT harnesses (6): scripts/test-push253.py, scripts/test-push254.py, scripts/test-hangsynth146.py, scripts/test-assets201.py, scripts/test-tmpimage207.py, scripts/test-status160.py",
    "PASS8 FAIL-STATE1 release174 ABSENT3-push252,push253,status158",
    "PASS8/FAIL-STATE1/ABSENT3-push253,push254,hangsynth145",
    "PASS6/ABSENT6-push253,push254,hangsynth146,assets201,tmpimage207,status160",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "HEALTH192 FAIL-STATE1 release174 was TRANSIENT-RACE per SHAFIX84 rc0 now; actual start governs",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "ok    live release174 PASS-live rc=0 RESULT PASS=True",
    "RESULT FAIL: 2 checks failed",
    "FAIL  token 'STATUS157-AUDIT.md' present",
    "FAIL  token 'RELEASE172-AUDIT.md' present",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "PASS hangsynth143: chain PASS-L5, PHOTOREC32+PHONEREADY34 folded (DELTA-ROWS 2) closure words flash STOP unchanged, PHOTO-CURRENT, residuals/tree/obsolete confirmed",
    "PASS PHASE_DIRS_EXCL_OWN 32 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356",
    "PHOTO-CURRENT",
    "SPEC-CURRENT",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push253.py absent at turn",
    "ABSENT-SKIP scripts/test-push254.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth146.py absent at turn",
    "ABSENT-SKIP scripts/test-assets201.py absent at turn",
    "ABSENT-SKIP scripts/test-tmpimage207.py absent at turn",
    "ABSENT-SKIP scripts/test-status160.py absent at turn",
    "rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits",
    "Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.",
    "seed: flipped count PASS: 6->3 rejected",
    "ok   seed: flipped count PASS: 6->3 rejected",
    "ok   seed: flipped count PASS: 8->3 rejected",
    "ok   seed: flipped count PASS: 9->3 rejected",
    "ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "PASS",
    "STATUS160/RELEASE176/HANGSYNTH146/ASSETS201/TMPIMAGE207/STOCKSESS36/PUSH253",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health192.py",
    "scripts/test-health191.py",
    "scripts/test-push253.py",
    "scripts/test-push254.py",
    "scripts/test-shafix84.py",
    "scripts/test-shafix83.py",
    "scripts/test-hangsynth146.py",
    "scripts/test-release176.py",
    "scripts/test-assets201.py",
    "scripts/test-tmpimage207.py",
    "scripts/test-status160.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH192-AUDIT.md",
    "HEALTH191-AUDIT.md",
    "HEALTH190-AUDIT.md",
    "PUSH251-AUDIT.md",
    "PUSH252-AUDIT.md",
    "PUSH253-AUDIT.md",
    "PUSH254-AUDIT.md",
    "SHAFIX84-AUDIT.md",
    "SHAFIX83-AUDIT.md",
    "HANGSYNTH146-AUDIT.md",
    "RELEASE176-AUDIT.md",
    "ASSETS201-AUDIT.md",
    "TMPIMAGE207-AUDIT.md",
    "STATUS160-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "scripts/test-push251.py",
    "scripts/test-push252.py",
    "scripts/test-health190.py",
    "scripts/test-release174.py",
    "RELEASE174-AUDIT.md",
    "scripts/test-release175.py",
    "RELEASE175-AUDIT.md",
    "scripts/test-assets198.py",
    "ASSETS198-AUDIT.md",
    "scripts/test-assets199.py",
    "ASSETS199-AUDIT.md",
    "scripts/test-assets200.py",
    "ASSETS200-AUDIT.md",
    "scripts/test-tmpimage204.py",
    "TMPIMAGE204-AUDIT.md",
    "scripts/test-tmpimage205.py",
    "TMPIMAGE205-AUDIT.md",
    "scripts/test-tmpimage206.py",
    "TMPIMAGE206-AUDIT.md",
    "scripts/test-status158.py",
    "STATUS158-AUDIT.md",
    "scripts/test-status159.py",
    "STATUS159-AUDIT.md",
    "scripts/test-hangsynth145.py",
    "HANGSYNTH145-AUDIT.md",
    "scripts/test-photorec33.py",
    "PHOTOREC33-AUDIT.md",
    "scripts/test-stocksess36.py",
    "STOCKSESS36-AUDIT.md",
    "scripts/test-stocksess35.py",
    "STOCKSESS35-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH193-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 6", "PASS: 3")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 6->3 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
