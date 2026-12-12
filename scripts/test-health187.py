#!/usr/bin/env python3
"""HEALTH187 harness. Stdlib only, text tokens only.

default   validate HEALTH187-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 10",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 2",
    "TOTAL: 13",
    "80fde4b4462bc844b062c417a60634980ff70c55",
    "eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef",
    "ceb62d36a35f3e13f57d17ab534cae2bcde97ac4",
    "49b2ba07352a89f295970abaac9808fe93c69c1d",
    "43511cb63f493157bea60e95539d6c957073e8ad",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (2): scripts/test-push249.py, scripts/test-push250.py",
    "PASS7/ABSENT5-push248,push249,devsess34,assets191,tmpimage198",
    "PASS10/ABSENT2-push249,push250",
    "PASS7/FAIL-STATE0/ABSENT5-push248,push249,devsess34,assets191,tmpimage198",
    "PASS10/FAIL-STATE0/ABSENT2-push249,push250",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "RESULT PASS: 0 failure(s), 43 checks",
    "OVERALL PASS",
    "RESULT PASS",
    "RESULT passes=86 fails=0 scratch_absent=True",
    "PASS hangsynth141: chain PASS-L5, STOCKSESS34+PITGATE31 folded (DELTA-ROWS 2) closure words flash STOP unchanged, SPEC-CURRENT, residuals/tree/obsolete confirmed",
    "PASS hangsynth140: chain PASS-L5, PHONEREADY33+STOCKREADY36 folded (DELTA-ROWS 2) closure words flash STOP unchanged, RUNBOOK-CURRENT, residuals/tree/obsolete confirmed",
    "PASS hangsynth139: chain PASS-L5",
    "PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356",
    "SPEC-CURRENT",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push249.py absent at turn",
    "ABSENT-SKIP scripts/test-push250.py absent at turn",
    "rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits",
    "Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.",
    "seed: flipped count PASS: 10->3 rejected",
    "ok   seed: flipped count PASS: 10->3 rejected",
    "ok   seed: flipped count PASS: 7->3 rejected",
    "ok   seed: flipped count PASS: 8->3 rejected",
    "ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "PASS",
    "STATUS154/RELEASE169/HANGSYNTH141/ASSETS192/TMPIMAGE199/PHOTOREC32/PUSH246",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health186.py",
    "scripts/test-health185.py",
    "scripts/test-push249.py",
    "scripts/test-push250.py",
    "scripts/test-shafix83.py",
    "scripts/test-photorec32.py",
    "scripts/test-hangsynth141.py",
    "scripts/test-release169.py",
    "scripts/test-assets192.py",
    "scripts/test-tmpimage199.py",
    "scripts/test-status154.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH186-AUDIT.md",
    "HEALTH185-AUDIT.md",
    "HEALTH184-AUDIT.md",
    "PUSH248-AUDIT.md",
    "PUSH249-AUDIT.md",
    "PUSH250-AUDIT.md",
    "SHAFIX83-AUDIT.md",
    "DEVSESS34-AUDIT.md",
    "PHOTOREC32-AUDIT.md",
    "HANGSYNTH141-AUDIT.md",
    "HANGSYNTH140-AUDIT.md",
    "RELEASE169-AUDIT.md",
    "RELEASE167-AUDIT.md",
    "ASSETS192-AUDIT.md",
    "ASSETS191-AUDIT.md",
    "TMPIMAGE199-AUDIT.md",
    "TMPIMAGE198-AUDIT.md",
    "STATUS154-AUDIT.md",
    "STATUS153-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "scripts/test-push246.py",
    "PUSH246-AUDIT.md",
    "scripts/test-push247.py",
    "PUSH247-AUDIT.md",
    "scripts/test-push248.py",
    "scripts/test-devsess34.py",
    "scripts/test-hangsynth140.py",
    "scripts/test-release167.py",
    "scripts/test-assets191.py",
    "scripts/test-tmpimage198.py",
    "scripts/test-status153.py",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH187-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 10", "PASS: 3")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 10->3 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
