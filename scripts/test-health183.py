#!/usr/bin/env python3
"""HEALTH183 harness. Stdlib only, text tokens only.

default   validate HEALTH183-AUDIT.md counts/HEAD/harness names.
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
    "43511cb63f493157bea60e95539d6c957073e8ad",
    "d7cae828732e1e0595b637fa171eeadd80a7375a",
    "1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (6): scripts/test-push245.py, scripts/test-push246.py, scripts/test-hangsynth139.py, scripts/test-release165.py, scripts/test-tmpimage195.py, scripts/test-status151.py",
    "PASS7/ABSENT5-push244,push245,hangsynth138,assets188,status150",
    "PASS6/ABSENT6-push245,push246,hangsynth139,release165,tmpimage195,status151",
    "PASS7/FAIL-STATE0/ABSENT5-push244,push245,hangsynth138,assets188,status150",
    "PASS6/FAIL-STATE0/ABSENT6-push245,push246,hangsynth139,release165,tmpimage195,status151",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT passes=80 fails=0 scratch_absent=True",
    "OVERALL PASS",
    "RESULT PASS",
    "HEAD_SHORT_LIVE 43511cb",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push245.py absent at turn",
    "ABSENT-SKIP scripts/test-push246.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth139.py absent at turn",
    "ABSENT-SKIP scripts/test-release165.py absent at turn",
    "ABSENT-SKIP scripts/test-tmpimage195.py absent at turn",
    "ABSENT-SKIP scripts/test-status151.py absent at turn",
    "rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits",
    "Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.",
    "seed: flipped count PASS: 6->3 rejected",
    "ok   seed: flipped count PASS: 6->3 rejected",
    "ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "PASS",
    "scripts/test-health182.py",
    "scripts/test-health181.py",
    "scripts/test-push245.py",
    "scripts/test-push246.py",
    "scripts/test-shafix83.py",
    "scripts/test-photorec31.py",
    "scripts/test-hangsynth139.py",
    "scripts/test-release165.py",
    "scripts/test-assets188.py",
    "scripts/test-tmpimage195.py",
    "scripts/test-status151.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH182-AUDIT.md",
    "HEALTH181-AUDIT.md",
    "PUSH245-AUDIT.md",
    "PUSH246-AUDIT.md",
    "SHAFIX83-AUDIT.md",
    "PHOTOREC31-AUDIT.md",
    "HANGSYNTH139-AUDIT.md",
    "RELEASE165-AUDIT.md",
    "ASSETS188-AUDIT.md",
    "TMPIMAGE195-AUDIT.md",
    "STATUS151-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "scripts/test-push243.py",
    "PUSH243-AUDIT.md",
    "scripts/test-health180.py",
    "HEALTH180-AUDIT.md",
    "scripts/test-devsess33.py",
    "DEVSESS33-AUDIT.md",
    "scripts/test-hangsynth138.py",
    "HANGSYNTH138-AUDIT.md",
    "scripts/test-release163.py",
    "RELEASE163-AUDIT.md",
    "scripts/test-tmpimage194.py",
    "TMPIMAGE194-AUDIT.md",
    "scripts/test-status150.py",
    "STATUS150-AUDIT.md",
    "scripts/test-push244.py",
    "PUSH244-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH183-AUDIT.md"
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
