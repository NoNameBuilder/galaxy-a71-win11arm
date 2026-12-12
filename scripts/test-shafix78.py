#!/usr/bin/env python3
"""test-shafix78.py — stdlib harness for SHAFIX78-AUDIT.md.

default   validate SHAFIX78-AUDIT.md (TRANSIENT-RACE verdict, HEALTH158
          rc1 TypeError/set lines verbatim, stable sha/size/mtime, reruns).
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "TRANSIENT-RACE / in-flight-edit, no edit (SHAFIX77 pattern)",
    "scripts/test-assets155.py",
    "FAIL {name} in audit :: missing {tok!r}",
    "FAIL tmp/{d} PRESENT in audit",
    "TypeError: cannot use 'set' as a set element (unhashable type: 'set')",
    "rc=1",
    'live = {{n for n in os.listdir(ROOT / "out") if n.endswith(".img")}}',
    'live = {n for n in os.listdir(ROOT / "out") if n.endswith(".img")}',
    "RESULT PASS 1116/1116",
    "ef72667ca6c1926331402b69b3ece30be2c56a0f",
    "2a64f82874cc876a5285328833c4f2f6d7e3f73a",
    "72c917523faf8b47b8747d8bbd94ea337f077c144ebc2584a2d88666d68f9dbf",
    "4bc08daf12a2291ba543d3f3c29b38dc87a6c79d44e95ebd5a63b14ae7645270",
    "ce6bc7fa7340ca2d5647d0674ca7877eec5e55b327d3bd861651833dec744077",
    "77f3a72a8f2476e4aa1c61aa5a57903ce9ad979f311bb724f617d57a1c196721",
    "f86d9b9914918538ef72c0c83c9c27b3c52c660d6dec757a5ae1dc15c287fe94",
    "6c7f59f67ab698b5429754e8c0255477a984916fb1ed226521cfd7c8884ae575",
    "42063 B",
    "41965 B",
    "52665 B",
    "19438 B",
    "26537 B",
    "59443 B",
    "1797052096861121506",
    "1797052083034861277",
    "1797052213538533121",
    "1797052095312344626",
    "1797052137063764427",
    "1548776880",
    "12277483349",
    "13826260229",
    "40202642921",
    "-98",
    '  File "/home/signalss/galaxy-a71-win11arm/scripts/test-assets155.py", line 81, in verify',
    "| scripts/test-assets155.py | 1 | FAIL {name} in audit :: missing {tok!r}; FAIL tmp/{d} PRESENT in audit; TypeError: cannot use 'set' as a set element (unhashable type: 'set') | logs/phase-health158-test-assets155.py.log |",
    "PASS: 8",
    "FAIL-STATE: 1",
    "ABSENT: 3",
    "tmp/phase-shafix78/",
    "SCRATCH_ABSENT_OK",
    "SHAFIX78-AUDIT.md",
    "scripts/test-shafix78.py",
    "logs/phase-shafix78-rerun1.log",
    "logs/phase-shafix78-rerun2.log",
    "logs/phase-shafix78-prerun.log",
    "logs/phase-shafix78-poll.log",
    "logs/phase-shafix78-seed.log",
    "logs/phase-shafix78-postcleanup.log",
    "logs/phase-shafix78-cleanup.log",
    "logs/phase-health158-test-assets155.py.log",
    "ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "SHAFIX78-AUDIT.md"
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
