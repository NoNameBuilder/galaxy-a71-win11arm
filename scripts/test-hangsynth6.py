#!/usr/bin/env python3
"""test-hangsynth6.py — stdlib harness for acpi/HANGSYNTH6-AUDIT.md.

Asserts: delta-row count vs token + sequential D6 numbering, old/new
verdict pairs, delta tokens (0x97700000, 0x0C4000000+0x04500000,
84 desc, 65 active, PR445, 98 commits, known-upstream-fix, GENFWDIAG
build-assets-risk classification), residual count + rank order,
tree-leaf count statement (TREE-LEAVES: 14 + DT-01..DT-14 == 14).
--seed flips first verdict token in a tmp copy (must FAIL rc1).
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "acpi" / "HANGSYNTH6-AUDIT.md"
TMP = ROOT / "tmp" / "phase-hangsynth6"

EXPECTED = [
    ("D6-01", "—", "NO-NEW-LEAD"),
    ("D6-02", "—", "NO-NEW-LEAD"),
    ("D6-03", "—", "NO-NEW-LEAD"),
    ("D6-04", "—", "BUILD-RISK-ONLY"),
]
TOKENS = [
    "0x97700000",
    "0x0C4000000+0x04500000",
    "0x97700000+0x04500000",
    "84 desc",
    "65 active",
    "PR445",
    "98 commits",
    "A71 subjects 7",
    "DxeCore/GCD/Heap/Windows subjects ABSENT",
    "Status.md no davinci section",
    "Status.md no A71 line",
    "NO-NEW-LEAD",
    "known-upstream-fix",
    "Reserv unsplit",
    "Conv unsplit pristine-identical",
    "0x9A917000+0x12E9000",
    "config feed gone since R11",
    "build-assets risk row, NOT a boot-cause",
    "BUILD-risk fact only, not boot cause",
    "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2",
    "NO-CHANGE to residuals/tree",
    "no rank change without photo",
    "memmaprev B-branch",
    "ABSENT at snapshot 2026-12-12T00:51:43+02:00",
    "R09FD3-AUDIT.md ABSENT at snapshot",
    "out/Mu-a71-boot-r09rev.img` | ABSENT at snapshot",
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
        if re.match(r"\| D6-\d+ \|", line):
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

    req("LIVE-RESIDUALS-V6: 4" in text, f"{label}: LIVE-RESIDUALS-V6: 4 token")
    sec = text.split("## 3.", 1)[1].split("## 4.", 1)[0] if "## 3." in text else ""
    pos = [sec.find(r) for r in RANKS]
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
        seed = TMP / "seed-HANGSYNTH6-AUDIT.md"
        seeded = text.replace("| NO-NEW-LEAD |", "| NEW-LEAD |", 1)
        req_flip = seeded != text
        seed.write_text(seeded)
        print(f"seed: flipped first verdict token in {seed} (flipped={req_flip})")
        fails = check(seeded, "seed")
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
