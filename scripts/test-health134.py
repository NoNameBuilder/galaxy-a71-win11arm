#!/usr/bin/env python3
"""HEALTH134 harness. Stdlib only, text tokens only.

default   validate HEALTH134-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (0): (none)"
NEEDLES = [
    "PASS: 10",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 3",
    "TOTAL: 13",
    "3a13fea440d8c50295ae8aafbf9112c0821d7a5f",
    "24df06a69a2937cf9f18dbc8788b46e7671af0f1",
    "329b31ec857478b29510eb0e336f76d547dc5f0b",
    "2833b38d51106d1894d5cb548f5fa50b9e0f9c24",
    "afac6fd4f94dd2ead073879c58c213d6e3fff67b",
    "67566c6d297be3c4ddb700d1294692d533bcf411",
    "4eb0bd0302050585f76168a26bdf5b7940336770",
    "977939417929662d845c80a97eacc12ce922d913",
    "010b8177d0ba24b3c1a23accaa5e1540a7774f51",
    "734e6ab1271e2e0bb0a49171027612666fdbaa8d",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "PASS10/FAIL-STATE2-hangsynth97,status105/ABSENT1-push196",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "FAIL remote-eq-HEAD remote=4eb0bd0302050585f76168a26bdf5b7940336770 HEAD=67566c6d297be3c4ddb700d1294692d533bcf411 COMMIT=4eb0bd0302050585f76168a26bdf5b7940336770",
    "PASS remote-eq-HEAD remote=3a13fea440d8c50295ae8aafbf9112c0821d7a5f HEAD=3a13fea440d8c50295ae8aafbf9112c0821d7a5f COMMIT=24df06a69a2937cf9f18dbc8788b46e7671af0f1",
    "PASS remote-eq-HEAD remote=3a13fea440d8c50295ae8aafbf9112c0821d7a5f HEAD=3a13fea440d8c50295ae8aafbf9112c0821d7a5f COMMIT=3a13fea440d8c50295ae8aafbf9112c0821d7a5f",
    "OVERALL FAIL (1 fail)",
    "OVERALL PASS (0 fail)",
    "OVERALL PASS",
    "RESULT PASS",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS: 0 failure(s), 64 checks",
    "PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356",
    "audit/harness-tail TRANSIENT-RACE — STOP, NO EDIT (SHAFIX53-69 pattern),",
    "`scripts/test-status105.py`: TRANSIENT-RACE / HEAD-move, no edit.",
    "the HEALTH133 test log. Reruns rc0 twice on settled files.",
    "`scripts/test-hangsynth97.py`: TRANSIENT-RACE re HEALTH133, no edit.",
    "live PITGATE19 present but audit states carried PITGATE18",
    "status105 rc0 TRANSIENT",
    "hangsynth97 PITGATE19-successor intentional",
    "seed: flipped count PASS: 10->8 rejected",
    "seed: flipped count PASS: 11->9 rejected",
    "seed: flipped count PASS: 9->7 rejected",
    "seed: flipped token TRANSIENT-RACE->TRANSIENTXXXX rejected",
    "ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected",
    "ok   seed: flipped CP-PRESENT: NO token rejected",
    "PASS",
    "scripts/test-health133.py",
    "scripts/test-health132.py",
    "scripts/test-push197.py",
    "scripts/test-push198.py",
    "scripts/test-photorec19.py",
    "scripts/test-devsess21.py",
    "scripts/test-hangsynth99.py",
    "scripts/test-release105.py",
    "scripts/test-assets126.py",
    "scripts/test-tmpimage128.py",
    "scripts/test-status107.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix70.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH133-AUDIT.md",
    "HEALTH132-AUDIT.md",
    "PUSH197-AUDIT.md",
    "PUSH198-AUDIT.md",
    "PHOTOREC19-AUDIT.md",
    "DEVSESS21-AUDIT.md",
    "HANGSYNTH99-AUDIT.md",
    "acpi/HANGSYNTH99-AUDIT.md",
    "RELEASE105-AUDIT.md",
    "ASSETS126-AUDIT.md",
    "TMPIMAGE128-AUDIT.md",
    "STATUS107-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX70-AUDIT.md",
    "scripts/test-hangsynth98.py",
    "acpi/HANGSYNTH98-AUDIT.md",
    "scripts/test-hangsynth97.py",
    "acpi/HANGSYNTH97-AUDIT.md",
    "scripts/test-release103.py",
    "RELEASE103-AUDIT.md",
    "scripts/test-assets125.py",
    "ASSETS125-AUDIT.md",
    "scripts/test-assets122.py",
    "ASSETS122-AUDIT.md",
    "scripts/test-tmpimage127.py",
    "TMPIMAGE127-AUDIT.md",
    "scripts/test-tmpimage125.py",
    "TMPIMAGE125-AUDIT.md",
    "scripts/test-status106.py",
    "STATUS106-AUDIT.md",
    "scripts/test-status105.py",
    "STATUS105-AUDIT.md",
    "scripts/test-photorec18.py",
    "PHOTOREC18-AUDIT.md",
    "scripts/test-devsess20.py",
    "DEVSESS20-AUDIT.md",
    "scripts/test-push196.py",
    "PUSH196-AUDIT.md",
    "scripts/test-push192.py",
    "PUSH192-AUDIT.md",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH134-AUDIT.md"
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
