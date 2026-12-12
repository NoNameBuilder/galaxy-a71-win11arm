#!/usr/bin/env python3
"""test-shafix71.py — stdlib harness for SHAFIX71-AUDIT.md.

default   validate SHAFIX71-AUDIT.md (TRANSIENT-RACE verdict, HEALTH138
          FAIL lines verbatim, stable sha/size/mtime, rerun results).
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "TRANSIENT-RACE / HEAD-move, no edit (SHAFIX53-70 pattern)",
    "FAIL audit token missing: '329b31ec'",
    "FAIL audit token missing: '329b31e'",
    "FAIL audit token missing: '329b31ec857478b29510eb0e336f76d547dc5f0b'",
    "RESULT FAIL (3 fails)",
    "FAIL-STATE: 1 — scripts/test-status110.py rc1, 3 fails verbatim",
    "RESULT PASS",
    "5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e",
    "6231dd3d31c28a9bc84118d822d6ab51a1738b3c",
    "7239865004e928306c729bdf495ce47e1eb37e12",
    "329b31ec857478b29510eb0e336f76d547dc5f0b",
    "89046a11ab873c31014bb8c15f8d80d959d927994782cec2e2acf24c0bdc4b54",
    "0018e9bb5dd88723ceba61927c12ccc092cb485b14752a361e29bbdb192aaaef",
    "e38be7d3e4309fc477899a48957830aa734726299f94213cf7d5b3ea18c85830",
    "45658 B",
    "16430 B",
    "1134 B",
    "1797049318268323658",
    "1797049310028240786",
    "1797049317071311620",
    "1797049320989351021",
    "1797049324302384336",
    "8043339776",
    "8010776576",
    "601419776",
    "568856576",
    "-32563200",
    "scripts/test-status110.py:38",
    "scripts/test-status110.py:59-60",
    "STATUS110-AUDIT.md:81",
    "329b31ec` flipped to `329b31XX",
    "tmp/phase-shafix71/",
    "SCRATCH_ABSENT_OK",
    "SHAFIX71-AUDIT.md",
    "scripts/test-shafix71.py",
    "logs/phase-shafix71-status110-run1.log",
    "logs/phase-shafix71-status110-run2.log",
    "logs/phase-shafix71-diag.log",
    "logs/phase-shafix71-prerun.log",
    "logs/phase-shafix71-poll.log",
    "logs/phase-shafix71-seed.log",
    "logs/phase-shafix71-postcleanup.log",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "SHAFIX71-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    if validate(text.replace("329b31ec", "329b31XX")):
        print("ok   seed: flipped token 329b31ec->329b31XX rejected")
    else:
        print("FAIL seed: flipped token accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
