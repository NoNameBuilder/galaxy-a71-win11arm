#!/usr/bin/env python3
"""test-outcome3.py — stdlib harness for OUTCOME3 r11rev delta in OUTCOME-AUDIT.md.

Mode: EDIT case — OUTCOME3 added dedicated R25 r11rev row (none existed).
Asserts: r11rev img token, cacbb7ad sha prefix/full, single R25 row,
DECISION-ROWS 27 count, B1-photo-sequence + SPLITSPEC order wording,
oversize-flag gate style on R25 line, R11FD2 snapshot row, live img size.
--seed flips sha prefix cacbb7ad->0acbb7ad and DECISION-ROWS: 27->26
in tmp copy (must FAIL rc1).
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "OUTCOME-AUDIT.md"
IMG = ROOT / "out" / "Mu-a71-boot-r11rev.img"
TMP = ROOT / "tmp" / "phase-outcome3"
FULL_SHA = "cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b"

TOKENS = [
    "out/Mu-a71-boot-r11rev.img",
    "cacbb7ad",
    FULL_SHA,
    "cacbb7ad…0aab4b",
    "(B1-split R11-only)",
    "flash-gated-on-B1-photo-sequence",
    "revert R08 first, then R11/R09",
    "moves to V-R09only, then V-R11only",
    "R08 only PRE-DxeCore-RED row of R08/R09/R11",
    "1564672 B (>1533952 B, fit NOT claimed)",
    "oversize-flag `out/Mu-a71-boot-r11rev.img`",
    "R11FD2-AUDIT.md` (sibling) | PRESENT",
    "001cf95b",
    "DECISION-ROWS: 27",
    "Delta 2026-12-12 (OUTCOME3)",
]


def check(text, label):
    fails = []

    def req(cond, msg):
        print(f"{'ok  ' if cond else 'FAIL'}  {msg}")
        if not cond:
            fails.append(msg)

    for tok in TOKENS:
        req(tok in text, f"{label}: token {tok[:70]!r} present")
    req(len(re.findall(r"\| R25 \|", text)) == 1, f"{label}: R25 row single")
    m = re.search(r"DECISION-ROWS: (\d+)", text)
    req(m is not None and len(re.findall(r"\| R\d\d \|", text)) == int(m.group(1)) == 27,
        f"{label}: DECISION-ROWS 27 == R-row count")
    r25 = [ln for ln in text.splitlines() if ln.startswith("| R25 |")]
    req(len(r25) == 1 and "cacbb7ad…0aab4b" in r25[0] and "oversize-flag" in r25[0]
        and "1564672 B (>1533952 B, fit NOT claimed)" in r25[0],
        f"{label}: R25 line sha-prefix + oversize gate")
    req("r11rev.img` | ABSENT" not in text and "r11rev ABSENT" not in text
        and "Mu-a71-boot-r11rev.img` — **ABSENT" not in text,
        f"{label}: no stale r11rev ABSENT claim")
    req(IMG.exists() and IMG.stat().st_size == 1564672,
        f"{label}: live img size 1564672")
    return fails


def main():
    text = AUDIT.read_text()
    if "--seed" in sys.argv:
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-OUTCOME-AUDIT.md"
        seed.write_text(text.replace("cacbb7ad", "0acbb7ad")
                        .replace("DECISION-ROWS: 27", "DECISION-ROWS: 26"))
        print(f"seed: flipped cacbb7ad->0acbb7ad + DECISION-ROWS: 27->26 in {seed}")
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
