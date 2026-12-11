#!/usr/bin/env python3
"""STATUS1 harness: stdlib only, named audits only, <=200KB each."""
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "STATUS1-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-status1")
MAX = 200 * 1024

# (relative path, token that must appear if file is within size cap)
SOURCES = [
    ("acpi/HANGSYNTH7-AUDIT.md", "R09 blocked pending feed"),
    ("acpi/HANGSYNTH7-AUDIT.md", "FD12 blocked same gate"),
    ("RELEASE2-AUDIT.md", "PASS: 0 BLOCKED: 7"),
    ("RELEASE2-AUDIT.md", "e5b8ea1"),
    ("ASSETS4-AUDIT.md", "DF_FREE 8024834048"),
    ("ASSETS4-AUDIT.md", "582914048"),
    ("FEEDRESTORE2-AUDIT.md", "STOP-NEGATIVE-NO-A71-DEVICE-TOKEN-FETCH-NOT-ATTEMPTED"),
    ("FEEDRESTORE2-AUDIT.md", "FETCH_ATTEMPT=0"),
    ("FEEDTOML-AUDIT.md", "FEEDTOML_VERDICT=A71-ABSENT"),
    ("GUIDE23-AUDIT.md", "pending-build"),
    ("GUIDE23-AUDIT.md", "flash-gated-on-B1-photo-sequence"),
    ("HEALTH6-AUDIT.md", "PASS: 12"),
    ("HEALTH4-AUDIT.md", "PASS: 12"),
    ("HEALTH5-AUDIT.md", "PASS: 12"),
    ("OUTCOME-AUDIT.md", "DECISION-ROWS: 26"),
    ("README.md", "18a124567a8a9a280763d909247298d36da66da6"),
    ("README.md", "passes memory init and the DXE Heap line"),
    ("ASSETS3-AUDIT.md", "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82"),
    ("GUIDE22-AUDIT.md", "2-B1c"),
    ("PHOTOFORM4-AUDIT.md", "R09-split next-step (R26"),
]

AUDIT_TOKENS = [
    "d857df4",
    "d857df486d82f6c7fa3ccec4c6ffbb844a864b5d",
    "v0.1.0-alpha",
    "e5b8ea1",
    "DECISION-ROWS: 26",
    "DF_FREE 8024834048",
    "8024834048",
    "582914048",
    "7441920000",
    "STOP-NEGATIVE-NO-A71-DEVICE-TOKEN-FETCH-NOT-ATTEMPTED",
    "FETCH_ATTEMPT=0",
    "FEEDTOML_VERDICT=A71-ABSENT",
    "mu_basecore-8f10084c",
    "GenFw exec",
    "R09 blocked pending feed",
    "FD12 blocked same gate",
    "Mu-a71-boot-r09rev.img ABSENT",
    "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82",
    "ccc3478ce91fc487e284852c04f9644d55fd15ec1e891eeef306ece3a2abc032",
    "Mu-a71-boot-bisect.img",
    "Mu-a71-boot-pristine.img",
    "Mu-a71-boot-seclog.img",
    "Mu-a71-boot-memmaprev.img",
    "Mu-a71-boot-r08rev.img",
    "Mu-a71-boot-r11rev.img",
    "READY-ASSETS: 6",
    "PASS: 12",
    "2-B1c",
    "flash-gated-on-B1-photo-sequence",
    "pending-build",
    "## 1. DEVICE",
    "## 2. BUILDS",
    "## 3. READY ASSETS",
    "## 4. DOCS/HARNESS",
    "## 5. NEXT SEQUENCE",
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
        flipped = text.replace("8024834048", "8024834049")
        assert flipped != text
        open(target, "w", encoding="utf-8").write(flipped)
        print(f"SEED flipped disk token 8024834048->8024834049 in {target}")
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
