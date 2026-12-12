#!/usr/bin/env python3
"""test-shafix76.py — stdlib harness for SHAFIX76-AUDIT.md.

default   validate SHAFIX76-AUDIT.md (TRANSIENT-RACE verdict, HEALTH149
          rc1 lines verbatim, stable sha/size/mtime, rerun results).
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "TRANSIENT-RACE / in-flight script-or-audit-tail, no edit (SHAFIX53-75 pattern)",
    "FAIL",
    " - MISSING token: PITGATE20-AUDIT.md",
    " - MISSING token: test-pitgate20.py",
    " - MISSING token: 8543 B",
    " - MISSING token: 7511 B",
    " - MISSING token: STOCKSESS23-AUDIT.md",
    " - MISSING token: test-stocksess23.py",
    " - MISSING token: 14605 B",
    " - MISSING token: 12870 B",
    " - MISSING token: RELEASE119-AUDIT.md",
    "rc=1",
    "Traceback count: 0.",
    "PASS hangsynth111: chain PASS-L5, D111-01 STOCKSESS25-folded closure words flash STOP unchanged, residuals/tree/obsolete confirmed",
    "437b933caa2ab39f2e68739c390f9240540a5a6b",
    "009c477a449a1fbaadc9e71482cc885f16ab98ff",
    "19dd5d2473af22907a48978e38fa0c90616490483fde177ee60d21b4e8774134",
    "ce4ac6c7a63a289a94d144e138c2d28a2ac4348ba6c6bf9bc536a7375efdb2a5",
    "0358aa4ffb2a219a81edd45ae19aeee3c6c8ad094bcd7665b927d5bf9c5761bd",
    "b0bc60ead29650d1d734b9c4bcbf8e58723110bba9483e5a50de2205fdd76b7a",
    "c1a43fb1099aa34ad27a0c2e90fb5f4e766d4e05867d77d3d0b39982d6c17a29",
    "11564 B",
    "62400 B",
    "18539 B",
    "1474 B",
    "11289 B",
    "1254 B",
    "1797050992381233651",
    "1797050983710614859",
    "1797051065769385329",
    "1797050952489757276",
    "31220857583",
    "39891476375",
    "PRESENT 11289 B at turn (11564 B at end probe, no rerun)",
    "tmp/phase-shafix76/",
    "SCRATCH_ABSENT_OK",
    "SHAFIX76-AUDIT.md",
    "scripts/test-shafix76.py",
    "logs/phase-shafix76-rerun1.log",
    "logs/phase-shafix76-rerun2.log",
    "logs/phase-shafix76-poll.log",
    "logs/phase-shafix76-seed.log",
    "logs/phase-shafix76-postcleanup.log",
    "logs/phase-shafix76-cleanup.log",
    "logs/phase-health149-test-hangsynth111.py.log",
    "ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "SHAFIX76-AUDIT.md"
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
