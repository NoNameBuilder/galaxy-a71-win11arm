#!/usr/bin/env python3
"""HEALTH131 harness. Stdlib only, text tokens only.

default   validate HEALTH131-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (0): (none)"
NEEDLES = [
    "PASS: 9",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 4",
    "TOTAL: 13",
    "67566c6d297be3c4ddb700d1294692d533bcf411",
    "afac6fd4f94dd2ead073879c58c213d6e3fff67b",
    "4eb0bd0302050585f76168a26bdf5b7940336770",
    "977939417929662d845c80a97eacc12ce922d913",
    "010b8177d0ba24b3c1a23accaa5e1540a7774f51",
    "734e6ab1271e2e0bb0a49171027612666fdbaa8d",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "TRACE1-push192-remote-lag",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "FAIL remote-eq-HEAD remote=4eb0bd0302050585f76168a26bdf5b7940336770 HEAD=67566c6d297be3c4ddb700d1294692d533bcf411 COMMIT=4eb0bd0302050585f76168a26bdf5b7940336770",
    "PASS remote-eq-HEAD remote=67566c6d297be3c4ddb700d1294692d533bcf411 HEAD=67566c6d297be3c4ddb700d1294692d533bcf411 COMMIT=67566c6d297be3c4ddb700d1294692d533bcf411",
    "OVERALL FAIL (1 fail)",
    "OVERALL PASS (0 fail)",
    "OVERALL PASS",
    "RESULT PASS",
    "RESULT PASS: 0 failure(s), 64 checks",
    "RESULT PASS: 0 failure(s), 43 checks",
    "PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 8 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS hangsynth94: chain PASS-L5, D94-01 PITGATE18 FLASH-STOP 389B rc2 BOOT-SIZE-NOT-FOUND (version folded PITGATE18; PITGATE17 fallback STOP rc2 carried), STOCKSESS19/DEVSESS19/PITGATE17/STOCKSESS18 carried, RELEASE100/RELEASE99/RELEASE98 snapshot, residuals/tree/obsolete confirmed",
    "live STOCKSESS18-AUDIT.md missing: No STALE token found — nothing to quote verbatim as stale",
    "live STOCKREADY17-AUDIT.md missing: No STALE token found — nothing to quote verbatim as stale",
    "live DEVSESS18-AUDIT.md missing: 010b8177d0ba24b3c1a23accaa5e1540a7774f51",
    "audit/harness-tail TRANSIENT-RACE — STOP, NO EDIT (SHAFIX53-68 pattern).",
    "seed: flipped count PASS: 9->7 rejected",
    "seed: flipped count PASS: 7->5 rejected",
    "seed: flipped count PASS: 8->6 rejected",
    "seed: flipped count PASS: 5->6 rejected",
    "seed: flipped token TRANSIENT-RACE->TRANSIENTXXXX rejected",
    "ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected",
    "ok   seed: flipped CP-PRESENT: NO token rejected",
    "PASS",
    "scripts/test-health130.py",
    "scripts/test-health129.py",
    "scripts/test-push193.py",
    "scripts/test-push194.py",
    "scripts/test-photorec18.py",
    "scripts/test-devsess20.py",
    "scripts/test-hangsynth94.py",
    "scripts/test-release101.py",
    "scripts/test-assets119.py",
    "scripts/test-tmpimage121.py",
    "scripts/test-status103.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix69.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH130-AUDIT.md",
    "HEALTH129-AUDIT.md",
    "PUSH193-AUDIT.md",
    "PUSH194-AUDIT.md",
    "PHOTOREC18-AUDIT.md",
    "DEVSESS20-AUDIT.md",
    "HANGSYNTH94-AUDIT.md",
    "acpi/HANGSYNTH94-AUDIT.md",
    "RELEASE101-AUDIT.md",
    "ASSETS119-AUDIT.md",
    "TMPIMAGE121-AUDIT.md",
    "STATUS103-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX69-AUDIT.md",
    "scripts/test-hangsynth92.py",
    "acpi/HANGSYNTH92-AUDIT.md",
    "scripts/test-release100.py",
    "RELEASE100-AUDIT.md",
    "scripts/test-assets118.py",
    "ASSETS118-AUDIT.md",
    "scripts/test-tmpimage120.py",
    "TMPIMAGE120-AUDIT.md",
    "scripts/test-status101.py",
    "STATUS101-AUDIT.md",
    "scripts/test-photorec17.py",
    "PHOTOREC17-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH131-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 9", "PASS: 7")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 9->7 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
