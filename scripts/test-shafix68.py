#!/usr/bin/env python3
"""test-shafix68.py — stdlib harness for SHAFIX68-AUDIT.md.

default   validate SHAFIX68-AUDIT.md (TRANSIENT-RACE verdict, HEALTH124
          FAIL lines verbatim, stable sha/size/mtime, rerun PASS).
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "audit/harness-tail TRANSIENT-RACE",
    "STOP, NO EDIT",
    "SHAFIX53-67",
    "FAIL  token 'RELEASE90' present",
    "FAIL  token 'STOCKSESS16' present",
    "RESULT FAIL: 2 checks failed",
    "RESULT PASS",
    "Carried tokens also checked: DEVSESS16, RELEASE89, RELEASE90, STOCKREADY15, STOCKSESS16",
    "byte 26917 line 170",
    "byte 26942 line 170",
    "27691 B",
    "27667 B",
    "8ffcebe3e291d222533e07144de99f2103a91b58d05b89eab5959a0dd9bd542b",
    "3728bedd237256e063dad4b8e92c9a6a8ac718ed764bd82c5e4097d00b951c2b",
    "1797046970121372230",
    "1797046961538278332",
    "1797046930764923158",
    "734e6ab1271e2e0bb0a49171027612666fdbaa8d",
    "bab4323c622dc8e8413d3308c8aab2bbf9b2e344",
    "scratch absent pre-postclean",
    "tmp/phase-shafix68/",
    "SCRATCH_ABSENT_OK",
    "scripts/test-release94.py",
    "RELEASE94-AUDIT.md",
    "scripts/test-shafix68.py",
    "logs/phase-shafix68-repro1.log",
    "logs/phase-shafix68-repro2.log",
    "logs/phase-shafix68-seed.log",
    "logs/phase-shafix68-seed-release94.log",
    "logs/phase-shafix68-postcleanup.log",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "SHAFIX68-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    if validate(text.replace("RELEASE90", "RELEASEXX")):
        print("ok   seed: flipped token RELEASE90->RELEASEXX rejected")
    else:
        print("FAIL seed: flipped token accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
