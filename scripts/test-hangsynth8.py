#!/usr/bin/env python3
"""test-hangsynth8.py — stdlib harness for acpi/HANGSYNTH8-AUDIT.md.

Asserts: delta-row count vs token + sequential D8 numbering, old/new
verdict pairs, feed-restored tokens (89034cbb, mu_basecore-89034cbb,
cfb93724, fetch rc0, PIN-MISMATCH, 8f10084c ABSENT, GenFw/Gate3A in
found dir, sentinel equal, restored!=approved, sweet-repo device path,
SM8550 rc1 REQUIRED_SOC_COMMIT, MODE-A CONTENT/name gate,
UNSPECIFIED-PENDING, STOP v2 + Gate 3A, per-row boot-cause NONE +
build-readiness), residual count + rank order, tree-leaf count
statement (TREE-LEAVES: 14 + DT-01..DT-14 == 14).
--seed flips first verdict token in a tmp copy (must FAIL rc1).
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "acpi" / "HANGSYNTH8-AUDIT.md"
TMP = ROOT / "tmp" / "phase-hangsynth8"

EXPECTED = [
    ("D8-01", "—", "FETCH-RC0"),
    ("D8-02", "—", "PIN-MISMATCH"),
    ("D8-03", "—", "SWEET-REPO-DEVICE-PATH"),
    ("D8-04", "—", "EXAMPLE-DEAD-END"),
]
TOKENS = [
    "89034cbb",
    "mu_basecore-89034cbb",
    "cfb93724",
    "fetch rc0",
    "PIN-MISMATCH",
    "8f10084c ABSENT",
    "expected 8f10084c ABSENT",
    "GenFw/Gate3A in found dir",
    "sentinel equal",
    "restored≠approved",
    "sweet-repo device path",
    "SM8550 example rc1 REQUIRED_SOC_COMMIT",
    "REQUIRED_SOC_COMMIT",
    "boot-cause NONE expected",
    "CONTENT present at 89034cbb",
    "NAME gate fails",
    "FD12SPEC2 exact-name",
    "MODE-A gate restated (FD12SPEC2 exact-name)",
    "GenFw exec",
    "UNSPECIFIED-PENDING",
    "FEEDHASH",
    "hash-analysis in flight",
    "STOP v2",
    "Gate 3A",
    "Gate3A in found dir",
    "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2",
    "NO outcome claim",
    "ABSENT at snapshot 2026-12-12T01:19:08+02:00",
    "ABSENT-build",
    "r09rev still ABSENT-build",
    "feed-name decision precedes R09 retry",
    "B1 completes only after feed restore + R09 retry PASS",
    "OUTCOME R26/SPLITSPEC",
    "no rank change without photo",
    "1564672B",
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
        if re.match(r"\| D8-\d+ \|", line):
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

    req("LIVE-RESIDUALS-V8: 4" in text, f"{label}: LIVE-RESIDUALS-V8: 4 token")
    sec = text.split("## 3.", 1)[1].split("## 4.", 1)[0] if "## 3." in text else ""
    pos = [sec.find(r) for r in RANKS]
    req(all(p >= 0 for p in pos) and pos == sorted(pos) and len(set(pos)) == 4,
        f"{label}: residual rank order {pos}")
    req("CONFIRMED same as v7" in text, f"{label}: residuals confirm/no-reorder token")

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
        seed = TMP / "seed-HANGSYNTH8-AUDIT.md"
        seeded = text.replace("| FETCH-RC0 |", "| FETCH-FAIL |", 1)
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
