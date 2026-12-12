#!/usr/bin/env python3
"""HEALTH188 harness. Stdlib only, text tokens only.

default   validate HEALTH188-AUDIT.md counts/HEAD/harness names.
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
    "eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef",
    "80fde4b4462bc844b062c417a60634980ff70c55",
    "ceb62d36a35f3e13f57d17ab534cae2bcde97ac4",
    "49b2ba07352a89f295970abaac9808fe93c69c1d",
    "43511cb63f493157bea60e95539d6c957073e8ad",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (4): scripts/test-push249.py, scripts/test-push250.py, scripts/test-hangsynth142.py, scripts/test-status155.py",
    "PASS10/ABSENT2-push249,push250",
    "PASS8/ABSENT4-push249,push250,hangsynth142,status155",
    "PASS10/FAIL-STATE0/ABSENT2-push249,push250",
    "PASS8/FAIL-STATE0/ABSENT4-push249,push250,hangsynth142,status155",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "RESULT PASS: 0 failure(s), 43 checks",
    "OVERALL PASS",
    "RESULT PASS",
    "RESULT passes=140 fails=0 scratch_absent=True",
    "PASS hangsynth141: chain PASS-L5, STOCKSESS34+PITGATE31 folded (DELTA-ROWS 2) closure words flash STOP unchanged, SPEC-CURRENT, residuals/tree/obsolete confirmed",
    "PASS hangsynth140: chain PASS-L5, PHONEREADY33+STOCKREADY36 folded (DELTA-ROWS 2) closure words flash STOP unchanged, RUNBOOK-CURRENT, residuals/tree/obsolete confirmed",
    "PASS hangsynth139: chain PASS-L5",
    "PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 26 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356",
    "SPEC-CURRENT",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push249.py absent at turn",
    "ABSENT-SKIP scripts/test-push250.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth142.py absent at turn",
    "ABSENT-SKIP scripts/test-status155.py absent at turn",
    "rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits",
    "Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.",
    "seed: flipped count PASS: 8->3 rejected",
    "ok   seed: flipped count PASS: 8->3 rejected",
    "ok   seed: flipped count PASS: 10->3 rejected",
    "ok   seed: flipped count PASS: 7->3 rejected",
    "ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "PASS",
    "STATUS155/RELEASE170/HANGSYNTH142/ASSETS193/TMPIMAGE200/PHONEREADY34/PUSH247",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health187.py",
    "scripts/test-health186.py",
    "scripts/test-push249.py",
    "scripts/test-push250.py",
    "scripts/test-shafix83.py",
    "scripts/test-phoneready34.py",
    "scripts/test-hangsynth142.py",
    "scripts/test-release170.py",
    "scripts/test-assets193.py",
    "scripts/test-tmpimage200.py",
    "scripts/test-status155.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH187-AUDIT.md",
    "HEALTH186-AUDIT.md",
    "HEALTH185-AUDIT.md",
    "PUSH249-AUDIT.md",
    "PUSH250-AUDIT.md",
    "PUSH247-AUDIT.md",
    "SHAFIX83-AUDIT.md",
    "PHONEREADY34-AUDIT.md",
    "PHONEREADY33-AUDIT.md",
    "scripts/test-phoneready33.py",
    "HANGSYNTH142-AUDIT.md",
    "RELEASE170-AUDIT.md",
    "ASSETS193-AUDIT.md",
    "TMPIMAGE200-AUDIT.md",
    "STATUS155-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "scripts/test-push247.py",
    "scripts/test-photorec32.py",
    "PHOTOREC32-AUDIT.md",
    "scripts/test-hangsynth141.py",
    "HANGSYNTH141-AUDIT.md",
    "scripts/test-release169.py",
    "RELEASE169-AUDIT.md",
    "scripts/test-assets192.py",
    "ASSETS192-AUDIT.md",
    "scripts/test-tmpimage199.py",
    "TMPIMAGE199-AUDIT.md",
    "scripts/test-status154.py",
    "STATUS154-AUDIT.md",
    "scripts/test-health185.py",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH188-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 8", "PASS: 3")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 8->3 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
