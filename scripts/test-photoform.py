#!/usr/bin/env python3
"""test-photoform.py — stdlib harness for PHOTO-INTAKE.md.

Asserts: tokens (MemoryBaseAddress=, Exception at, ASSERT, BOOT size /
pit-parse NOT-FOUND, heimdall rc, first/last-line fields), all 4 outcome
classes A-D present as checkboxes with BISECT-PROTOCOL titles, line
count <= 50. --seed strips the class C token in a tmp copy (must FAIL
rc1); production untouched.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FORM = ROOT / "PHOTO-INTAKE.md"
TMP = ROOT / "tmp" / "phase-photoform"

TOKENS = [
    "MemoryBaseAddress=",
    "Exception at",
    "ASSERT",
    "BOOT-SIZE-NOT-FOUND",
    "pit-parse",
    "heimdall rc",
    "Img flashed",
    "sha-prefix",
    "Exact first line",
    "Exact last line",
    "blank or frozen",
    "img size ≤ BOOT size",
]
CLASSES = {
    "A": "(A) Same Length assert text as FD10",
    "B": "(B) Passes DxeCore lines",
    "C": "(C) Different hang text",
    "D": "(D) Same Length assert at the same location as FD10",
}


def check(text, label):
    fails = []

    def req(cond, msg):
        print(f"{'ok  ' if cond else 'FAIL'}  {msg}")
        if not cond:
            fails.append(msg)

    for tok in TOKENS:
        req(tok in text, f"{label}: token {tok[:60]!r} present")
    for letter, title in CLASSES.items():
        req(title in text, f"{label}: class {letter} title present")
        req(f"[ ] ({letter})" in text, f"{label}: class {letter} checkbox present")
    boxes = re.findall(r"- \[ \] \(([A-D])\)", text)
    req(boxes == ["A", "B", "C", "D"],
        f"{label}: checkboxes exactly A-D in order {boxes}")
    req(len(text.splitlines()) <= 50,
        f"{label}: lines {len(text.splitlines())} <= 50")
    return fails


def main():
    text = FORM.read_text()
    if "--seed" in sys.argv:
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-PHOTO-INTAKE.md"
        seeded = text.replace(CLASSES["C"], "", 1)
        seed.write_text(seeded)
        print(f"seed: stripped class C title token in {seed}")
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
