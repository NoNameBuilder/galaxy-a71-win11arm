#!/usr/bin/env python3
"""test-shafix77.py — stdlib harness for SHAFIX77-AUDIT.md.

default   validate SHAFIX77-AUDIT.md (TRANSIENT-RACE verdict, HEALTH153
          rc2 lines verbatim, stable sha/size/mtime, rerun results).
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "TRANSIENT-RACE / audit-tail, no edit (SHAFIX53-76 pattern)",
    "RESULT BLOCKED (audit missing)",
    "rc=2",
    "Traceback count: 0.",
    "RESULT PASS",
    "21075aadaf61351bb5a35ae4a086986483411e1b",
    "bcbf1c228261ab6d801f465857834df0e242101f551b86dc953dd08dc453b51f",
    "d087f06fbda65b7826b975051c7e8c0f98042597d5de680a6d372ff18dc36b51",
    "64bedc93c0b2941938b20c3193e918ec9e0e15075693c987cda4122ccbcf7574",
    "7da57bc5d151d9417a4ba3ea8b17ad99edc98e51be248c304e3016bee5073945",
    "e4c2a4fd360a664b4336f121b8f6fc06da015afd5ecd10f15033e33210280af8",
    "17387 B",
    "30781 B",
    "18056 B",
    "82 B",
    "10261 B",
    "1797051480859718673",
    "1797051544828849627",
    "1797051533196677941",
    "1797051490515236976",
    "1797051512259466081",
    "1797051541453604416",
    "54313612651",
    "11632171686",
    "32569383546",
    "3375245211",
    "9655518303",
    'if not AUDIT.exists(): print("RESULT BLOCKED (audit missing)"); return 2',
    "| scripts/test-release129.py | 2 | RESULT BLOCKED (audit missing) | logs/phase-health153-test-release129.py.log |",
    "PASS: 9",
    "FAIL-STATE: 1",
    "ABSENT: 2",
    "PRESENT 17387 B at turn/end probe (landed mid-sweep)",
    "tmp/phase-shafix77/",
    "SCRATCH_ABSENT_OK",
    "SHAFIX77-AUDIT.md",
    "scripts/test-shafix77.py",
    "logs/phase-shafix77-rerun1.log",
    "logs/phase-shafix77-rerun2.log",
    "logs/phase-shafix77-poll.log",
    "logs/phase-shafix77-seed.log",
    "logs/phase-shafix77-postcleanup.log",
    "logs/phase-shafix77-cleanup.log",
    "logs/phase-health153-test-release129.py.log",
    "ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "SHAFIX77-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    if validate(text.replace("TRANSIENT-RACE", "TRANSIENT-RACX")):
        print("ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected")
    else:
        print("FAIL seed: flipped token accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
