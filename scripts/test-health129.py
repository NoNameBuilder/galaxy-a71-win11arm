#!/usr/bin/env python3
"""HEALTH129 harness. Stdlib only, text tokens only.

default   validate HEALTH129-AUDIT.md counts/HEAD/harness names.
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
    "977939417929662d845c80a97eacc12ce922d913",
    "4eb0bd0302050585f76168a26bdf5b7940336770",
    "010b8177d0ba24b3c1a23accaa5e1540a7774f51",
    "734e6ab1271e2e0bb0a49171027612666fdbaa8d",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD",
    "PASS remote-eq-HEAD remote=977939417929662d845c80a97eacc12ce922d913 HEAD=977939417929662d845c80a97eacc12ce922d913 COMMIT=977939417929662d845c80a97eacc12ce922d913",
    "OVERALL PASS (0 fail)",
    "OVERALL PASS",
    "RESULT PASS",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT passes=131 fails=0 scratch_absent=True",
    "RESULT passes=81 fails=0 scratch_absent=True",
    "PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356",
    "live STOCKSESS18-AUDIT.md missing: No STALE token found — nothing to quote verbatim as stale",
    "live STOCKREADY17-AUDIT.md missing: No STALE token found — nothing to quote verbatim as stale",
    "live DEVSESS18-AUDIT.md missing: 010b8177d0ba24b3c1a23accaa5e1540a7774f51",
    "audit/harness-tail TRANSIENT-RACE — STOP, NO EDIT (SHAFIX53-68 pattern).",
    "seed: flipped count PASS: 8->6 rejected",
    "seed: flipped count PASS: 5->6 rejected",
    "seed: flipped token TRANSIENT-RACE->TRANSIENTXXXX rejected",
    "PASS",
    "scripts/test-health128.py",
    "scripts/test-health127.py",
    "scripts/test-push191.py",
    "scripts/test-push192.py",
    "scripts/test-phoneready19.py",
    "scripts/test-photorec17.py",
    "scripts/test-hangsynth92.py",
    "scripts/test-release98.py",
    "scripts/test-assets116.py",
    "scripts/test-tmpimage118.py",
    "scripts/test-status101.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix69.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH128-AUDIT.md",
    "HEALTH127-AUDIT.md",
    "PUSH191-AUDIT.md",
    "PUSH192-AUDIT.md",
    "PHONEREADY19-AUDIT.md",
    "PHOTOREC17-AUDIT.md",
    "HANGSYNTH92-AUDIT.md",
    "acpi/HANGSYNTH92-AUDIT.md",
    "RELEASE98-AUDIT.md",
    "ASSETS116-AUDIT.md",
    "TMPIMAGE118-AUDIT.md",
    "STATUS101-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX69-AUDIT.md",
    "scripts/test-hangsynth90.py",
    "HANGSYNTH90-AUDIT.md",
    "acpi/HANGSYNTH90-AUDIT.md",
    "scripts/test-release97.py",
    "RELEASE97-AUDIT.md",
    "scripts/test-assets115.py",
    "ASSETS115-AUDIT.md",
    "scripts/test-photorec16.py",
    "PHOTOREC16-AUDIT.md",
    "scripts/test-health126.py",
    "HEALTH126-AUDIT.md",
    "scripts/test-shafix68.py",
    "SHAFIX68-AUDIT.md",
    "scripts/test-tmpimage117.py",
    "scripts/test-status100.py",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH129-AUDIT.md"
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
