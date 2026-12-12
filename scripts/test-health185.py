#!/usr/bin/env python3
"""HEALTH185 harness. Stdlib only, text tokens only.

default   validate HEALTH185-AUDIT.md counts/HEAD/harness names.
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
    "49b2ba07352a89f295970abaac9808fe93c69c1d",
    "ceb62d36a35f3e13f57d17ab534cae2bcde97ac4",
    "43511cb63f493157bea60e95539d6c957073e8ad",
    "d7cae828732e1e0595b637fa171eeadd80a7375a",
    "1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (4): scripts/test-push247.py, scripts/test-push248.py, scripts/test-hangsynth140.py, scripts/test-assets190.py",
    "PASS8/ABSENT4-push246,push247,assets189,tmpimage196",
    "PASS8/ABSENT4-push247,push248,hangsynth140,assets190",
    "PASS8/FAIL-STATE0/ABSENT4-push246,push247,assets189,tmpimage196",
    "PASS8/FAIL-STATE0/ABSENT4-push247,push248,hangsynth140,assets190",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT passes=139 fails=0 scratch_absent=True",
    "RESULT passes=80 fails=0 scratch_absent=True",
    "OVERALL PASS",
    "RESULT PASS",
    "PASS hangsynth139: chain PASS-L5",
    "PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356",
    "SPEC-CURRENT",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push247.py absent at turn",
    "ABSENT-SKIP scripts/test-push248.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth140.py absent at turn",
    "ABSENT-SKIP scripts/test-assets190.py absent at turn",
    "rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits",
    "Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.",
    "seed: flipped count PASS: 8->3 rejected",
    "ok   seed: flipped count PASS: 8->3 rejected",
    "ok   seed: flipped count PASS: 6->3 rejected",
    "ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected",
    "ok   seed: flipped CP-PRESENT: NO token rejected",
    "PASS",
    "STATUS152/RELEASE166/HANGSYNTH140/ASSETS190/TMPIMAGE196/STOCKSESS34/PUSH245",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health184.py",
    "scripts/test-health183.py",
    "scripts/test-push247.py",
    "scripts/test-push248.py",
    "scripts/test-shafix83.py",
    "scripts/test-stocksess34.py",
    "scripts/test-hangsynth140.py",
    "scripts/test-release166.py",
    "scripts/test-assets190.py",
    "scripts/test-tmpimage196.py",
    "scripts/test-status152.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH184-AUDIT.md",
    "HEALTH183-AUDIT.md",
    "HEALTH182-AUDIT.md",
    "PUSH247-AUDIT.md",
    "PUSH248-AUDIT.md",
    "SHAFIX83-AUDIT.md",
    "STOCKSESS34-AUDIT.md",
    "HANGSYNTH140-AUDIT.md",
    "RELEASE166-AUDIT.md",
    "ASSETS190-AUDIT.md",
    "TMPIMAGE196-AUDIT.md",
    "STATUS152-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "scripts/test-push245.py",
    "PUSH245-AUDIT.md",
    "scripts/test-push246.py",
    "PUSH246-AUDIT.md",
    "scripts/test-phoneready33.py",
    "PHONEREADY33-AUDIT.md",
    "scripts/test-hangsynth139.py",
    "HANGSYNTH139-AUDIT.md",
    "scripts/test-release165.py",
    "RELEASE165-AUDIT.md",
    "scripts/test-assets189.py",
    "ASSETS189-AUDIT.md",
    "scripts/test-status151.py",
    "STATUS151-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH185-AUDIT.md"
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
