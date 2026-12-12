#!/usr/bin/env python3
"""test-shafix70.py — stdlib harness for SHAFIX70-AUDIT.md.

default   validate SHAFIX70-AUDIT.md (TRANSIENT-RACE verdicts, HEALTH133
          FAIL lines verbatim, stable sha/size/mtime, rerun results).
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "audit/harness-tail TRANSIENT-RACE",
    "STOP, NO EDIT",
    "SHAFIX53-69",
    "TRANSIENT-RACE / HEAD-move",
    "- MISSING token: STOCKSESS20-AUDIT.md",
    "- MISSING token: DEVSESS20-FOLDED-SPEC-CURRENT-67566C6-STALE0-FLASH-STOP-UNCHANGED",
    "- MISSING token: DEVSESS20-AUDIT.md",
    "- MISSING token: test-devsess20.py",
    "- MISSING token: STOCKSESS19-FOLDED-SPEC-CURRENT-4EB0BD0-STALE0-FLASH-STOP-UNCHANGED",
    "- MISSING token: logs/phase-hangsynth96-*.log",
    "- MISSING token: 63367 B",
    "- MISSING token: 12895 B",
    "FAIL audit token missing: 'DELTA-ROWS: 1'",
    "FAIL audit token missing: 'scripts/test-release100.py'",
    "FAIL audit token missing: 'scripts/test-hangsynth94.py'",
    "FAIL audit token missing: 'scripts/test-pitgate17.py'",
    "FAIL source token missing PUSH194-AUDIT.md: '4eb0bd0302050585f76168a26bdf5b7940336770'",
    "RESULT FAIL (5 fails)",
    "live PITGATE19 present but audit states carried PITGATE18",
    "RESULT PASS",
    "329b31ec857478b29510eb0e336f76d547dc5f0b",
    "24df06a69a2937cf9f18dbc8788b46e7671af0f1",
    "d34795dc2218b20f4396cb27e552c25bb36d595e9c316f5c6332ad167ec0cf37",
    "24f2617bb43011745181a8df420643ce4485d3ae89ad657bfe7e25de60ad2fba",
    "0fc10690625f0b3c3fb8187f99cf4977b0ec500b8111d7b3b5c7806108b14e4f",
    "f18826e9bda500966ec135d1154be0772c69c9b97d27b38b631f866600ee6027",
    "a4a10385b4b9269c36048e36df4ac1b45cdb683dded79fb99a1a25e2f8d784df",
    "43355 B",
    "9888 B",
    "49923 B",
    "18125 B",
    "8670 B",
    "1797048484075615736",
    "1797048487734927441",
    "1797048475199802319",
    "1797048477449824779",
    "1797048505340103143",
    "1797048469299743421",
    "1797048469872749142",
    "1797048496030010231",
    "scripts/test-hangsynth97.py:91-95",
    "scripts/test-hangsynth97.py:108,113",
    "scripts/test-hangsynth96.py:92-96",
    "acpi/HANGSYNTH97-AUDIT.md:21,57",
    "v97 delta facts: PITGATE19 ABSENT at snapshot this lane",
    "tmp/phase-shafix70/",
    "SCRATCH_ABSENT_OK",
    "SHAFIX70-AUDIT.md",
    "scripts/test-shafix70.py",
    "logs/phase-shafix70-hangsynth97-run1.log",
    "logs/phase-shafix70-hangsynth97-run2.log",
    "logs/phase-shafix70-status105-run1.log",
    "logs/phase-shafix70-status105-run2.log",
    "logs/phase-shafix70-diag.log",
    "logs/phase-shafix70-poll.log",
    "logs/phase-shafix70-seed-hangsynth97.log",
    "logs/phase-shafix70-seed-status105.log",
    "logs/phase-shafix70-postcleanup.log",
    "logs/phase-shafix70-head.log",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "SHAFIX70-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    if validate(text.replace("TRANSIENT-RACE", "TRANSIENTXXXX")):
        print("ok   seed: flipped token TRANSIENT-RACE->TRANSIENTXXXX rejected")
    else:
        print("FAIL seed: flipped token accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
