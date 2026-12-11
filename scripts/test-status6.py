#!/usr/bin/env python3
"""STATUS6 harness: stdlib only, named audits only, <=200KB each."""
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "STATUS6-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-status6")
MAX = 200 * 1024
FEEDS = "/home/signalss/a71/UniXNU/out/feeds"

SOURCES = [
    ("STATUS5-AUDIT.md", "CLAIMS: 12"),
    ("STATUS5-AUDIT.md", "CHAIN-GENFW-BINARY=ABSENT"),
    ("STATUS5-AUDIT.md", "165af4d2f5e7ce8d83e8c421bbfc36322a5f2aec"),
    ("TMPRM4-AUDIT.md", "347161698"),
    ("TMPRM4-AUDIT.md", "9040936960"),
    ("GENFW3-AUDIT.md", "GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0"),
    ("GENFW3-AUDIT.md", "GENFW_SIZE=335784"),
    ("RELEASE7-AUDIT.md", "PASS: 0 BLOCKED: 7"),
    ("RELEASE7-AUDIT.md", "READINESS-CHAIN: BLOCKED-L2"),
    ("RELEASE6-AUDIT.md", "PASS: 0 BLOCKED: 7"),
    ("acpi/HANGSYNTH10-AUDIT.md", "READINESS-CHAIN: BLOCKED-L2"),
    ("acpi/HANGSYNTH10-AUDIT.md", "347161698"),
    ("PUSH78-AUDIT.md", "c8772353a42a45680e0e2192825bd9189b33508e"),
]

AUDIT_TOKENS = [
    "4d903151",
    "4d903151c80664a52c03a27ea4cd289f67d14fad",
    "c8772353",
    "c8772353a42a45680e0e2192825bd9189b33508e",
    "165af4d",
    "165af4d2f5e7ce8d83e8c421bbfc36322a5f2aec",
    "v0.1.0-alpha",
    "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb",
    "v0.2.0-alpha-absent",
    "CLAIMS: 12",
    "CHANGED: 3",
    "UNCHANGED: 9",
    "9040936960",
    "9018195968",
    "9014448128",
    "1572528128",
    "8676671488",
    "7441920000",
    "347161698",
    "mu_basecore-8f10084c",
    "mu_basecore-89034cbb",
    "readlink=mu_basecore-89034cbb",
    "feeds count 2",
    "lexists=True",
    "CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS",
    "FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE",
    "SYMLINK_CREATED=1",
    "FETCH_ATTEMPT=0",
    "e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191",
    "GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0",
    "GENFW_SIZE=335784",
    "335784",
    "CHAIN-L2-GENFW-BINARY=PRESENT",
    "CHAIN-GENFW-BINARY=ABSENT",
    "CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT",
    "GENFDS-IN-FOUND=PRESENT",
    "56034",
    "6664",
    "ABSENT-build",
    "CHAIN-BUILD=ABSENT",
    "READINESS-CHAIN: BLOCKED-L4",
    "READINESS-CHAIN: BLOCKED-L2",
    "No photo received/transcribed",
    "PASS: 0 BLOCKED: 7",
    "BLOCKER-REFINED: 1",
    "PUSH79-AUDIT.md` ABSENT",
    "GENFW3-AUDIT.md",
    "RELEASE7-AUDIT.md",
    "acpi/HANGSYNTH10-AUDIT.md",
    "TMPRM4-AUDIT.md",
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


def live_checks():
    fails = []
    try:
        free = shutil.disk_usage(ROOT).free
        names = sorted(os.listdir(FEEDS)) if os.path.isdir(FEEDS) else []
        p8 = os.path.join(FEEDS, "mu_basecore-8f10084c")
        target = os.readlink(p8) if os.path.islink(p8) else "-"
        gf = os.path.join(p8, "BaseTools/Source/C/bin/GenFw")
        print(f"LIVE DF_FREE {free} (snapshot-only, not asserted) "
              f"FEEDS_COUNT {len(names)} FEEDS {names} "
              f"8f_lexists={os.path.lexists(p8)} 8f_islink={os.path.islink(p8)} "
              f"readlink={target} "
              f"GenFw_lexists={os.path.lexists(gf)} "
              f"GenFw_size={os.path.getsize(gf) if os.path.lexists(gf) else '-'}")
        if names != ["mu_basecore-89034cbb", "mu_basecore-8f10084c"]:
            fails.append(f"live feeds mismatch: {names!r}")
        if target != "mu_basecore-89034cbb":
            fails.append(f"live readlink mismatch: {target!r}")
        if not os.path.lexists(gf):
            fails.append("live GenFw via expected path absent")
    except Exception as e:
        fails.append(f"live check error: {e}")
    return fails


def main():
    seed = "--seed" in sys.argv
    target = AUDIT
    if seed:
        os.makedirs(SCRATCH, exist_ok=True)
        target = os.path.join(SCRATCH, "seed-audit.md")
        text = open(AUDIT, encoding="utf-8").read()
        flipped = text.replace("4d903151", "4d90315X")
        assert flipped != text
        open(target, "w", encoding="utf-8").write(flipped)
        print(f"SEED flipped token 4d903151->4d90315X in {target}")
    fails = check(target)
    if not seed:
        fails += source_checks()
        fails += live_checks()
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
