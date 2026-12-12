#!/usr/bin/env python3
"""HEALTH132 harness. Stdlib only, text tokens only.

default   validate HEALTH132-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (0): (none)"
NEEDLES = [
    "PASS: 11",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 2",
    "TOTAL: 13",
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
    "PASS9/ABSENT4-push194,photorec18,release101,assets119",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "FAIL remote-eq-HEAD remote=4eb0bd0302050585f76168a26bdf5b7940336770 HEAD=67566c6d297be3c4ddb700d1294692d533bcf411 COMMIT=4eb0bd0302050585f76168a26bdf5b7940336770",
    "PASS remote-eq-HEAD remote=2833b38d51106d1894d5cb548f5fa50b9e0f9c24 HEAD=2833b38d51106d1894d5cb548f5fa50b9e0f9c24 COMMIT=afac6fd4f94dd2ead073879c58c213d6e3fff67b",
    "PASS remote-eq-HEAD remote=2833b38d51106d1894d5cb548f5fa50b9e0f9c24 HEAD=2833b38d51106d1894d5cb548f5fa50b9e0f9c24 COMMIT=2833b38d51106d1894d5cb548f5fa50b9e0f9c24",
    "OVERALL FAIL (1 fail)",
    "OVERALL PASS (0 fail)",
    "OVERALL PASS",
    "RESULT PASS",
    "RESULT PASS: 0 failure(s), 43 checks",
    "PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS hangsynth96: chain PASS-L5, D96-01 STOCKSESS19-carried SPEC-CURRENT 4eb0bd0 STALE0 flash STOP unchanged (STOCKSESS20 absent, no new stocksess), residuals/tree/obsolete confirmed",
    "live STOCKSESS18-AUDIT.md missing: No STALE token found — nothing to quote verbatim as stale",
    "live STOCKREADY17-AUDIT.md missing: No STALE token found — nothing to quote verbatim as stale",
    "live DEVSESS18-AUDIT.md missing: 010b8177d0ba24b3c1a23accaa5e1540a7774f51",
    "audit/harness-tail TRANSIENT-RACE — STOP, NO EDIT (SHAFIX53-68 pattern).",
    "seed: flipped count PASS: 11->9 rejected",
    "seed: flipped count PASS: 9->7 rejected",
    "seed: flipped count PASS: 7->5 rejected",
    "seed: flipped count PASS: 8->6 rejected",
    "seed: flipped count PASS: 5->6 rejected",
    "seed: flipped token TRANSIENT-RACE->TRANSIENTXXXX rejected",
    "ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected",
    "ok   seed: flipped CP-PRESENT: NO token rejected",
    "PASS",
    "scripts/test-health131.py",
    "scripts/test-health130.py",
    "scripts/test-push194.py",
    "scripts/test-push195.py",
    "scripts/test-stockready19.py",
    "scripts/test-phoneready20.py",
    "scripts/test-hangsynth96.py",
    "scripts/test-release102.py",
    "scripts/test-assets121.py",
    "scripts/test-tmpimage124.py",
    "scripts/test-status105.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix69.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH131-AUDIT.md",
    "HEALTH130-AUDIT.md",
    "PUSH194-AUDIT.md",
    "PUSH195-AUDIT.md",
    "STOCKREADY19-AUDIT.md",
    "PHONEREADY20-AUDIT.md",
    "STATUS105-AUDIT.md",
    "RELEASE102-AUDIT.md",
    "ASSETS121-AUDIT.md",
    "TMPIMAGE124-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX69-AUDIT.md",
    "HANGSYNTH96-AUDIT.md",
    "acpi/HANGSYNTH96-AUDIT.md",
    "scripts/test-hangsynth95.py",
    "acpi/HANGSYNTH95-AUDIT.md",
    "scripts/test-hangsynth94.py",
    "acpi/HANGSYNTH94-AUDIT.md",
    "RELEASE101-AUDIT.md",
    "scripts/test-assets120.py",
    "ASSETS120-AUDIT.md",
    "scripts/test-assets119.py",
    "ASSETS119-AUDIT.md",
    "scripts/test-tmpimage123.py",
    "TMPIMAGE123-AUDIT.md",
    "scripts/test-tmpimage122.py",
    "TMPIMAGE122-AUDIT.md",
    "scripts/test-tmpimage121.py",
    "TMPIMAGE121-AUDIT.md",
    "scripts/test-status104.py",
    "STATUS104-AUDIT.md",
    "scripts/test-status103.py",
    "STATUS103-AUDIT.md",
    "scripts/test-phoneready19.py",
    "PHONEREADY19-AUDIT.md",
    "scripts/test-stockready18.py",
    "STOCKREADY18-AUDIT.md",
    "scripts/test-push193.py",
    "PUSH193-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH132-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 11", "PASS: 9")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 11->9 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
