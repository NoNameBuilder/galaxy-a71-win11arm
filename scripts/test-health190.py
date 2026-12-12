#!/usr/bin/env python3
"""HEALTH190 harness. Stdlib only, text tokens only.

default   validate HEALTH190-AUDIT.md counts/HEAD/harness names.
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
    "159c2d4fe1cc7454448015c3d9ad5a972ec7b77b",
    "36925baae5644921d928475fb7de253ab37776fd",
    "eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef",
    "80fde4b4462bc844b062c417a60634980ff70c55",
    "ceb62d36a35f3e13f57d17ab534cae2bcde97ac4",
    "43511cb63f493157bea60e95539d6c957073e8ad",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (3): scripts/test-push251.py, scripts/test-push252.py, scripts/test-status157.py",
    "PASS9/ABSENT3-push250,push251,status156",
    "PASS9/ABSENT3-push251,push252,status157",
    "PASS9/FAIL-STATE0/ABSENT3-push250,push251,status156",
    "PASS9/FAIL-STATE0/ABSENT3-push251,push252,status157",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS: 0 failure(s), 53 checks",
    "RESULT PASS",
    "PASS hangsynth143: chain PASS-L5, PHOTOREC32+PHONEREADY34 folded (DELTA-ROWS 2) closure words flash STOP unchanged, PHOTO-CURRENT, residuals/tree/obsolete confirmed",
    "PASS hangsynth142: chain PASS-L5, DEVSESS34 folded (DELTA-ROWS 1) closure words flash STOP unchanged, SPEC-CURRENT, residuals/tree/obsolete confirmed",
    "PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356",
    "PHOTO-CURRENT",
    "SPEC-CURRENT",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push251.py absent at turn",
    "ABSENT-SKIP scripts/test-push252.py absent at turn",
    "ABSENT-SKIP scripts/test-status157.py absent at turn",
    "rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits",
    "Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.",
    "seed: flipped count PASS: 9->3 rejected",
    "ok   seed: flipped count PASS: 9->3 rejected",
    "ok   seed: flipped count PASS: 8->3 rejected",
    "ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "PASS",
    "STATUS157/RELEASE172/HANGSYNTH143/ASSETS196/TMPIMAGE202/PITGATE32/PUSH249",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health189.py",
    "scripts/test-health188.py",
    "scripts/test-push251.py",
    "scripts/test-push252.py",
    "scripts/test-shafix83.py",
    "scripts/test-pitgate32.py",
    "scripts/test-hangsynth143.py",
    "scripts/test-release172.py",
    "scripts/test-assets196.py",
    "scripts/test-tmpimage202.py",
    "scripts/test-status157.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH189-AUDIT.md",
    "HEALTH188-AUDIT.md",
    "HEALTH187-AUDIT.md",
    "PUSH251-AUDIT.md",
    "PUSH252-AUDIT.md",
    "PUSH249-AUDIT.md",
    "SHAFIX83-AUDIT.md",
    "PITGATE32-AUDIT.md",
    "HANGSYNTH143-AUDIT.md",
    "RELEASE172-AUDIT.md",
    "ASSETS196-AUDIT.md",
    "TMPIMAGE202-AUDIT.md",
    "STATUS157-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "scripts/test-push249.py",
    "scripts/test-health187.py",
    "scripts/test-release171.py",
    "RELEASE171-AUDIT.md",
    "scripts/test-assets195.py",
    "ASSETS195-AUDIT.md",
    "scripts/test-tmpimage201.py",
    "TMPIMAGE201-AUDIT.md",
    "scripts/test-status156.py",
    "STATUS156-AUDIT.md",
    "scripts/test-hangsynth142.py",
    "HANGSYNTH142-AUDIT.md",
    "scripts/test-pitgate31.py",
    "PITGATE31-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH190-AUDIT.md"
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
