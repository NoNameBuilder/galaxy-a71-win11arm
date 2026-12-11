#!/usr/bin/env python3
"""test-hangsynth2.py — stdlib harness for acpi/HANGSYNTH2-AUDIT.md.

Asserts: registry v2 row count + DEAD/LIVE split vs token, candidate
names (R01, Gcd2357, Cap128, MemProt339), snapshot-absent tokens,
live-residual + tree-leaf counts vs tokens, variant spec names,
appendix exact lines. --seed flips first verdict token in a tmp copy
(must FAIL rc1); production audit untouched.
"""
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "acpi" / "HANGSYNTH2-AUDIT.md"
TMP = ROOT / "tmp" / "phase-hangsynth2"

CANDIDATES = ["R01", "Gcd2357", "Cap128", "MemProt339"]
SPECS = ["FD2S-SECL", "FD12-MM-R09R18", "FD12-MM-R11OFF",
         "FD12-MM-R08OFF+R09R18", "FD12-MM-FULLREV", "FD12-NODWC3",
         "FD12-MP-FLOOR", "READBACK-SPEC"]
APPENDIX_LINES = [
    "ASSERT [DxeCore] Gcd.c(2518): Length >= MinimalMemorySizeNeeded",
    "ASSERT [DxeCore] Gcd.c(2791): Length >= MinimalMemorySizeNeeded",
    "ASSERT [DxeCore] MemoryProtectionSupport.c(529): (*Length & 0xFFF) == 0",
    "ASSERT [DxeCore] CheckSum.c(118): (Length & 0x1) == 0",
    "ASSERT [DxeCore] MemoryProtectionSupport.c(528): (*PhysicalStart & 0xFFF) == 0",
    "ASSERT [DxeCore] Page.c(2171): ((MergeGcdMapEntry.EndAddress - MergeGcdMapEntry.BaseAddress + 1) & 0xFFF) == 0",
    "ASSERT [DxeCore] Gcd.c(2357): ((BOOLEAN)(0==1))",
    "ASSERT [Sec] MemoryInitPei.c(50): MemoryDescriptorCount - 1 < MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT",
    "ASSERT [DxeCore] MemoryProtection.c(339): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)",
    "ASSERT [DxeCore] DxeMain.c(283): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)",
]


def check(text, label):
    fails = []

    def req(cond, msg):
        print(f"{'ok  ' if cond else 'FAIL'}  {msg}")
        if not cond:
            fails.append(msg)

    rows = re.findall(r"^\| RO2-(\d+) \|.*\| (DEAD|LIVE) \|", text, re.M)
    dead = sum(1 for _, v in rows if v == "DEAD")
    live = sum(1 for _, v in rows if v == "LIVE")
    m = re.search(r"REGISTRY-V2-ROWS: (\d+) DEAD=(\d+) LIVE=(\d+)", text)
    req(m is not None, f"{label}: REGISTRY-V2-ROWS token present")
    if m:
        tot, d, l = (int(x) for x in m.groups())
        req(len(rows) == tot, f"{label}: registry rows {len(rows)} == token {tot}")
        req(dead == d and live == l, f"{label}: DEAD/LIVE {dead}/{live} == token {d}/{l}")
        req(tot == 29 and d == 27 and l == 2, f"{label}: token values 29/27/2")
    req([int(n) for n, _ in rows] == list(range(1, len(rows) + 1)),
        f"{label}: RO2 numbering sequential 1..{len(rows)}")

    for name in CANDIDATES:
        req(name in text, f"{label}: candidate name {name!r} present")
    for spec in SPECS:
        req(spec in text, f"{label}: variant spec {spec!r} present")
    for line in APPENDIX_LINES:
        req(line in text, f"{label}: appendix line {line[:60]}...")

    req("HANDLEDB-AUDIT.md` | **ABSENT**" in text, f"{label}: HANDLEDB ABSENT token")
    req("SECASSERT-AUDIT.md` | **ABSENT**" in text, f"{label}: SECASSERT ABSENT token")
    req("LIVE-RESIDUALS: 4" in text, f"{label}: LIVE-RESIDUALS: 4 token")

    leaves = re.findall(r"^\| DT-(\d+) \|", text, re.M)
    m2 = re.search(r"TREE-LEAVES: (\d+)", text)
    req(m2 is not None and len(leaves) == int(m2.group(1)),
        f"{label}: tree leaves {len(leaves)} == token {m2.group(1) if m2 else '?'}")
    req([int(n) for n in leaves] == list(range(1, len(leaves) + 1)),
        f"{label}: DT numbering sequential 1..{len(leaves)}")
    for path in ("FD2=C", "pristine A1", "pristine A2", "boot11 D", "D-later", "D-different"):
        req(path in text, f"{label}: tree path {path!r} present")
    return fails


def main():
    text = AUDIT.read_text()
    if "--seed" in sys.argv:
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-HANGSYNTH2-AUDIT.md"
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
