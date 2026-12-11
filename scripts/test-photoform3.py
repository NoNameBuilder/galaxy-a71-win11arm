#!/usr/bin/env python3
"""test-photoform3.py — stdlib harness for PHOTO-INTAKE.md R11 pointer.

Asserts: tokens (r11rev, R25, B1-split R11-only plus
flash-gated-on-B1-photo-sequence wording), r11rev img name verbatim
from OUTCOME R25, total lines <= 52. --seed strips every r11rev token
in a tmp copy (must FAIL rc1); production untouched.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FORM = ROOT / "PHOTO-INTAKE.md"
TMP = ROOT / "tmp" / "phase-photoform3"

TOKENS = [
    "r11rev",
    "R25",
    "B1-split R11-only",
    "flash-gated-on-B1-photo-sequence",
    "out/Mu-a71-boot-r11rev.img",
]


def check(text, label):
    fails = []

    def req(cond, msg):
        print(f"{'ok  ' if cond else 'FAIL'}  {msg}")
        if not cond:
            fails.append(msg)

    for tok in TOKENS:
        req(tok in text, f"{label}: token {tok[:60]!r} present")
    req(len(text.splitlines()) <= 52,
        f"{label}: lines {len(text.splitlines())} <= 52")
    return fails


def main():
    text = FORM.read_text()
    if "--seed" in sys.argv:
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-PHOTO-INTAKE.md"
        seed.write_text(text.replace("r11rev", ""))
        print(f"seed: stripped r11rev tokens in {seed}")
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
