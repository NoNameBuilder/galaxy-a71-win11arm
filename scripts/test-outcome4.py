#!/usr/bin/env python3
"""test-outcome4.py — stdlib harness for OUTCOME4 r09rev delta in OUTCOME-AUDIT.md.

Mode: EDIT case, pending-build — OUTCOME4 added dedicated R26 r09rev row
(none existed); R09FD3 audit is STOP NEGATIVE with no FD/img, so no
size/sha is claimed for r09rev. Asserts: r09rev img token, single R26
row, (B1-split R09-only), flash-gated-on-B1-photo-sequence, sequence
R08->R11->R09 + SPLITSPEC quoted wording, pending-build oversize gate
on R26 and section-2 lines (no 1564672 size token on those lines),
R09FD3 STOP snapshot + R09SPEC 87 desc / Heap 2/1 expect, DECISION-ROWS
26 count. No live img stat/hash (sibling asset may be written elsewhere).
--seed flips row-id token | R26 | -> | R96 | in tmp copy (must FAIL rc1).
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "OUTCOME-AUDIT.md"
TMP = ROOT / "tmp" / "phase-outcome4"

TOKENS = [
    "out/Mu-a71-boot-r09rev.img",
    "r09rev",
    "(B1-split R09-only)",
    "flash-gated-on-B1-photo-sequence",
    "sequence R08→R11→R09",
    "moves to V-R09only, then V-R11only",
    "R08 only PRE-DxeCore-RED row of R08/R09/R11",
    "revert R08 first",
    "oversize-flag pending-build `out/Mu-a71-boot-r09rev.img`",
    "pending-build",
    "R09FD3-AUDIT.md` (sibling) | PRESENT STOP NEGATIVE",
    "STOP NEGATIVE",
    "87 desc",
    "Heap 2/1",
    "V-R09only expect 87 desc, Heap 2/1",
    "DECISION-ROWS: 26",
    "Delta 2026-12-12 (OUTCOME4)",
]


def check(text, label):
    fails = []

    def req(cond, msg):
        print(f"{'ok  ' if cond else 'FAIL'}  {msg}")
        if not cond:
            fails.append(msg)

    for tok in TOKENS:
        req(tok in text, f"{label}: token {tok[:70]!r} present")
    req(len(re.findall(r"\| R26 \|", text)) == 1, f"{label}: R26 row single")
    m = re.search(r"DECISION-ROWS: (\d+)", text)
    req(m is not None and len(re.findall(r"\| R\d\d \|", text)) == int(m.group(1)) == 26,
        f"{label}: DECISION-ROWS 26 == R-row count")
    r26 = [ln for ln in text.splitlines() if ln.startswith("| R26 |")]
    req(len(r26) == 1 and "(B1-split R09-only)" in r26[0]
        and "flash-gated-on-B1-photo-sequence" in r26[0]
        and "sequence R08→R11→R09" in r26[0]
        and "oversize-flag pending-build" in r26[0]
        and "pending-build" in r26[0] and "1564672" not in r26[0],
        f"{label}: R26 line B1-split + sequence + pending-build oversize gate, no invented size")
    gate = [ln for ln in text.splitlines()
            if ln.startswith("| `out/Mu-a71-boot-r09rev.img` | pending-build |")]
    req(len(gate) == 1 and "pending-build" in gate[0] and "1564672" not in gate[0],
        f"{label}: section-2 r09rev gate row pending-build, no invented size")
    req("Mu-a71-boot-r09rev.img` — present" not in text
        and "r09rev.img` 1564672" not in text,
        f"{label}: no invented present/size claim for r09rev")
    return fails


def main():
    text = AUDIT.read_text()
    if "--seed" in sys.argv:
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-OUTCOME-AUDIT.md"
        seed.write_text(text.replace("| R26 |", "| R96 |"))
        print(f"seed: flipped row-id token | R26 | -> | R96 | in {seed}")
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
