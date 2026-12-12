#!/usr/bin/env python3
"""test-shafix74.py — stdlib harness for SHAFIX74-AUDIT.md.

default   validate SHAFIX74-AUDIT.md (TRANSIENT-RACE verdict, HEALTH145
          rc1 lines verbatim, stable sha/size/mtime, rerun results).
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "TRANSIENT-RACE / in-flight sibling or audit-tail, no edit (SHAFIX53-73 pattern)",
    "FAIL",
    " - MISSING token: test-pitgate21.py",
    "rc 1",
    "Traceback count: 0.",
    "PASS hangsynth108: chain PASS-L5, D108-01 STOCKSESS24-folded SPEC-CURRENT @ee6509f flash STOP unchanged, residuals/tree/obsolete confirmed",
    "ee6509f2b4ad563c4187b2c5ebf3a6d566f79510",
    "fba9b95da71113e90fa38c6813ecdde2b51949cd",
    "da745cf9e8e9f7cfaf7b9ae6f2ed5c450e29998e032674fa38fa84f0204422ff",
    "d653135c8a75e3886f412b92e9cf6b8f32ebcb2569f489ef78165e72cdc77661",
    "e52b444f2287a863a0eaad0d385eb131f5261c9d4da283216985941014bcb47d",
    "fa8b20c0f0e043546e5b135dfef0e5c103c5925d729b7c1f431fa4377b67915e",
    "f3f4fabe517f249ae4207e114d3e01bf3cf6be778093a3cd604059557ef895f7",
    "118de6ed69937f157121eb373525b021600473fb8ebb0aca2cfe00d8eae673f9",
    "3f32717c53f2fda405f8df745b3422d4dcb35c1019c0d3039e36b768c68a5da1",
    "48956 B",
    "9638 B",
    "7574 B",
    "8601 B",
    "16955 B",
    "1012 B",
    "959 B",
    "1797050283788986782",
    "1797050267659825776",
    "1797050347876915476",
    "1797050344631594069",
    "1797050305008198587",
    "1797050278046929464",
    "5742057318",
    "60842607287",
    "64087928694",
    "scripts/test-hangsynth108.py:26",
    "scripts/test-hangsynth108.py:99-101",
    '"test-pitgate21.py",',
    'if tok not in t: errs.append(f"MISSING token: {tok}")',
    "(snapshot-or-absent)",
    "PITGATE21 disposition (ABSENT at snapshot) likewise adds no harness to either set",
    "ABSENT at snapshot, `test-pitgate21.py` is not in the obsolete-4 set; snapshot-or-absent",
    "TRANSIENT-RACE` flipped to `TRANSIENT-RACX",
    "tmp/phase-shafix74/",
    "SCRATCH_ABSENT_OK",
    "SHAFIX74-AUDIT.md",
    "scripts/test-shafix74.py",
    "logs/phase-shafix74-rerun1.log",
    "logs/phase-shafix74-rerun2.log",
    "logs/phase-shafix74-stable1.log",
    "logs/phase-shafix74-stable2.log",
    "logs/phase-shafix74-diag.log",
    "logs/phase-shafix74-prerun.log",
    "logs/phase-shafix74-poll.log",
    "logs/phase-shafix74-seed.log",
    "logs/phase-shafix74-postcleanup.log",
    "logs/phase-health145-test-hangsynth108.py.log",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "SHAFIX74-AUDIT.md"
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
