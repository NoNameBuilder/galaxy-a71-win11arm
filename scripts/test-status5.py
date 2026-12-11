#!/usr/bin/env python3
"""STATUS5 harness: stdlib only, named audits only, <=200KB each."""
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "STATUS5-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-status5")
MAX = 200 * 1024

SOURCES = [
    ("STATUS4-AUDIT.md", "CLAIMS: 12"),
    ("STATUS4-AUDIT.md", "CHANGED: 3"),
    ("FEEDRESTORE6-AUDIT.md", "STOP-NEGATIVE-P1-NOT-UNIQUE"),
    ("FEEDRESTORE6-AUDIT.md", "c9b5e82dfeb0957dd108c1a5fbcef6786f47f6594c192097cde3a5b81da8eb4c"),
    ("FEEDRESTORE7-AUDIT.md", "FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE"),
    ("FEEDRESTORE7-AUDIT.md", "e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191"),
    ("RELEASE5-AUDIT.md", "PASS: 0 BLOCKED: 7"),
    ("RELEASE5-AUDIT.md", "BLOCKER-REFINED: 1"),
    ("GENFW2-AUDIT.md", "GENFW-PRODUCIBLE-SPEC-RECORDED"),
    ("GENFW2-AUDIT.md", "VERDICT-A-IN-TREE-GENFDS"),
    ("acpi/HANGSYNTH9-AUDIT.md", "READINESS-CHAIN: BLOCKED-L1"),
    ("DISKGUARD2-AUDIT.md", "7835652096"),
    ("DISKGUARD2-AUDIT.md", "7358517248"),
    ("PUSH77-AUDIT.md", "165af4d2f5e7ce8d83e8c421bbfc36322a5f2aec"),
    ("PUSH76-AUDIT.md", "d5e45c14620f6ece996fe91a160fe3c172698473"),
]

AUDIT_TOKENS = [
    "165af4d",
    "165af4d2f5e7ce8d83e8c421bbfc36322a5f2aec",
    "d5e45c1",
    "d5e45c14620f6ece996fe91a160fe3c172698473",
    "v0.1.0-alpha",
    "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb",
    "v0.2.0-alpha-absent",
    "CLAIMS: 12",
    "CHANGED: 4",
    "UNCHANGED: 8",
    "8676671488",
    "1234751488",
    "8676556800",
    "1234636800",
    "7835652096",
    "7355564032",
    "7955873792",
    "7441920000",
    "7998124032",
    "mu_basecore-8f10084c",
    "mu_basecore-89034cbb",
    "lexists=True",
    "CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS",
    "FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE",
    "SYMLINK_CREATED=1",
    "BOARD_EDIT=1",
    "FETCH_ATTEMPT=0",
    "e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191",
    "c9b5e82dfeb0957dd108c1a5fbcef6786f47f6594c192097cde3a5b81da8eb4c",
    "FEEDRESTORE6_VERDICT=STOP-NEGATIVE-P1-NOT-UNIQUE",
    "FEEDHASH_VERDICT=HASH-EXPLAINED",
    "GENFW2_VERDICT=GENFW-PRODUCIBLE-SPEC-RECORDED",
    "CHAIN-GENFW-BINARY=ABSENT",
    "VERDICT-A-IN-TREE-GENFDS",
    "CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT",
    "GENFDS-IN-FOUND=PRESENT",
    "56034",
    "6664",
    "ABSENT-build",
    "CHAIN-BUILD=ABSENT",
    "READINESS-CHAIN: BLOCKED-L2",
    "READINESS-CHAIN: BLOCKED-L1",
    "No photo received/transcribed",
    "PASS: 0 BLOCKED: 7",
    "BLOCKER-REFINED: 1",
    "RELEASE6-AUDIT.md` ABSENT",
    "FEEDRESTORE7-AUDIT.md",
    "DISKGUARD2-AUDIT.md",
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


def live_print():
    try:
        free = shutil.disk_usage(ROOT).free
        feeds = "/home/signalss/a71/UniXNU/out/feeds"
        names = sorted(os.listdir(feeds)) if os.path.isdir(feeds) else []
        p8 = os.path.join(feeds, "mu_basecore-8f10084c")
        print(f"LIVE_SNAPSHOT DF_FREE {free} FEEDS_COUNT {len(names)} "
              f"8f_lexists={os.path.lexists(p8)} 8f_islink={os.path.islink(p8)} "
              f"8f_exists={os.path.exists(p8)} (snapshot-only, not asserted)")
    except Exception as e:
        print(f"LIVE_SNAPSHOT_ERR {e} (snapshot-only, not asserted)")


def main():
    seed = "--seed" in sys.argv
    target = AUDIT
    if seed:
        os.makedirs(SCRATCH, exist_ok=True)
        target = os.path.join(SCRATCH, "seed-audit.md")
        text = open(AUDIT, encoding="utf-8").read()
        flipped = text.replace("165af4d", "165af4X")
        assert flipped != text
        open(target, "w", encoding="utf-8").write(flipped)
        print(f"SEED flipped token 165af4d->165af4X in {target}")
    fails = check(target)
    if not seed:
        fails += source_checks()
        live_print()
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
