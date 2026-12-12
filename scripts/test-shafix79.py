#!/usr/bin/env python3
"""test-shafix79.py — stdlib harness for SHAFIX79-AUDIT.md.

default   validate SHAFIX79-AUDIT.md (TRANSIENT-RACE verdict, HEALTH160
          rc1 MISSING tokens verbatim, stable sha/size/mtime, reruns).
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "TRANSIENT-RACE / in-flight-edit, no edit (SHAFIX53-78 pattern)",
    "scripts/test-hangsynth120.py",
    "MISSING token: 6457 B",
    "MISSING token: 7574 B",
    "MISSING token: STOCKSESS26-AUDIT.md",
    "MISSING token: test-stocksess26.py",
    "MISSING token: 12145 B",
    "MISSING token: 9574 B",
    "MISSING token: 4025 B",
    "MISSING token: PITGATE22-AUDIT.md",
    "MISSING token: test-pitgate22.py",
    "MISSING token: RELEASE132-AUDIT.md",
    "MISSING token: RELEASE131-AUDIT.md",
    "MISSING token: RELEASE129-AUDIT.md",
    "| scripts/test-hangsynth120.py | 1 | MISSING token: 6457 B; MISSING token: 7574 B; MISSING token: STOCKSESS26-AUDIT.md; MISSING token: test-stocksess26.py; MISSING token: 12145 B; MISSING token: 9574 B; MISSING token: 4025 B; MISSING token: PITGATE22-AUDIT.md; MISSING token: test-pitgate22.py; MISSING token: RELEASE132-AUDIT.md; MISSING token: RELEASE131-AUDIT.md; MISSING token: RELEASE129-AUDIT.md | logs/phase-health160-test-hangsynth120.py.log |",
    "PASS hangsynth120: chain PASS-L5, STOCKSESS27-carried (STOCKSESS28 absent, DELTA-ROWS 0) closure words flash STOP unchanged, residuals/tree/obsolete confirmed",
    "48d610439d81755b8c3f5e5fc09e04e59b72aecb",
    "e4a84422b318396791844ca5145c050a64f6d06d",
    "4f516a1f28e5f8f1f80abcc506a0aaa1ea541f283322b4b2ad6d0ceadbb17a49",
    "64756f2318c71342e95dc0920717b17685dc1e3161dd0da310c355f558a87212",
    "43a7f16f106b439b4a546affbb1e74c930ecceec162b9f5f24198f5c02773ab8",
    "59ae0aa6fb326739e76abf5c9ef48e83d58925d8a25a3a6466f6b187b1db2d87",
    "08ea75b9a453c44d24c9c19c852e1378fc1efebf5267da261f55fa657cd13d9a",
    "ee512e1119a4f2794c90c3fb4af27fff6664d98b7bd9f2828609ff913f610840",
    "14654 B",
    "74780 B",
    "20369 B",
    "2180 B",
    "14801 B",
    "14296 B",
    "1797052544630790607",
    "1797052431706724664",
    "1797052557199984556",
    "1797052493317343259",
    "61610618595",
    "51313447348",
    "112924065943",
    "12569193949",
    "113424888",
    "99079498",
    "1945 B",
    "1944 B",
    "tmp/phase-shafix79/",
    "SCRATCH_ABSENT_OK",
    "SHAFIX79-AUDIT.md",
    "scripts/test-shafix79.py",
    "logs/phase-shafix79-rerun1.log",
    "logs/phase-shafix79-rerun2.log",
    "logs/phase-shafix79-prerun.log",
    "logs/phase-shafix79-poll.log",
    "logs/phase-shafix79-seed.log",
    "logs/phase-shafix79-postcleanup.log",
    "logs/phase-shafix79-cleanup.log",
    "logs/phase-health160-test-hangsynth120.py.log",
    "ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "SHAFIX79-AUDIT.md"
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
