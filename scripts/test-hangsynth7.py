#!/usr/bin/env python3
"""test-hangsynth7.py — stdlib harness for acpi/HANGSYNTH7-AUDIT.md.

Asserts: delta-row count vs token + sequential D7 numbering, old/new
verdict pairs, build-blocker tokens (FfsInfStatement, 8724459520,
b4c49a7f, INF DEPEX PRESENT TRUE, 8f10084c, GenFw exec, restore-path
quotes, disk token, per-row boot-cause NONE + build-readiness),
residual count + rank order, tree-leaf count statement
(TREE-LEAVES: 14 + DT-01..DT-14 == 14).
--seed flips first verdict token in a tmp copy (must FAIL rc1).
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "acpi" / "HANGSYNTH7-AUDIT.md"
TMP = ROOT / "tmp" / "phase-hangsynth7"

EXPECTED = [
    ("D7-01", "—", "MODE-B-STOP-NEGATIVE"),
    ("D7-02", "—", "BUILD-BLOCKER-CLASS-A"),
    ("D7-03", "—", "RESTORE-SOURCE-FOUND"),
    ("D7-04", "—", "R09REV-ABSENT"),
]
TOKENS = [
    "FfsInfStatement",
    "8724459520",
    "disk 8724459520B",
    "b4c49a7f",
    "INF DEPEX PRESENT TRUE",
    "8f10084c",
    "GenFw exec",
    "MODE-A gate restated (FD12SPEC2)",
    "ScmDxe diag repeats pure in-tree",
    "no FD/img, canonical untouched",
    "class (a) in-tree GenFds",
    "fix=restore feed, GenFw swap insufficient",
    "RESTORE-SOURCE-FOUND",
    "UniXNU/UniXNU clone",
    "--recurse-submodules",
    "./unixnu fetch",
    "MODE-B STOP NEGATIVE",
    "boot-cause NONE expected",
    "R09 blocked pending feed",
    "FD12 blocked same gate",
    "GenFds python FfsInfStatement via build.py",
    "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2",
    "NO outcome claim",
    "ABSENT at snapshot 2026-12-12T01:03:05+02:00",
    "ABSENT-blocked",
    "B1 completes only after feed restore + R09 retry PASS",
    "OUTCOME R26/SPLITSPEC",
    "no rank change without photo",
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
        if re.match(r"\| D7-\d+ \|", line):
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

    req("LIVE-RESIDUALS-V7: 4" in text, f"{label}: LIVE-RESIDUALS-V7: 4 token")
    sec = text.split("## 3.", 1)[1].split("## 4.", 1)[0] if "## 3." in text else ""
    pos = [sec.find(r) for r in RANKS]
    req(all(p >= 0 for p in pos) and pos == sorted(pos) and len(set(pos)) == 4,
        f"{label}: residual rank order {pos}")
    req("CONFIRMED same as v6" in text, f"{label}: residuals confirm/no-reorder token")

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
        seed = TMP / "seed-HANGSYNTH7-AUDIT.md"
        seeded = text.replace("| MODE-B-STOP-NEGATIVE |", "| MODE-B-PASS |", 1)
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
