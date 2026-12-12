#!/usr/bin/env python3
"""test-photoform2.py — stdlib harness for PHOTO-INTAKE.md Stage-3 section.

Asserts: tokens (A1a, A1b, B2, r08rev, plus A2/B1/pristine/seclog/
memmaprev/flash-gated-on-B1-photo), section title verbatim, total
lines <= 55. --seed strips every B1 token in a tmp copy (must FAIL
rc1); production untouched.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FORM = ROOT / "PHOTO-INTAKE.md"
TMP = ROOT / "tmp" / "phase-photoform2"

TOKENS = [
    "Stage-3 sub-branches (fill after outcome class)",
    "A2",
    "A1a",
    "A1b",
    "B1",
    "B2",
    "pristine same-hang",
    "seclog pass",
    "seclog same-hang",
    "memmaprev pass",
    "memmaprev same-hang",
    "r08rev",
    "flash-gated-on-B1-photo",
    "out/Mu-a71-boot-r08rev.img",
]


def check(text, label):
    fails = []

    def req(cond, msg):
        print(f"{'ok  ' if cond else 'FAIL'}  {msg}")
        if not cond:
            fails.append(msg)

    for tok in TOKENS:
        req(tok in text, f"{label}: token {tok[:60]!r} present")
    req(len(text.splitlines()) <= 55,
        f"{label}: lines {len(text.splitlines())} <= 55")
    return fails


def main():
    text = FORM.read_text()
    if "--seed" in sys.argv:
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-PHOTO-INTAKE.md"
        seed.write_text(text.replace("B1", ""))
        print(f"seed: stripped B1 tokens in {seed}")
        fails = check(seed.read_text(), "seed")
        if fails:
            print(f"RESULT FAIL (seed expected): {len(fails)} checks failed")
            return 1
        print("RESULT PASS (seed UNEXPECTED)")
        return 0
    fails = check(text, "form")
    print("RESULT PASS" if not fails else f"RESULT FAIL: {len(fails)} checks failed")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
