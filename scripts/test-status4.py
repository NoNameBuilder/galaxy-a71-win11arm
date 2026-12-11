#!/usr/bin/env python3
"""STATUS4 harness: stdlib only, named audits only, <=200KB each."""
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "STATUS4-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-status4")
MAX = 200 * 1024

# (relative path, token that must appear if file is within size cap)
SOURCES = [
    ("STATUS3-AUDIT.md", "CLAIMS: 12"),
    ("STATUS3-AUDIT.md", "FEEDHASH_VERDICT=HASH-EXPLAINED"),
    ("FEEDRESTORE5-AUDIT.md", "STOP-NEGATIVE-FETCH-RC1"),
    ("FEEDRESTORE5-AUDIT.md", "schema_version = 2 requires [board] soc_source and os_profile"),
    ("FEEDRESTORE6-AUDIT.md", "STOP-NEGATIVE-P1-NOT-UNIQUE"),
    ("FEEDRESTORE6-AUDIT.md", "FETCH_RC=NOT-ATTEMPTED"),
    ("RELEASE5-AUDIT.md", "CHAIN-GENFW-BINARY=ABSENT"),
    ("RELEASE5-AUDIT.md", "BLOCKER-REFINED: 1"),
    ("RELEASE5-AUDIT.md", "PASS: 0 BLOCKED: 7"),
    ("ASSETS5-AUDIT.md", "DF_FREE 7835652096"),
    ("ASSETS5-AUDIT.md", "393732096"),
    ("GENFW2-AUDIT.md", "GENFW-PRODUCIBLE-SPEC-RECORDED"),
    ("acpi/HANGSYNTH9-AUDIT.md", "READINESS-CHAIN: BLOCKED-L1"),
    ("acpi/HANGSYNTH9-AUDIT.md", "ABSENT-build"),
    ("PUSH76-AUDIT.md", "d5e45c14620f6ece996fe91a160fe3c172698473"),
    ("PUSH76-AUDIT.md", "60420237502ef9c4d2612994a6a9f87a0f6368fd"),
    ("PUSH75B-AUDIT.md", "60420237502ef9c4d2612994a6a9f87a0f6368fd"),
]

AUDIT_TOKENS = [
    "d5e45c1",
    "d5e45c14620f6ece996fe91a160fe3c172698473",
    "60420237",
    "60420237502ef9c4d2612994a6a9f87a0f6368fd",
    "75489cf",
    "v0.1.0-alpha",
    "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb",
    "v0.2.0-alpha-absent",
    "CLAIMS: 12",
    "CHANGED: 3",
    "UNCHANGED: 9",
    "7835652096",
    "393732096",
    "7355564032",
    "7955873792",
    "7441920000",
    "7998124032",
    "513953792",
    "mu_basecore-8f10084c",
    "mu_basecore-89034cbb",
    "FEEDHASH_VERDICT=HASH-EXPLAINED",
    "FEEDRESTORE5_VERDICT=STOP-NEGATIVE-FETCH-RC1",
    "FETCH_RC=1",
    "schema_version = 2 requires [board] soc_source and os_profile",
    "FEEDRESTORE6_VERDICT=STOP-NEGATIVE-P1-NOT-UNIQUE",
    "BOARD_EDIT=0",
    "FETCH_ATTEMPT=0",
    "FETCH_RC=NOT-ATTEMPTED",
    "c9b5e82dfeb0957dd108c1a5fbcef6786f47f6594c192097cde3a5b81da8eb4c",
    "GENFW2_VERDICT=GENFW-PRODUCIBLE-SPEC-RECORDED",
    "CHAIN-FEED-NAME=ABSENT",
    "CHAIN-GENFW-BINARY=ABSENT",
    "CHAIN-GENFW-BINARY",
    "CHAIN-GENFDS-AT-EXPECTED=ABSENT",
    "GENFDS-IN-FOUND=PRESENT",
    "CHAIN-BUILD=ABSENT",
    "READINESS-CHAIN: BLOCKED-L1",
    "ABSENT-build",
    "No photo received/transcribed",
    "PASS: 0 BLOCKED: 7",
    "BLOCKER-REFINED: 1",
    "PUSH76-AUDIT.md",
    "acpi/HANGSYNTH9-AUDIT.md",
    "FEEDRESTORE6-AUDIT.md",
    "companion refetch heavy",
    "PRESENT at inventory",
    "## Delta table",
    "## Build-chain",
    "## Git / tags",
    "## Disk",
    "## Harness / seed / cleanup",
]


def check(path):
    fails = []
    try:
        text = open(path, encoding="utf-8", errors="replace").read()
    except OSError as e:
        return [f"cannot read {path}: {e}"]
    for tok in AUDIT_TOKENS:
        if tok not in text:
            fails.append(f"missing audit token: {tok!r}")
    return fails


def source_checks():
    fails = []
    seen = {}
    for rel, tok in SOURCES:
        p = os.path.join(ROOT, rel)
        if rel not in seen:
            try:
                seen[rel] = os.path.getsize(p)
            except OSError as e:
                fails.append(f"cannot stat {rel}: {e}")
                seen[rel] = None
                continue
            print(f"SIZE {rel} {seen[rel]}")
            if seen[rel] > MAX:
                print(f"SKIP-WITH-TOKEN {rel} size={seen[rel]} >200KB")
        if seen[rel] is None or seen[rel] > MAX:
            continue
        text = open(p, encoding="utf-8", errors="replace").read()
        if tok not in text:
            fails.append(f"missing source token {tok!r} in {rel}")
    return fails


def main():
    seed = "--seed" in sys.argv
    target = AUDIT
    if seed:
        os.makedirs(SCRATCH, exist_ok=True)
        target = os.path.join(SCRATCH, "seed-audit.md")
        text = open(AUDIT, encoding="utf-8").read()
        flipped = text.replace("60420237", "6042023X")
        assert flipped != text
        open(target, "w", encoding="utf-8").write(flipped)
        print(f"SEED flipped token 60420237->6042023X in {target}")
    fails = check(target)
    if not seed:
        fails += source_checks()
    for f in fails:
        print(f"FAIL {f}")
    if seed:
        shutil.rmtree(SCRATCH, ignore_errors=True)
    if fails:
        print(f"RESULT FAIL ({len(fails)} fails)")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
