#!/usr/bin/env python3
"""test-outcome.py — stdlib harness for OUTCOME-AUDIT.md.

Asserts: tokens (MemoryBaseAddress=, BOOT-SIZE-NOT-FOUND, size-gate
wording, A1/A2/B1/B2 + A1a/A1b/D-later labels, Exception at), oversize
img names verbatim, R08-first + r08rev present 7518706f… +
flash-gated-on-B1-photo, row counts vs tokens.
--seed strips every B1 token in a tmp copy (must FAIL rc1); prod untouched.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "OUTCOME-AUDIT.md"
TMP = ROOT / "tmp" / "phase-outcome"

TOKENS = [
    "MemoryBaseAddress=",
    "BOOT-SIZE-NOT-FOUND",
    "img size must be ≤ BOOT size else STOP",
    "pit-parse",
    "Exception at",
    "Synchronous Exception at 0x%llx",
    "Synchronous Exception at 0x%016lx",
    "CpuExceptionHandlerLib.c(438)",
    "MemoryProtectionSupport.c(529)",
    "Gcd.c(2791)",
    "Failed to Locate \"DXE Heap\" Memory Region!",
    "MemoryProfileInit",
    "Loading driver",
    "(A1)",
    "(A2)",
    "(B1)",
    "(B2)",
    "(A1a)",
    "(A1b)",
    "(D-later)",
    "(D-different)",
    "out/Mu-a71-boot-bisect.img",
    "out/Mu-a71-boot-pristine.img",
    "out/Mu-a71-boot-seclog.img",
    "out/Mu-a71-boot11.img",
    "out/Mu-a71-boot12.img",
    "out/Mu-a71-boot-memmaprev.img",
    "out/Mu-a71-boot-r08rev.img",
    "oversize-flag",
    "1564672",
    "1542144",
    "1533952",
    "1517568",
    "1488896",
    "revert R08 first",
    "r08rev.img` — present, 1564672 B, sha256 `7518706f",
    "7518706f…1868bb",
    "flash-gated-on-B1-photo only",
    "R08FD2-AUDIT.md` (sibling) | PRESENT",
    "PHOTO-INTAKE.md` | PRESENT",
    "TREE-LEAVES: 14",
    "LIVE-RESIDUALS-V4: 4",
    "NO-FLASH",
    "Do not retry blindly",
    "sec_log",
    "/proc/last_kmsg",
]


def check(text, label):
    fails = []

    def req(cond, msg):
        print(f"{'ok  ' if cond else 'FAIL'}  {msg}")
        if not cond:
            fails.append(msg)

    for tok in TOKENS:
        req(tok in text, f"{label}: token {tok[:70]!r} present")

    for name, pat in [("DECISION-ROWS", r"\| R\d\d \|"),
                      ("AMBIGUITY-ROWS", r"\| AM\d \|"),
                      ("NOFLASH-ROWS", r"\| NF\d \|")]:
        m = re.search(rf"{name}: (\d+)", text)
        req(m is not None, f"{label}: {name} token present")
        if m:
            got = len(re.findall(pat, text))
            req(got == int(m.group(1)),
                f"{label}: {name} rows {got} == token {m.group(1)}")

    for lab in ["A1", "A2", "B1", "B2"]:
        req(lab in text, f"{label}: label {lab} present")
    return fails


def main():
    text = AUDIT.read_text()
    if "--seed" in sys.argv:
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-OUTCOME-AUDIT.md"
        seed.write_text(text.replace("B1", "BX"))
        print(f"seed: stripped every B1 token in {seed}")
        fails = check(seed.read_text(), "seed")
        if fails:
            print(f"RESULT FAIL (seed expected): {len(fails)} checks failed")
            return 1
        print("RESULT PASS (seed UNEXPECTED)")
        return 0
    fails = check(text, "audit")
    print("RESULT PASS" if not fails else f"RESULT FAIL: {len(fails)} checks failed")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
