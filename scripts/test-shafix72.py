#!/usr/bin/env python3
"""test-shafix72.py — stdlib harness for SHAFIX72-AUDIT.md.

default   validate SHAFIX72-AUDIT.md (TRANSIENT-RACE verdict, HEALTH141
          FAIL lines verbatim, stable sha/size/mtime, rerun results).
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "TRANSIENT-RACE / audit-tail or HEAD-move, no edit (SHAFIX53-71 pattern)",
    "FAIL  token 'STALE: 0' present",
    "FAIL  token '3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb' present",
    "FAIL  token 'tmp/phase-release112/' present",
    "FAIL  token 'test-release112' present",
    "FAIL  token 'RELEASE111' present",
    "RESULT FAIL: 5 checks failed",
    "RESULT FAIL: 1 checks failed",
    "RESULT PASS",
    "ae81de85c30e2a5265484745f43c100df4dfb82a",
    "455ac0a32fe78e7f2d379f28f5c4575b286f9230",
    "f9858127394985ee74f400985ae1ec4e65b7f6601a9b4f87c959727a8363cca3",
    "2b6307a169340fda41670b5db3c95bd669f4071ca627fe2d978046ce5ac42f58",
    "7cacc1370687693967fa41b9655ce6e6d3c720b5f6596f04b6f199c66bf4f47f",
    "d0139ce0653d3d5706d85dfe2f8e6723eb2e2cecd081a4484ead9322e9726b3f",
    "15645 B",
    "28009 B",
    "14969 B",
    "9062 B",
    "15710 B",
    "27991 B",
    "1797049748494638003",
    "1797049734996502926",
    "1797049698458137213",
    "1797049681734969794",
    "1797049748503638093",
    "1797049748766640725",
    "scripts/test-release113.py:22",
    "scripts/test-release113.py:36-37",
    "scripts/test-release113.py:149",
    "scripts/test-release113.py:102",
    "TRANSIENT-RACE` flipped to `TRANSIENT-RACX",
    "tmp/phase-shafix72/",
    "SCRATCH_ABSENT_OK",
    "SHAFIX72-AUDIT.md",
    "scripts/test-shafix72.py",
    "logs/phase-shafix72-rerun1.log",
    "logs/phase-shafix72-rerun2.log",
    "logs/phase-shafix72-stable1.log",
    "logs/phase-shafix72-stable2.log",
    "logs/phase-shafix72-diag.log",
    "logs/phase-shafix72-prerun.log",
    "logs/phase-shafix72-poll.log",
    "logs/phase-shafix72-seed.log",
    "logs/phase-shafix72-postcleanup.log",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "SHAFIX72-AUDIT.md"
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
