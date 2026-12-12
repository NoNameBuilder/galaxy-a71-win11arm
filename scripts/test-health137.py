#!/usr/bin/env python3
"""HEALTH137 harness. Stdlib only, text tokens only.

default   validate HEALTH137-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (0): (none)"
NEEDLES = [
    "PASS: 8",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 5",
    "TOTAL: 13",
    "7239865004e928306c729bdf495ce47e1eb37e12",
    "6231dd3d31c28a9bc84118d822d6ab51a1738b3c",
    "96d31c0a3fe152080698bc9cd83d2ee00f9a65d2",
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
    "PASS8/ABSENT5-push200,stockready21,release108,assets128,tmpimage131",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "FAIL remote-eq-HEAD remote=4eb0bd0302050585f76168a26bdf5b7940336770 HEAD=67566c6d297be3c4ddb700d1294692d533bcf411 COMMIT=4eb0bd0302050585f76168a26bdf5b7940336770",
    "PASS remote-eq-HEAD remote=7239865004e928306c729bdf495ce47e1eb37e12 HEAD=7239865004e928306c729bdf495ce47e1eb37e12 COMMIT=7239865004e928306c729bdf495ce47e1eb37e12",
    "PASS remote-eq-HEAD remote=96d31c0a3fe152080698bc9cd83d2ee00f9a65d2 HEAD=96d31c0a3fe152080698bc9cd83d2ee00f9a65d2 COMMIT=96d31c0a3fe152080698bc9cd83d2ee00f9a65d2",
    "PASS remote-eq-HEAD remote=96d31c0a3fe152080698bc9cd83d2ee00f9a65d2 HEAD=96d31c0a3fe152080698bc9cd83d2ee00f9a65d2 COMMIT=3a13fea440d8c50295ae8aafbf9112c0821d7a5f",
    "PASS remote-eq-HEAD remote=3a13fea440d8c50295ae8aafbf9112c0821d7a5f HEAD=3a13fea440d8c50295ae8aafbf9112c0821d7a5f COMMIT=24df06a69a2937cf9f18dbc8788b46e7671af0f1",
    "OVERALL FAIL (1 fail)",
    "OVERALL PASS (0 fail)",
    "OVERALL PASS",
    "RESULT PASS",
    "RESULT PASS 656/656",
    "RESULT PASS: 0 failure(s), 43 checks",
    "PASS hangsynth101: chain PASS-L5, D101-01 DEVSESS21-carried no-new-devsess (DEVSESS22 ABSENT) flash STOP unchanged, residuals/tree/obsolete confirmed",
    "PASS hangsynth100: chain PASS-L5, D100-01 PITGATE19-folded flash STOP unchanged rc2 MATCH (newest pitgate folded), residuals/tree/obsolete confirmed",
    "PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 8 ZERO_PHASE_DIRS_LIVE 21 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356",
    "audit/harness-tail TRANSIENT-RACE — STOP, NO EDIT (SHAFIX53-69 pattern),",
    "`scripts/test-status105.py`: TRANSIENT-RACE / HEAD-move, no edit.",
    "the HEALTH133 test log. Reruns rc0 twice on settled files.",
    "`scripts/test-hangsynth97.py`: TRANSIENT-RACE re HEALTH133, no edit.",
    "live PITGATE19 present but audit states carried PITGATE18",
    "status105 rc0 TRANSIENT",
    "hangsynth97 PITGATE19-successor intentional",
    "seed: flipped count PASS: 8->6 rejected",
    "seed: flipped count PASS: 9->7 rejected",
    "seed: flipped count PASS: 10->8 rejected",
    "seed: flipped count PASS: 11->9 rejected",
    "seed: flipped token TRANSIENT-RACE->TRANSIENTXXXX rejected",
    "ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected",
    "ok   seed: flipped CP-PRESENT: NO token rejected",
    "PASS",
    "scripts/test-health136.py",
    "scripts/test-health135.py",
    "scripts/test-push200.py",
    "scripts/test-push201.py",
    "scripts/test-stocksess22.py",
    "scripts/test-stockready21.py",
    "scripts/test-hangsynth101.py",
    "scripts/test-release109.py",
    "scripts/test-assets129.py",
    "scripts/test-tmpimage131.py",
    "scripts/test-status109.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix70.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH136-AUDIT.md",
    "HEALTH135-AUDIT.md",
    "PUSH200-AUDIT.md",
    "PUSH201-AUDIT.md",
    "STOCKREADY21-AUDIT.md",
    "STOCKSESS22-AUDIT.md",
    "HANGSYNTH101-AUDIT.md",
    "acpi/HANGSYNTH101-AUDIT.md",
    "RELEASE109-AUDIT.md",
    "ASSETS129-AUDIT.md",
    "TMPIMAGE131-AUDIT.md",
    "STATUS109-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX70-AUDIT.md",
    "scripts/test-hangsynth100.py",
    "acpi/HANGSYNTH100-AUDIT.md",
    "scripts/test-hangsynth99.py",
    "HANGSYNTH99-AUDIT.md",
    "acpi/HANGSYNTH99-AUDIT.md",
    "scripts/test-release108.py",
    "RELEASE108-AUDIT.md",
    "scripts/test-release106.py",
    "RELEASE106-AUDIT.md",
    "scripts/test-release105.py",
    "RELEASE105-AUDIT.md",
    "scripts/test-release103.py",
    "RELEASE103-AUDIT.md",
    "scripts/test-assets128.py",
    "ASSETS128-AUDIT.md",
    "scripts/test-assets126.py",
    "ASSETS126-AUDIT.md",
    "scripts/test-assets125.py",
    "ASSETS125-AUDIT.md",
    "scripts/test-assets122.py",
    "ASSETS122-AUDIT.md",
    "scripts/test-tmpimage129.py",
    "TMPIMAGE129-AUDIT.md",
    "scripts/test-tmpimage128.py",
    "TMPIMAGE128-AUDIT.md",
    "scripts/test-tmpimage127.py",
    "TMPIMAGE127-AUDIT.md",
    "scripts/test-tmpimage125.py",
    "TMPIMAGE125-AUDIT.md",
    "scripts/test-status108.py",
    "STATUS108-AUDIT.md",
    "scripts/test-status107.py",
    "STATUS107-AUDIT.md",
    "scripts/test-status106.py",
    "STATUS106-AUDIT.md",
    "scripts/test-status105.py",
    "STATUS105-AUDIT.md",
    "scripts/test-stockready20.py",
    "STOCKREADY20-AUDIT.md",
    "scripts/test-stockready19.py",
    "STOCKREADY19-AUDIT.md",
    "scripts/test-phoneready21.py",
    "PHONEREADY21-AUDIT.md",
    "scripts/test-push199.py",
    "PUSH199-AUDIT.md",
    "scripts/test-push198.py",
    "PUSH198-AUDIT.md",
    "scripts/test-push197.py",
    "PUSH197-AUDIT.md",
    "scripts/test-health134.py",
    "HEALTH134-AUDIT.md",
    "scripts/test-health133.py",
    "HEALTH133-AUDIT.md",
    "scripts/test-health132.py",
    "HEALTH132-AUDIT.md",
    "scripts/test-push192.py",
    "PUSH192-AUDIT.md",
    "scripts/test-stocksess21.py",
    "STOCKSESS21-AUDIT.md",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH137-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 8", "PASS: 6")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 8->6 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
