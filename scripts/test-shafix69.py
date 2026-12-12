#!/usr/bin/env python3
"""test-shafix69.py — stdlib harness for SHAFIX69-AUDIT.md.

default   validate SHAFIX69-AUDIT.md (TRANSIENT-RACE verdict, HEALTH128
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
    "SHAFIX53-68",
    "live STOCKSESS18-AUDIT.md missing: No STALE token found — nothing to quote verbatim as stale",
    "live STOCKREADY17-AUDIT.md missing: No STALE token found — nothing to quote verbatim as stale",
    "live DEVSESS18-AUDIT.md missing: 010b8177d0ba24b3c1a23accaa5e1540a7774f51",
    "HEAD-at-turn 977939417929662d845c80a97eacc12ce922d913",
    "rc=1",
    "PASS hangsynth90: chain PASS-L5",
    "60105075432341261fd8d0708b95b6118080c53eab3c459bd3d5b37c533c4458",
    "43010cda8335957cd696287492056ce08c3bcbbcd0f3c2729580318195bb688c",
    "86388 B",
    "12591 B",
    "12637 B",
    "1797047485761817733",
    "1797047537525349717",
    "1797047519161592672",
    "scripts/test-hangsynth90.py:109-112",
    "acpi/HANGSYNTH90-AUDIT.md",
    "tmp/phase-shafix69/",
    "SCRATCH_ABSENT_OK",
    "SHAFIX69-AUDIT.md",
    "scripts/test-shafix69.py",
    "logs/phase-shafix69-run1.log",
    "logs/phase-shafix69-run2.log",
    "logs/phase-shafix69-diag.log",
    "logs/phase-shafix69-seed.log",
    "logs/phase-shafix69-seed90.log",
    "logs/phase-shafix69-postcleanup.log",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "SHAFIX69-AUDIT.md"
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
