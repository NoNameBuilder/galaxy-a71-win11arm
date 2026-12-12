#!/usr/bin/env python3
"""HEALTH232 harness. Stdlib only, text tokens only.

default   validate HEALTH232-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 6",
    "FAIL-STATE: 2",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 4",
    "TOTAL: 13",
    "a054e7cbd894af1e6326720647ec171a6dc00c55",
    "e49d1e39c00f724de7ab3d487144a3ec11a6e409",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (2): scripts/test-hangsynth173.py, scripts/test-assets241.py",
    "FAIL-STATE harnesses (2): scripts/test-hangsynth173.py, scripts/test-assets241.py",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (4): scripts/test-push285.py, scripts/test-push286.py, scripts/test-release214.py, scripts/test-tmpimage252.py",
    "PASS harnesses (6): scripts/test-health231.py, scripts/test-health230.py, scripts/test-shafix91.py, scripts/test-photorec42.py, scripts/test-status187.py, scripts/test-safety1.py",
    "PASS7/FAIL-STATE2/ABSENT3-push285,assets240,status187",
    "PASS6/FAIL-STATE2/ABSENT4-push285,push286,release214,tmpimage252",
    "PASS7/FAIL-STATE2/ABSENT3",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "HEALTH231 push284+hangsynth172 FAILs were TRANSIENT-RACE per SHAFIX91 rc0 now",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "ok  live push284 PASS-live rc=0 PASS=True",
    "ok  live hangsynth172 PASS-live rc=0 PASS=True",
    "OVERALL PASS (0 fail)",
    "RESULT passes=86 fails=0 scratch_absent=True",
    "OVERALL PASS",
    "RESULT FAIL: 28 checks failed",
    "RESULT FAIL missing=['046a34b9228f93cce79e75a876f78657bfd7aa2c']",
    "FAIL MISSING token: DEVSESS44-or-absent",
    "FAIL MISSING token: STOCKREADY45-FOLDED-V169-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
    "FAIL MISSING token: STOCKSESS44-FOLDED-V169-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
    "FAIL MISSING token: PHOTOREC40-FOLDED-V168-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
    "FAIL MISSING token: PHONEREADY42-FOLDED-V168-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
    "FAIL MISSING token: version folded STOCKREADY45 at v169",
    "FAIL MISSING token: version folded STOCKSESS44 at v169",
    "FAIL MISSING token: version folded PHOTOREC40 at v168",
    "FAIL MISSING token: version folded PHONEREADY42 at v168",
    "FAIL MISSING token: 5052183091236757247c70d546acdd4816f83e7a",
    "FAIL MISSING token: b8c0526d6b57ea861315a1d973c8a16d2bd278f4",
    "FAIL MISSING token: STOCK-READY.md",
    "FAIL MISSING token: 48c0dff12bbf47398384741b8a6b48fd0dbf271b",
    "FAIL MISSING token: 812d238c0b2a8b1291003bcd96236df9684fac51",
    "FAIL MISSING token: 812d238",
    "FAIL MISSING token: BL-PRESENT: YES",
    "FAIL MISSING token: 50958440",
    "FAIL MISSING token: DL_CP_CSC_ANY_COUNT=0",
    "FAIL MISSING token: SLOT-ORDER-PROVEN",
    "FAIL MISSING token: VBMETA-PRESENT: YES",
    "FAIL MISSING token: vbmeta.img.lz4:3339",
    "FAIL MISSING token: Gate: bisect img 1517568 B must be \u2264 BOOT size else STOP",
    "FAIL MISSING token: not SPEC-STALE",
    "FAIL MISSING token: STOCKREADY45 effect",
    "FAIL MISSING token: STOCKSESS44 effect",
    "FAIL MISSING token: PHOTOREC40-folded-v168",
    "FAIL MISSING token: PHONEREADY42-folded-v168",
    "FAIL live DEVSESS44-AUDIT.md missing token: No STALE DEVSESS1 token to list",
    "snapshot-or-absent PRESENT: RELEASE213-AUDIT.md",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push285.py absent at turn",
    "ABSENT-SKIP scripts/test-push286.py absent at turn",
    "ABSENT-SKIP scripts/test-release214.py absent at turn",
    "ABSENT-SKIP scripts/test-tmpimage252.py absent at turn",
    "ok   seed: flipped count PASS: 6->5 rejected",
    "ok   seed: flipped count PASS: 7->6 rejected",
    "ok   seed: flipped count PASS: 8->7 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "STATUS187/RELEASE214/HANGSYNTH173/ASSETS241/TMPIMAGE252/PHOTOREC42/PUSH285",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health231.py",
    "scripts/test-health230.py",
    "scripts/test-push285.py",
    "scripts/test-push286.py",
    "scripts/test-shafix91.py",
    "scripts/test-photorec42.py",
    "scripts/test-hangsynth173.py",
    "scripts/test-release214.py",
    "scripts/test-assets241.py",
    "scripts/test-tmpimage252.py",
    "scripts/test-status187.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH231-AUDIT.md",
    "HEALTH230-AUDIT.md",
    "PUSH285-AUDIT.md",
    "PUSH286-AUDIT.md",
    "SHAFIX91-AUDIT.md",
    "PHOTOREC42-AUDIT.md",
    "HANGSYNTH173-AUDIT.md",
    "RELEASE214-AUDIT.md",
    "ASSETS241-AUDIT.md",
    "TMPIMAGE252-AUDIT.md",
    "STATUS187-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH232-AUDIT.md"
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
