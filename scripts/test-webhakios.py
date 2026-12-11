#!/usr/bin/env python3
"""test-webhakios.py — stdlib harness for WEBHAKIOS-AUDIT.md.

Asserts: each query (Q1-Q4) verbatim in audit, verdict tokens
VERDICT-H1..H4, fetched-page URLs F1-F4, baseline sha + acpi 0-hits,
FD10 residual tokens, scoped-absence rule. --seed flips first verdict
token in a tmp copy (must FAIL rc1); production untouched.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WEBHAKIOS-AUDIT.md"
TMP = ROOT / "tmp" / "phase-webhakios"

QUERIES = [
    '"NoNameBuilder hakios a71"',
    '"Mu Silicium a71 Galaxy A71 Windows ARM"',
    '"hakios DxeCore GCD heap a71"',
    '"\\"NoNameBuilder/hakios\\" galaxy-a71 commits devices"',
]
VERDICTS = [
    "VERDICT-H1: FOUND-COUNT-98 TITLES-ABSENT-IN-FETCHED-PAGE",
    "VERDICT-H2: ABSENT-IN-FETCHED-PAGES",
    "VERDICT-H3: FOUND-DARWIN-XNU-HAKIOS ABSENT-A71-WINDOWS-IN-FETCHED-PAGES",
    "VERDICT-H4: ABSENT-IN-FETCHED-PAGES",
]
TOKENS = [
    "7f8ded7158576897706146550454d9d08b5d2837",
    "HAKIOSDIFF-AUDIT.md:15",
    "PRISTINEBUILD-AUDIT.md:24",
    "RESEARCH.md:10",
    "SECLOG-AUDIT.md:17",
    "`acpi/` 0 hits",
    "LIVE-RESIDUALS-V5: 4",
    "unmodelled photo text > EL3 CNTVCR freeze",
    "post-DXE-Heap assert",
    "https://github.com/NoNameBuilder/hakios",
    "https://github.com/NoNameBuilder/hakios/issues",
    "https://github.com/NoNameBuilder/hakios/compare/7f8ded7158576897706146550454d9d08b5d2837...HEAD",
    "https://github.com/Project-Silicium/Mu-Silicium/blob/main/Status.md",
    "Apple XNU/Darwin 26-27 on Qualcomm phones (Galaxy A71 SM-A715F)",
    "3,004 Commits",
    "Open (0)",
    "No results matched your search",
    "NoNameBuilder:7f8ded7...NoNameBuilder:e16149a",
    "Commits 98",
    "Files changed 171",
    "e16149a",
    "5941 lines (4719 loc)",
    "Absence below means absent-in-fetched-pages only, not global nonexistence.",
    "YES-COUNT-ONLY",
    "FOUND-COUNT-98",
]


def check(text, label):
    fails = []

    def req(cond, msg):
        print(f"{'ok  ' if cond else 'FAIL'}  {msg}")
        if not cond:
            fails.append(msg)

    for q in QUERIES:
        req(q in text, f"{label}: query verbatim {q[:60]!r}")
    for v in VERDICTS:
        req(v in text, f"{label}: verdict token {v[:60]!r}")
    for tok in TOKENS:
        req(tok in text, f"{label}: token {tok[:60]!r} present")
    req(text.count("VERDICT-H") >= 4, f"{label}: >=4 VERDICT-H lines")
    req("no such issue exists" not in text.lower().replace(
        "not global nonexistence", ""),
        f"{label}: no global-absence claim")
    return fails


def main():
    text = AUDIT.read_text()
    if "--seed" in sys.argv:
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-WEBHAKIOS-AUDIT.md"
        seeded = text.replace("FOUND-COUNT-98", "ABSENT-IN-FETCHED-PAGES", 1)
        flipped = seeded != text
        seed.write_text(seeded)
        print(f"seed: flipped first verdict token in {seed} (flipped={flipped})")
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
