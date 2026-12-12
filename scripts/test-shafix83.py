#!/usr/bin/env python3
"""test-shafix83.py — stdlib harness for SHAFIX83-AUDIT.md.

default   validate SHAFIX83-AUDIT.md (TRANSIENT-RACE verdict, HEALTH168
          rc1 FAIL verbatim, stable sha/size/mtime, reruns).
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "TRANSIENT-RACE / in-flight, no edit (SHAFIX53-82 pattern)",
    "Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.",
    "scripts/test-status140.py",
    "FAIL audit token missing: 'work: push226 record, status133, release127, health153, assets140, tmpimage128'",
    "FAIL audit token missing: 'token form as found `67187280`'",
    "| scripts/test-status140.py | 1 | RESULT FAIL (50 fails) | logs/phase-health168-test-status140.py.log |",
    "RESULT FAIL (50 fails)",
    "RESULT PASS",
    "0c07af97866a1133a8acaa23a5c8ae37c56579ac",
    "abaa5edc9a314386a75e4422dfe3fca5ed8b737c",
    "a2aa749d164da4df6faaab91f65fe6ef3becaf55",
    "4dff7a990fa65a93f36423e530ef2211d8c00aecbbadd32ac2eba9665d9defdf",
    "bcc4840d3eee075b24b272aad103f2e73a8bc3927904da5676253d17a61272c5",
    "2239f263112b73473e51570a084878215466c242024b43ccc40c88d9019cbc4c",
    "d7e7dec56dc30009a5411003ac0f97f1ead5e154b79240c49298d6fa27b36f17",
    "17bbd21812a82a2ab2b956679f4ed640f53ad402e65a0282f12ce9cca2db1445",
    "92a18754846d7f754b98f19bad102a433a12033ea2b5bc315e1d0fca3ad90418",
    "0ae531c292c5f25db1e4961b88b640ffb6d15d7447e170bb371fda0e3b287738",
    "15042 B",
    "43451 B",
    "21057 B",
    "3318 B",
    "751 B",
    "14873 B",
    "43366 B",
    "1797053943501701238",
    "1797053950071766600",
    "1797053997893242417",
    "1797053874393013854",
    "69108687384",
    "75678752746",
    "6570065362",
    "2818028036",
    "47821475817",
    "123500228563",
    "0.129s",
    "0.096s",
    "2026-12-12T07:40:48+02:00",
    "tmp/phase-shafix83/",
    "SCRATCH_ABSENT_OK",
    "SHAFIX83-AUDIT.md",
    "scripts/test-shafix83.py",
    "logs/phase-shafix83-rerun1.log",
    "logs/phase-shafix83-rerun2.log",
    "logs/phase-shafix83-prerun.log",
    "logs/phase-shafix83-seed.log",
    "logs/phase-shafix83-postcleanup.log",
    "logs/phase-shafix83-cleanup.log",
    "logs/phase-health168-test-status140.py.log",
    "ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "SHAFIX83-AUDIT.md"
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
