#!/usr/bin/env python3
"""test-hangsynth4.py — stdlib harness for acpi/HANGSYNTH4-AUDIT.md.

Asserts: delta-row count vs token + sequential D4 numbering, old/new
verdict pairs, delta tokens (CpuExceptionHandlerLib.c(438), R08FD asset
absent, Sec.c:180, SEC/DXE handler forms, exception-trigger close,
BOOTMGR absent-token UNKNOWN, ASSETS 11 imgs / oversize, GUIDE pit gate
+ assets table, R09/R11 absent), residual count + rank order, tree
unchanged (14) + seclog PRESENT, both exact §3 lines. --seed flips first
verdict token in a tmp copy (must FAIL rc1); production untouched.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "acpi" / "HANGSYNTH4-AUDIT.md"
TMP = ROOT / "tmp" / "phase-hangsynth4"

EXPECTED = [
    ("D4-01", "—", "DEAD"),
    ("D4-02", "RANK 1", "RANK 1-NARROWED"),
    ("D4-03", "—", "MODELLED"),
    ("D4-04", "—", "NO-OP"),
    ("D4-05", "—", "NO-CHANGE"),
    ("D4-06", "—", "NO-CHANGE"),
    ("D4-07", "—", "NO-CHANGE"),
    ("D4-08", "SPEC-ONLY", "ABSENT"),
    ("D4-09", "SPEC-ONLY", "ABSENT"),
]
SECTION3_LINES = [
    "Synchronous Exception at 0x%llx",
    "ASSERT [DxeCore] CpuExceptionHandlerLib.c(438): FALSE",
]
TOKENS = [
    "CpuExceptionHandlerLib.c(438)",
    "R08FD asset absent",
    "R09FD asset absent",
    "R11FD asset absent",
    "Sec.c:180",
    "DxeMain.c:258",
    "Synchronous Exception at 0x%llx",
    "Synchronous Exception at 0x%016lx",
    "47 fixed content lines",
    "47 fixed content lines total",
    "ASSERT [DxeCore|ArmCpuDxe] CpuExceptionHandlerLib.c(438): FALSE",
    "`Exception at` vs ASSERT-`Length` discriminator",
    "exception-trigger rows close",
    "absent-token UNKNOWN",
    "11 imgs match",
    "oversize flags",
    "1533952",
    "img size must be ≤ BOOT size else STOP",
    "Boot image assets",
    "pit-parse.py tmp/phase-flash-pit.txt",
    "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2",
    "Mu-a71-boot-seclog.img` | PRESENT",
    "tree unchanged",
    "Recursive exception occurred while dumping the CPU state",
]
RANKS = ["Unmodelled photo text", "EL3 CNTVCR freeze",
         "Live corruption", "Joint memmap interaction"]


def check(text, label):
    fails = []

    def req(cond, msg):
        print(f"{'ok  ' if cond else 'FAIL'}  {msg}")
        if not cond:
            fails.append(msg)

    pairs = []
    for line in text.splitlines():
        if re.match(r"\| D4-\d+ \|", line):
            cells = [c.strip() for c in line.split("|")]
            pairs.append((cells[1], cells[3], cells[4]))
    m = re.search(r"DELTA-ROWS: (\d+)", text)
    req(m is not None, f"{label}: DELTA-ROWS token present")
    if m:
        req(len(pairs) == int(m.group(1)),
            f"{label}: delta rows {len(pairs)} == token {m.group(1)}")
    req(pairs == EXPECTED, f"{label}: old/new verdict pairs match expected")
    if pairs != EXPECTED:
        print(f"  got:      {pairs}")
        print(f"  expected: {EXPECTED}")

    for tok in TOKENS:
        req(tok in text, f"{label}: token {tok[:60]!r} present")
    for line in SECTION3_LINES:
        req(line in text, f"{label}: §3 line {line[:60]}...")

    req("LIVE-RESIDUALS-V4: 4" in text, f"{label}: LIVE-RESIDUALS-V4: 4 token")
    sec2 = text.split("## 2.", 1)[1].split("## 3.", 1)[0] if "## 2." in text else ""
    pos = [sec2.find(r) for r in RANKS]
    req(all(p >= 0 for p in pos) and pos == sorted(pos) and len(set(pos)) == 4,
        f"{label}: residual rank order {pos}")

    m2 = re.search(r"TREE-LEAVES: (\d+)", text)
    req(m2 is not None and m2.group(1) == "14",
        f"{label}: TREE-LEAVES: 14 unchanged token")
    req("DT-01..DT-14" in text, f"{label}: DT-01..DT-14 carried")
    return fails


def main():
    text = AUDIT.read_text()
    if "--seed" in sys.argv:
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-HANGSYNTH4-AUDIT.md"
        seeded = text.replace("| DEAD |", "| LIVE |", 1)
        seed.write_text(seeded)
        print(f"seed: flipped first verdict token in {seed}")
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
