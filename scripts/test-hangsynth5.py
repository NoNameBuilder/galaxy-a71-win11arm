#!/usr/bin/env python3
"""test-hangsynth5.py — stdlib harness for acpi/HANGSYNTH5-AUDIT.md.

Asserts: delta-row count vs token + sequential D5 numbering, old/new
verdict pairs, delta tokens (7518706f, cacbb7ad, 88/86 desc, pending-
build, 25 rows R22/R25, 13/13 generic-match, --BOOT device-proven,
FD12SPEC spec only + boot12-fd12 name, ASSETS2 13 imgs), residual
count + rank order, tree-leaf count statement (TREE-LEAVES: 14 +
DT-01..DT-14 rows counted == 14). --seed flips first verdict token
in a tmp copy (must FAIL rc1); production untouched.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "acpi" / "HANGSYNTH5-AUDIT.md"
TMP = ROOT / "tmp" / "phase-hangsynth5"

EXPECTED = [
    ("D5-01", "ABSENT", "PRESENT"),
    ("D5-02", "ABSENT", "PRESENT"),
    ("D5-03", "ABSENT", "ABSENT"),
    ("D5-04", "—", "NO-CHANGE"),
    ("D5-05", "—", "NO-CHANGE"),
    ("D5-06", "—", "NO-CHANGE"),
    ("D5-07", "—", "NO-CHANGE"),
]
TOKENS = [
    "7518706f",
    "cacbb7ad",
    "7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb",
    "cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b",
    "88 desc",
    "86 desc",
    "PENDING-BUILD",
    "pending-build",
    "25 decision rows",
    "R22",
    "R25",
    "13/13 generic-match",
    "--BOOT` device-proven",
    "help-literal absent",
    "spec only",
    "boot12-fd12",
    "Mu-a71-boot12-fd12.img",
    "13 imgs",
    "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2",
    "B-branch readiness only",
    "NO-CHANGE to residuals/tree",
    "89-desc canonical",
    "87 brief / 88 partition",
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
        if re.match(r"\| D5-\d+ \|", line):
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

    req("LIVE-RESIDUALS-V5: 4" in text, f"{label}: LIVE-RESIDUALS-V5: 4 token")
    sec2 = text.split("## 2.", 1)[1].split("## 3.", 1)[0] if "## 2." in text else ""
    pos = [sec2.find(r) for r in RANKS]
    req(all(p >= 0 for p in pos) and pos == sorted(pos) and len(set(pos)) == 4,
        f"{label}: residual rank order {pos}")

    m2 = re.search(r"TREE-LEAVES: (\d+)", text)
    req(m2 is not None and m2.group(1) == "14",
        f"{label}: TREE-LEAVES: 14 token")
    leaves = re.findall(r"^\| DT-(\d+) \|", text, re.M)
    req(leaves == [f"{i:02d}" for i in range(1, 15)],
        f"{label}: tree-leaf count statement DT-01..DT-14 ==14 ({leaves})")
    req("Tree-leaf count statement: TREE-LEAVES: 14" in text,
        f"{label}: tree-leaf count statement verbatim")
    req("14 leaves unchanged" in text, f"{label}: 14 leaves unchanged token")
    return fails


def main():
    text = AUDIT.read_text()
    if "--seed" in sys.argv:
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-HANGSYNTH5-AUDIT.md"
        seeded = text.replace("| PRESENT |", "| ABSENT |", 1)
        req_flip = seeded != text
        seed.write_text(seeded)
        print(f"seed: flipped first verdict token in {seed} (flipped={req_flip})")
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
