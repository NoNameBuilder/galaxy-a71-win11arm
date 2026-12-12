#!/usr/bin/env python3
"""HEALTH133 harness. Stdlib only, text tokens only.

default   validate HEALTH133-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (2): scripts/test-hangsynth97.py, scripts/test-status105.py"
NEEDLES = [
    "PASS: 10",
    "FAIL-STATE: 2",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 1",
    "TOTAL: 13",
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
    "FAIL-STATE harnesses (2): scripts/test-hangsynth97.py, scripts/test-status105.py",
    "TRANSIENT-RACE harnesses (0): (none)",
    "PASS11/ABSENT2-assets121,status105",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "FAIL remote-eq-HEAD remote=4eb0bd0302050585f76168a26bdf5b7940336770 HEAD=67566c6d297be3c4ddb700d1294692d533bcf411 COMMIT=4eb0bd0302050585f76168a26bdf5b7940336770",
    "PASS remote-eq-HEAD remote=329b31ec857478b29510eb0e336f76d547dc5f0b HEAD=329b31ec857478b29510eb0e336f76d547dc5f0b COMMIT=2833b38d51106d1894d5cb548f5fa50b9e0f9c24",
    "OVERALL FAIL (1 fail)",
    "OVERALL PASS (0 fail)",
    "OVERALL PASS",
    "RESULT PASS",
    "RESULT PASS 558/558",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT FAIL (5 fails)",
    "PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356",
    "- MISSING token: STOCKSESS20-AUDIT.md",
    "- MISSING token: DEVSESS20-FOLDED-SPEC-CURRENT-67566C6-STALE0-FLASH-STOP-UNCHANGED",
    "- MISSING token: DEVSESS20-AUDIT.md",
    "- MISSING token: test-devsess20.py",
    "- MISSING token: STOCKSESS19-FOLDED-SPEC-CURRENT-4EB0BD0-STALE0-FLASH-STOP-UNCHANGED",
    "- MISSING token: No `STALE` DEVSESS1 token to list",
    "- MISSING token: logs/phase-hangsynth96-*.log",
    "- MISSING token: 63367 B",
    "- MISSING token: 12895 B",
    "FAIL audit token missing: 'DELTA-ROWS: 1'",
    "FAIL audit token missing: 'scripts/test-release100.py'",
    "FAIL audit token missing: 'scripts/test-hangsynth94.py'",
    "FAIL audit token missing: 'scripts/test-pitgate17.py'",
    "FAIL source token missing PUSH194-AUDIT.md: '4eb0bd0302050585f76168a26bdf5b7940336770'",
    "live STOCKSESS18-AUDIT.md missing: No STALE token found — nothing to quote verbatim as stale",
    "live STOCKREADY17-AUDIT.md missing: No STALE token found — nothing to quote verbatim as stale",
    "live DEVSESS18-AUDIT.md missing: 010b8177d0ba24b3c1a23accaa5e1540a7774f51",
    "audit/harness-tail TRANSIENT-RACE — STOP, NO EDIT (SHAFIX53-68 pattern).",
    "seed: flipped count PASS: 10->8 rejected",
    "seed: flipped count PASS: 11->9 rejected",
    "seed: flipped count PASS: 9->7 rejected",
    "seed: flipped token TRANSIENT-RACE->TRANSIENTXXXX rejected",
    "ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected",
    "ok   seed: flipped CP-PRESENT: NO token rejected",
    "PASS",
    "scripts/test-health132.py",
    "scripts/test-health131.py",
    "scripts/test-push195.py",
    "scripts/test-push196.py",
    "scripts/test-stocksess20.py",
    "scripts/test-stockready19.py",
    "scripts/test-hangsynth97.py",
    "scripts/test-release103.py",
    "scripts/test-assets122.py",
    "scripts/test-tmpimage125.py",
    "scripts/test-status105.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix69.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH132-AUDIT.md",
    "HEALTH131-AUDIT.md",
    "PUSH195-AUDIT.md",
    "PUSH196-AUDIT.md",
    "STOCKSESS20-AUDIT.md",
    "STOCKREADY19-AUDIT.md",
    "STATUS105-AUDIT.md",
    "RELEASE103-AUDIT.md",
    "ASSETS122-AUDIT.md",
    "TMPIMAGE125-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX69-AUDIT.md",
    "HANGSYNTH97-AUDIT.md",
    "acpi/HANGSYNTH97-AUDIT.md",
    "scripts/test-hangsynth96.py",
    "acpi/HANGSYNTH96-AUDIT.md",
    "RELEASE102-AUDIT.md",
    "scripts/test-assets121.py",
    "ASSETS121-AUDIT.md",
    "scripts/test-tmpimage124.py",
    "TMPIMAGE124-AUDIT.md",
    "scripts/test-tmpimage123.py",
    "TMPIMAGE123-AUDIT.md",
    "scripts/test-tmpimage122.py",
    "TMPIMAGE122-AUDIT.md",
    "scripts/test-status104.py",
    "STATUS104-AUDIT.md",
    "scripts/test-stocksess19.py",
    "STOCKSESS19-AUDIT.md",
    "scripts/test-stockready18.py",
    "STOCKREADY18-AUDIT.md",
    "scripts/test-push194.py",
    "PUSH194-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH133-AUDIT.md"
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
