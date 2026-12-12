#!/usr/bin/env python3
"""HEALTH138 harness. Stdlib only, text tokens only.

default   validate HEALTH138-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (1): scripts/test-status110.py"
NEEDLES = [
    "PASS: 10",
    "FAIL-STATE: 1",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 2",
    "TOTAL: 13",
    "5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e",
    "6231dd3d31c28a9bc84118d822d6ab51a1738b3c",
    "7239865004e928306c729bdf495ce47e1eb37e12",
    "67566c6d297be3c4ddb700d1294692d533bcf411",
    "4eb0bd0302050585f76168a26bdf5b7940336770",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "FAIL-STATE harnesses (1): scripts/test-status110.py",
    "TRANSIENT-RACE harnesses (0): (none)",
    "PASS8/ABSENT5-push201,stocksess22,release109,assets129,status109",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "FAIL remote-eq-HEAD remote=4eb0bd0302050585f76168a26bdf5b7940336770 HEAD=67566c6d297be3c4ddb700d1294692d533bcf411 COMMIT=4eb0bd0302050585f76168a26bdf5b7940336770",
    "PASS remote-eq-HEAD remote=5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e HEAD=5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e COMMIT=6231dd3d31c28a9bc84118d822d6ab51a1738b3c",
    "PASS remote-eq-HEAD remote=7239865004e928306c729bdf495ce47e1eb37e12 HEAD=7239865004e928306c729bdf495ce47e1eb37e12 COMMIT=7239865004e928306c729bdf495ce47e1eb37e12",
    "OVERALL FAIL (1 fail)",
    "OVERALL PASS (0 fail)",
    "OVERALL PASS",
    "RESULT FAIL (3 fails)",
    "FAIL audit token missing: '329b31ec'",
    "FAIL audit token missing: '329b31e'",
    "FAIL audit token missing: '329b31ec857478b29510eb0e336f76d547dc5f0b'",
    "RESULT PASS",
    "RESULT PASS 777/777",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS: 0 failure(s), 69 checks",
    "RESULT passes=79 fails=0 scratch_absent=True",
    "PASS hangsynth102: chain PASS-L5, D102-01 STOCKSESS22-folded SPEC-CURRENT 7239865 flash STOP unchanged, residuals/tree/obsolete confirmed",
    "PASS hangsynth101: chain PASS-L5, D101-01 DEVSESS21-carried no-new-devsess (DEVSESS22 ABSENT) flash STOP unchanged, residuals/tree/obsolete confirmed",
    "audit/harness-tail TRANSIENT-RACE — STOP, NO EDIT (SHAFIX53-69 pattern),",
    "`scripts/test-status105.py`: TRANSIENT-RACE / HEAD-move, no edit.",
    "the HEALTH133 test log. Reruns rc0 twice on settled files.",
    "`scripts/test-hangsynth97.py`: TRANSIENT-RACE re HEALTH133, no edit.",
    "live PITGATE19 present but audit states carried PITGATE18",
    "status105 rc0 TRANSIENT",
    "hangsynth97 PITGATE19-successor intentional",
    "seed: flipped count PASS: 10->8 rejected",
    "seed: flipped count PASS: 8->6 rejected",
    "seed: flipped token TRANSIENT-RACE->TRANSIENTXXXX rejected",
    "PASS",
    "scripts/test-health137.py",
    "scripts/test-health136.py",
    "scripts/test-push201.py",
    "scripts/test-push202.py",
    "scripts/test-photorec20.py",
    "scripts/test-devsess22.py",
    "scripts/test-hangsynth102.py",
    "scripts/test-release110.py",
    "scripts/test-assets130.py",
    "scripts/test-tmpimage133.py",
    "scripts/test-status110.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix70.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH137-AUDIT.md",
    "HEALTH136-AUDIT.md",
    "PUSH201-AUDIT.md",
    "PUSH202-AUDIT.md",
    "PHOTOREC20-AUDIT.md",
    "DEVSESS22-AUDIT.md",
    "HANGSYNTH102-AUDIT.md",
    "acpi/HANGSYNTH102-AUDIT.md",
    "RELEASE110-AUDIT.md",
    "ASSETS130-AUDIT.md",
    "TMPIMAGE133-AUDIT.md",
    "STATUS110-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX70-AUDIT.md",
    "scripts/test-health135.py",
    "scripts/test-push200.py",
    "scripts/test-photorec19.py",
    "scripts/test-devsess21.py",
    "scripts/test-hangsynth101.py",
    "acpi/HANGSYNTH101-AUDIT.md",
    "scripts/test-release109.py",
    "RELEASE109-AUDIT.md",
    "scripts/test-assets129.py",
    "ASSETS129-AUDIT.md",
    "scripts/test-tmpimage131.py",
    "TMPIMAGE131-AUDIT.md",
    "scripts/test-status109.py",
    "STATUS109-AUDIT.md",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH138-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 10", "PASS: 8")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 10->8 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
