#!/usr/bin/env python3
"""HEALTH164 harness. Stdlib only, text tokens only.

default   validate HEALTH164-AUDIT.md counts/HEAD/harness names.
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
    "178e77456dd6293acb52d7cb56d6aca2bd24464a",
    "74dc6b17baab25dfb168ef098eaaa00c2b8c5807",
    "ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8",
    "b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f",
    "e4a84422b318396791844ca5145c050a64f6d06d",
    "48d610439d81755b8c3f5e5fc09e04e59b72aecb",
    "ef72667ca6c1926331402b69b3ece30be2c56a0f",
    "2a64f82874cc876a5285328833c4f2f6d7e3f73a",
    "debe2b90149ce9f3cb9ed2e55775b64c36700bc6",
    "e276c21e949809d542cccb3b30e7c306f558fbc9",
    "15978e1ad645d28ea456b66d77dfd1746214739e",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (4): scripts/test-push227.py, scripts/test-hangsynth125.py, scripts/test-assets165.py, scripts/test-status136.py",
    "PASS7/FAIL1/ABSENT4-push225,push226,hangsynth123,assets163",
    "PASS8/FAIL0/ABSENT4-push227,hangsynth125,assets165,status136",
    "PASS7/ABSENT4-push225,push226,hangsynth123,assets163",
    "PASS8/ABSENT4-push227,hangsynth125,assets165,status136",
    "PASS7/FAIL-STATE1-release142/ABSENT4",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS: 0 failure(s), 89 checks",
    "OVERALL PASS (0 fail)",
    "PASS remote-eq-HEAD remote=178e77456dd6293acb52d7cb56d6aca2bd24464a HEAD=178e77456dd6293acb52d7cb56d6aca2bd24464a COMMIT=178e77456dd6293acb52d7cb56d6aca2bd24464a",
    "RESULT PASS",
    "PASS PHASE_DIRS_EXCL_OWN 33 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 26 STALE_CANDIDATE_COUNT 0 1366644356",
    "scripts/test-release142.py`: TRANSIENT-RACE / in-flight-edit, no edit (SHAFIX53-79 pattern)",
    "rc0x2 TRANSIENT-RACE in-flight, no edits",
    "Decision: rc0×2 now → TRANSIENT-RACE/audit-tail, NO edits to subject harness/audit.",
    "Traceback count: 0",
    "FAIL  token 'tmp/phase-release141/' present",
    "FAIL  token 'test-release141' present",
    "FAIL  token 'RELEASE140' present",
    "FAIL  token 'STOCKSESS28' present",
    "FAIL  token 'PHONEREADY28' present",
    "ABSENT-SKIP scripts/test-push227.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth125.py absent at turn",
    "ABSENT-SKIP scripts/test-assets165.py absent at turn",
    "ABSENT-SKIP scripts/test-status136.py absent at turn",
    "seed: flipped count PASS: 8->6 rejected",
    "ok   seed: flipped count PASS: 8->6 rejected",
    "ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "ok   seed: flipped count PASS: 7->5 rejected",
    "PASS",
    "scripts/test-health163.py",
    "scripts/test-health162.py",
    "scripts/test-push226.py",
    "scripts/test-push227.py",
    "scripts/test-shafix80.py",
    "scripts/test-devsess29.py",
    "scripts/test-hangsynth125.py",
    "scripts/test-release143.py",
    "scripts/test-assets165.py",
    "scripts/test-tmpimage172.py",
    "scripts/test-status136.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH163-AUDIT.md",
    "HEALTH162-AUDIT.md",
    "PUSH226-AUDIT.md",
    "PUSH227-AUDIT.md",
    "SHAFIX80-AUDIT.md",
    "DEVSESS29-AUDIT.md",
    "HANGSYNTH125-AUDIT.md",
    "RELEASE143-AUDIT.md",
    "ASSETS165-AUDIT.md",
    "TMPIMAGE172-AUDIT.md",
    "STATUS136-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "HEALTH161-AUDIT.md",
    "scripts/test-health161.py",
    "PUSH225-AUDIT.md",
    "scripts/test-push225.py",
    "SHAFIX79-AUDIT.md",
    "scripts/test-shafix79.py",
    "STOCKSESS29-AUDIT.md",
    "scripts/test-stocksess29.py",
    "HANGSYNTH123-AUDIT.md",
    "scripts/test-hangsynth123.py",
    "RELEASE142-AUDIT.md",
    "scripts/test-release142.py",
    "ASSETS163-AUDIT.md",
    "scripts/test-assets163.py",
    "TMPIMAGE170-AUDIT.md",
    "scripts/test-tmpimage170.py",
    "STATUS134-AUDIT.md",
    "scripts/test-status134.py",
    "SHAFIX71-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH164-AUDIT.md"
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
