#!/usr/bin/env python3
"""test-shafix73.py — stdlib harness for SHAFIX73-AUDIT.md.

default   validate SHAFIX73-AUDIT.md (TRANSIENT-RACE verdict, HEALTH144
          rc2 lines verbatim, stable sha/size/mtime, rerun results).
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "TRANSIENT-RACE / audit-tail or HEAD-move, no edit (SHAFIX53-72 pattern)",
    "RESULT BLOCKED (audit missing)",
    "rc 2",
    "RESULT PASS",
    "8418d2bc6359b623c503d46559228c1565f6ea1f",
    "ee6509f2b4ad563c4187b2c5ebf3a6d566f79510",
    "3743d68059f27fbf5aa100456af5ce20189c97c27f2eab0896e349af012268f5",
    "0b620f3fa29928f36341a55c0a42df5ed72cbb262f735cfba939966fad89e7d7",
    "66d63467639e337246444d77e8c1f87eb5f1b00f87600fce52d7f40aa80aa3f3",
    "a0b444faec7050546d60664fa200dadb2b82acd5d3b3ee3314a3ac2a07da20db",
    "d604e56b5c782f656ddcc3fd57dbf4f213d3320c5cff9b7dc9705744830153cb",
    "28417 B",
    "15118 B",
    "16006 B",
    "219 B",
    "9014 B",
    "1797050075299904984",
    "1797050051527667518",
    "1797050151108662110",
    "1797050068654838607",
    "6645066377",
    "scripts/test-release116.py:96",
    "scripts/test-release116.py:145",
    "scripts/test-release116.py:146",
    "(volatile, printed not asserted)",
    'if not AUDIT.exists(): print("RESULT BLOCKED (audit missing)"); return 2',
    "TRANSIENT-RACE` flipped to `TRANSIENT-RACX",
    "tmp/phase-shafix73/",
    "SCRATCH_ABSENT_OK",
    "SHAFIX73-AUDIT.md",
    "scripts/test-shafix73.py",
    "logs/phase-shafix73-rerun1.log",
    "logs/phase-shafix73-rerun2.log",
    "logs/phase-shafix73-stable1.log",
    "logs/phase-shafix73-stable2.log",
    "logs/phase-shafix73-diag.log",
    "logs/phase-shafix73-prerun.log",
    "logs/phase-shafix73-poll.log",
    "logs/phase-shafix73-seed.log",
    "logs/phase-shafix73-postcleanup.log",
    "logs/phase-health144-test-release116.py.log",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "SHAFIX73-AUDIT.md"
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
