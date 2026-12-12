#!/usr/bin/env python3
"""test-shafix82.py — stdlib harness for SHAFIX82-AUDIT.md.

default   validate SHAFIX82-AUDIT.md (TRANSIENT-RACE verdict, HEALTH166
          rc1 MISSING verbatim, stable sha/size/mtime, reruns).
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "TRANSIENT-RACE / audit-tail, no edit (SHAFIX53-81 pattern)",
    "Decision: rc0×2 now → TRANSIENT-RACE/audit-tail, NO edits to subject harness/audit.",
    "scripts/test-hangsynth126.py",
    " - MISSING token: version folded PITGATE26",
    " - MISSING token: acpi/RELEASE145-AUDIT.md",
    "| scripts/test-hangsynth126.py | 1 | MISSING token: version folded PITGATE26; MISSING token: acpi/RELEASE145-AUDIT.md | logs/phase-health166-test-hangsynth126.py.log |",
    "FAIL",
    "PASS hangsynth126: chain PASS-L5",
    "67187280a58b5349dda8b4e67b6e7c73b024ab10",
    "40d57714f1b59f7132a9eba0db8d054095780421",
    "4804f844de3c8212d40db0f3c7d61a9f36a9500ffa4e9d8c468761ea7b03ef40",
    "bf2c1b5a216ce9ed5f62e08c8c8493bbbc026993e8f483940fe9611159fcbc0d",
    "24b9e9a991dc218d6e69d061055d70029fc8780ec1bbf7c533f319e50bfe82eb",
    "16f54598bcb941b8d6174c8924ce33cb9f62efbf779edb7c8bc66669ce4a1bb6",
    "d88bb2b011c2e5cef782d64d9fefdb3cb2ee48f3e5ef20035127e5f9c347b268",
    "17e80c8a6318b99db8c933c6bfcc0b6fb075b77f0e36a7878f70bf7e2f5dfd2f",
    "10949 B",
    "44238 B",
    "19860 B",
    "966 B",
    "1027 B",
    "10759 B",
    "1797053460901409450",
    "1797053506205357665",
    "1797053515855453324",
    "1797053465686956143",
    "4785546693",
    "40518401522",
    "45303948215",
    "9650095659",
    "0m0.113s",
    "0m0.103s",
    "2026-12-12T07:32:44+02:00",
    "2026-12-12T07:32:46+02:00",
    "tmp/phase-shafix82/",
    "SCRATCH_ABSENT_OK",
    "SHAFIX82-AUDIT.md",
    "scripts/test-shafix82.py",
    "logs/phase-shafix82-rerun1.log",
    "logs/phase-shafix82-rerun2.log",
    "logs/phase-shafix82-prerun.log",
    "logs/phase-shafix82-seed.log",
    "logs/phase-shafix82-postcleanup.log",
    "logs/phase-shafix82-cleanup.log",
    "logs/phase-health166-test-hangsynth126.py.log",
    "ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "SHAFIX82-AUDIT.md"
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
