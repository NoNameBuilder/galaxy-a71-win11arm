#!/usr/bin/env python3
"""HEALTH194 harness. Stdlib only, text tokens only.

default   validate HEALTH194-AUDIT.md counts/HEAD/harness names.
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
    "8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4",
    "f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2",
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
    "ABSENT harnesses (3): scripts/test-push254.py, scripts/test-push255.py, scripts/test-tmpimage208.py",
    "PASS6/ABSENT6-push253,push254,hangsynth146,assets201,tmpimage207,status160",
    "PASS9/ABSENT3-push254,push255,tmpimage208",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "HEALTH193 HEAD end 8c4651fc; actual start governs",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "ok    live release174 PASS-live rc=0 RESULT PASS=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS: 0 failure(s), 53 checks",
    "RESULT PASS",
    "PASS hangsynth146: chain PASS-L5, PHOTOREC33 folded (DELTA-ROWS 1) closure words flash STOP unchanged, PHOTO-CURRENT, residuals/tree/obsolete confirmed",
    "PASS hangsynth143: chain PASS-L5, PHOTOREC32+PHONEREADY34 folded (DELTA-ROWS 2) closure words flash STOP unchanged, PHOTO-CURRENT, residuals/tree/obsolete confirmed",
    "PHOTO-CURRENT",
    "SPEC-CURRENT",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push254.py absent at turn",
    "ABSENT-SKIP scripts/test-push255.py absent at turn",
    "ABSENT-SKIP scripts/test-tmpimage208.py absent at turn",
    "seed: flipped count PASS: 9->3 rejected",
    "ok   seed: flipped count PASS: 9->3 rejected",
    "ok   seed: flipped count PASS: 6->3 rejected",
    "ok   seed: flipped count PASS: 8->3 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "PASS",
    "STATUS160/RELEASE177/HANGSYNTH146/ASSETS201/TMPIMAGE208/PITGATE33/PUSH254",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health193.py",
    "scripts/test-health192.py",
    "scripts/test-push254.py",
    "scripts/test-push255.py",
    "scripts/test-shafix84.py",
    "scripts/test-pitgate33.py",
    "scripts/test-hangsynth146.py",
    "scripts/test-release177.py",
    "scripts/test-assets201.py",
    "scripts/test-tmpimage208.py",
    "scripts/test-status160.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH193-AUDIT.md",
    "HEALTH192-AUDIT.md",
    "HEALTH191-AUDIT.md",
    "PUSH253-AUDIT.md",
    "PUSH254-AUDIT.md",
    "PUSH255-AUDIT.md",
    "SHAFIX84-AUDIT.md",
    "SHAFIX83-AUDIT.md",
    "PITGATE33-AUDIT.md",
    "HANGSYNTH146-AUDIT.md",
    "RELEASE177-AUDIT.md",
    "RELEASE176-AUDIT.md",
    "ASSETS201-AUDIT.md",
    "TMPIMAGE208-AUDIT.md",
    "TMPIMAGE207-AUDIT.md",
    "STATUS160-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "scripts/test-push253.py",
    "scripts/test-push252.py",
    "scripts/test-shafix83.py",
    "scripts/test-health191.py",
    "scripts/test-release176.py",
    "scripts/test-release175.py",
    "scripts/test-tmpimage207.py",
    "scripts/test-tmpimage206.py",
    "scripts/test-status159.py",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH194-AUDIT.md"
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
