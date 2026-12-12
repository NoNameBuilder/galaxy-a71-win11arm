#!/usr/bin/env python3
"""test-hangsynth9.py — stdlib harness for acpi/HANGSYNTH9-AUDIT.md.

Asserts: delta-row count vs token + sequential D9 numbering, old/new
verdict pairs, chain tokens (soc_source, os_profile,
cfb93724a06ff86ff5ba971413368a7809ee42a5 full-commit token,
HASH-EXPLAINED both sha1 inputs, schema2 fetch rc1 verbatim error,
FEEDRESTORE6 ABSENT-snapshot state, GENFW2 producible spec, FEEDDECIDE
OPTION A/B/C + census 90/46, schema_version = 2, L1..L5 link tokens,
per-row boot-cause NONE + build-readiness), residual count + rank
order, tree-leaf count statement (TREE-LEAVES: 14 + DT-01..DT-14 ==14
and DT lines verbatim vs HANGSYNTH8 §4).
--seed flips first verdict token in a tmp copy (must FAIL rc1).
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "acpi" / "HANGSYNTH9-AUDIT.md"
V8 = ROOT / "acpi" / "HANGSYNTH8-AUDIT.md"
TMP = ROOT / "tmp" / "phase-hangsynth9"

EXPECTED = [
    ("D9-01", "—", "HASH-EXPLAINED"),
    ("D9-02", "—", "STOP-NEGATIVE-FETCH-RC1"),
    ("D9-03", "—", "COMPANION-FIELDS-REQUIRED-PENDING"),
    ("D9-04", "—", "GENFW-PRODUCIBLE-SPEC-RECORDED"),
]
FULL_COMMIT = "cfb93724a06ff86ff5ba971413368a7809ee42a5"
TOKENS = [
    "soc_source",
    "[board] soc_source",
    "os_profile",
    FULL_COMMIT,
    "HASH-EXPLAINED",
    "FEEDHASH_VERDICT=HASH-EXPLAINED",
    'sha1("https://github.com/microsoft/mu_basecore.git\\ncfb93724a06ff86ff5ba971413368a7809ee42a5")[:8]=8f10084c',
    'sha1("https://github.com/microsoft/mu_basecore.git\\nrelease/202608")[:8]=89034cbb',
    "release/202608",
    "89034cbb",
    "8f10084c",
    "mu_basecore-8f10084c",
    "mu_basecore-89034cbb",
    "schema_version = 2",
    "STOP-NEGATIVE-FETCH-RC1",
    "fetch rc1",
    "schema_version = 2 requires [board] soc_source and os_profile",
    "COMPANION-FIELDS-REQUIRED-PENDING",
    "FEEDRESTORE6-AUDIT.md",
    "ABSENT at snapshot 2026-12-12T01:25:22+02:00",
    "companion-fields refetch in flight/heavy",
    "state only",
    "NO outcome",
    "GENFW2_VERDICT=GENFW-PRODUCIBLE-SPEC-RECORDED",
    "GENFW-PRODUCIBLE-SPEC-RECORDED",
    "BaseTools/Source/C/bin/GenFw",
    "SPEC-ONLY-NO-ACTION-TAKEN",
    "OPTION A",
    "OPTION B",
    "OPTION C",
    "90 matching lines in 46 files",
    "UNSPECIFIED-PENDING",
    "content-yes/name-no",
    "boot-cause NONE expected",
    "L1 exact-name dir ABSENT",
    "L2 GenFw binary ABSENT",
    "L3 feed GenFds PRESENT-found-only",
    "L4 R09 retry ABSENT-build",
    "L5 FD12 ABSENT-pass",
    "READINESS-CHAIN: BLOCKED-L1",
    "FfsInfStatement.py",
    "Section.py",
    "Trying to apply common rule",
    "is not same with file type",
    "43B",
    "STOP v2",
    "Gate 3A",
    "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2",
    "ABSENT-build",
    "r09rev still ABSENT-build",
    "B1 completes only after feed restore + R09 retry PASS",
    "OUTCOME R26/SPLITSPEC",
    "no rank change without photo",
    "1564672B",
    "chain links in order",
    "words only",
]
RANKS = ["Unmodelled photo text", "EL3 CNTVCR freeze",
         "Live corruption", "Joint memmap interaction"]
LINKS = ["L1 exact-name dir ABSENT", "L2 GenFw binary ABSENT",
         "L3 feed GenFds PRESENT-found-only", "L4 R09 retry ABSENT-build",
         "L5 FD12 ABSENT-pass"]


def check(text, label):
    fails = []

    def req(cond, msg):
        print(f"{'ok  ' if cond else 'FAIL'}  {msg}")
        if not cond:
            fails.append(msg)

    pairs = []
    d9lines = []
    for line in text.splitlines():
        if re.match(r"\| D9-\d+ \|", line):
            cells = [c.strip() for c in line.split("|")]
            pairs.append((cells[1], cells[3], cells[4]))
            d9lines.append(line)
    m = re.search(r"DELTA-ROWS: (\d+)", text)
    req(m is not None, f"{label}: DELTA-ROWS token present")
    if m:
        req(len(pairs) == int(m.group(1)),
            f"{label}: delta rows {len(pairs)} == token {m.group(1)}")
    req(pairs == EXPECTED, f"{label}: old/new verdict pairs match expected")
    if pairs != EXPECTED:
        print(f"  got:      {pairs}")
        print(f"  expected: {EXPECTED}")
    req(len(d9lines) == 4 and all("boot-cause NONE" in l for l in d9lines),
        f"{label}: boot-cause NONE on every D9 row ({len(d9lines)} rows)")
    req(len(d9lines) == 4 and all("build-readiness" in l for l in d9lines),
        f"{label}: build-readiness effect on every D9 row")

    for tok in TOKENS:
        req(tok in text, f"{label}: token {tok[:60]!r} present")

    sec2 = text.split("## 2.", 1)[1].split("## 3.", 1)[0] if "## 2." in text else ""
    pos = [sec2.find(x) for x in LINKS]
    req(all(p >= 0 for p in pos) and pos == sorted(pos),
        f"{label}: chain L1..L5 order {pos}")

    req("LIVE-RESIDUALS-V9: 4" in text, f"{label}: LIVE-RESIDUALS-V9: 4 token")
    sec = text.split("## 3.", 1)[1].split("## 4.", 1)[0] if "## 3." in text else ""
    pos = [sec.find(r) for r in RANKS]
    req(all(p >= 0 for p in pos) and pos == sorted(pos) and len(set(pos)) == 4,
        f"{label}: residual rank order {pos}")
    req("CONFIRMED same as v8" in text, f"{label}: residuals confirm/no-reorder token")

    m2 = re.search(r"TREE-LEAVES: (\d+)", text)
    req(m2 is not None and m2.group(1) == "14",
        f"{label}: TREE-LEAVES: 14 token")
    leaves = re.findall(r"^\| DT-(\d+) \|", text, re.M)
    req(leaves == [f"{i:02d}" for i in range(1, 15)],
        f"{label}: tree-leaf count statement DT-01..DT-14 ==14 ({leaves})")
    req("Tree-leaf count statement: TREE-LEAVES: 14" in text,
        f"{label}: tree-leaf count statement verbatim")
    req("14 leaves unchanged" in text, f"{label}: 14 leaves unchanged token")
    dt = [l for l in text.splitlines() if re.match(r"\| DT-\d+ \|", l)]
    try:
        v8dt = [l for l in V8.read_text().splitlines()
                if re.match(r"\| DT-\d+ \|", l)]
        req(dt == v8dt, f"{label}: DT lines verbatim vs HANGSYNTH8 ({len(dt)}=={len(v8dt)})")
    except OSError as e:
        req(False, f"{label}: DT verbatim vs HANGSYNTH8 read ({e})")
    return fails


def main():
    text = AUDIT.read_text()
    if "--seed" in sys.argv:
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-HANGSYNTH9-AUDIT.md"
        seeded = text.replace("| HASH-EXPLAINED |", "| HASH-UNEXPLAINED |", 1)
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
