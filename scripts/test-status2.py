#!/usr/bin/env python3
"""STATUS2 harness: stdlib only, named audits only, <=200KB each."""
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "STATUS2-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-status2")
MAX = 200 * 1024

# (relative path, token that must appear if file is within size cap)
SOURCES = [
    ("STATUS1-AUDIT.md", "d857df4"),
    ("STATUS1-AUDIT.md", "8024834048"),
    ("RELEASE3-AUDIT.md", "PASS: 0 BLOCKED: 7"),
    ("RELEASE3-AUDIT.md", "Host-only closable: 5"),
    ("FEEDWEB4-AUDIT.md", "SWEET-REPO-FOUND"),
    ("FEEDWEB4-AUDIT.md", "https://github.com/CrackerCat/UniXNU-sweet"),
    ("FEEDTOML2-AUDIT.md", "DEVICE-INDEPENDENT-FEED"),
    ("TMPRM1-AUDIT.md", "9429254144"),
    ("TMPRM1-AUDIT.md", "540104008"),
    ("FLASHDRY-AUDIT.md", "Steps found: 11"),
    ("SAFETY1-AUDIT.md", "CONTRADICTION: 0"),
    ("SAFETY1-AUDIT.md", "AMBIGUOUS: 18"),
    ("FEEDRESTORE3-AUDIT.md", "STOP-FETCH-RC1"),
    ("FEEDRESTORE3-AUDIT.md", "FETCH_ATTEMPT=1"),
    ("GUIDE26-AUDIT.md", "4 gate lines inserted"),
    ("GUIDE27-AUDIT.md", "7 gate lines added"),
    ("GUIDE28-AUDIT.md", "U-gaps closed (8/8)"),
]

AUDIT_TOKENS = [
    "d2aefdd",
    "d2aefdd9ccdcb85524cfb731084e32aa1ff74e0f",
    "d857df4",
    "v0.1.0-alpha",
    "e5b8ea1",
    "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb",
    "CLAIMS: 12",
    "CHANGED: 6",
    "UNCHANGED: 6",
    "9429254144",
    "8997023744",
    "8024834048",
    "582914048",
    "7441920000",
    "540104008",
    "https://github.com/CrackerCat/UniXNU-sweet",
    "FEEDTOML2_VERDICT=DEVICE-INDEPENDENT-FEED",
    "FEEDWEB4_VERDICT=SWEET-REPO-FOUND",
    "STOP-FETCH-RC1",
    "FETCH_ATTEMPT=1",
    "FETCH_RC=1",
    "mu_basecore-8f10084c",
    "REQUIRED_SOC_COMMIT",
    "d3dd6fdf9e889f08b2564d92f7fef5b5c913263e",
    "PASS: 0 BLOCKED: 7",
    "Host-only closable: 5",
    "FORM-UNSPECIFIED-IN-GATE",
    "No photo received/transcribed",
    "Steps found: 11",
    "AMBIGUOUS: 18",
    "CONTRADICTION: 0",
    "4 gate lines inserted",
    "7 gate lines added",
    "U-gaps closed (8/8)",
    "PUSH71-AUDIT.md",
    "FEEDRESTORE4-AUDIT.md",
    "PIN-MISMATCH",
    "7957807104",
    "## Delta table",
    "## Git / tags",
    "## Device",
    "## Feed path",
    "## Disk",
    "## Docs",
    "## Release gates",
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
        flipped = text.replace("9429254144", "9429254145")
        assert flipped != text
        open(target, "w", encoding="utf-8").write(flipped)
        print(f"SEED flipped disk token 9429254144->9429254145 in {target}")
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
