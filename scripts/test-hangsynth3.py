#!/usr/bin/env python3
"""test-hangsynth3.py — stdlib harness for acpi/HANGSYNTH3-AUDIT.md.

Asserts: delta-row count vs token + sequential numbering, old/new verdict
pairs, delta tokens (Hob.c(169), DxeMain 283 NOT reachable, SECASSERT
75/67, HANDLEDB 24 B, FLASH-READY, RTCUEFI no-op), residual count + rank
order, tree unchanged + seclog/GUIDE8 ABSENT tokens, both exact appendix
lines. --seed flips first verdict token in a tmp copy (must FAIL rc1);
production audit untouched.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "acpi" / "HANGSYNTH3-AUDIT.md"
TMP = ROOT / "tmp" / "phase-hangsynth3"

EXPECTED = [
    ("D3-01", "DEAD", "DEAD"),
    ("D3-02", "DEAD", "DEAD"),
    ("D3-03", "DEAD", "DEAD"),
    ("D3-04", "DEAD", "DEAD"),
    ("D3-05", "—", "NO-OP"),
    ("D3-06", "—", "ENABLED"),
    ("D3-07", "—", "ABSENT"),
    ("D3-08", "SPEC-ONLY", "PENDING"),
]
APPENDIX_LINES = [
    "ASSERT [Sec] Hob.c(169): Hob != ((void *) 0)",
    "ASSERT [DxeCore] DxeMain.c(283): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)",
]
TOKENS = [
    "Hob.c(169)",
    "DxeMain 283 NOT reachable",
    "75 [Sec] sites, 67 AFTER heap",
    "none reachable-failing",
    "24 B alloc",
    "GCD priming not yet run",
    "FLASH-READY",
    "RTCUEFI no-op",
    "no hang claims",
    "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2",
    "out/Mu-a71-boot-seclog.img` | **ABSENT**",
    "GUIDE8-AUDIT.md` | **ABSENT**",
    "tree unchanged",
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
        if re.match(r"\| D3-\d+ \|", line):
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
    for line in APPENDIX_LINES:
        req(line in text, f"{label}: appendix line {line[:60]}...")

    req("LIVE-RESIDUALS-V3: 4" in text, f"{label}: LIVE-RESIDUALS-V3: 4 token")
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
        seed = TMP / "seed-HANGSYNTH3-AUDIT.md"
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
