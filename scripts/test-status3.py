#!/usr/bin/env python3
"""STATUS3 harness: stdlib only, named audits only, <=200KB each."""
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "STATUS3-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-status3")
MAX = 200 * 1024

# (relative path, token that must appear if file is within size cap)
SOURCES = [
    ("STATUS2-AUDIT.md", "d2aefdd"),
    ("STATUS2-AUDIT.md", "CHANGED: 6"),
    ("FEEDHASH-AUDIT.md", "HASH-EXPLAINED"),
    ("FEEDHASH-AUDIT.md", "89034cbb"),
    ("FEEDHASH-AUDIT.md", "release/202608"),
    ("acpi/HANGSYNTH8-AUDIT.md", "D8-01"),
    ("acpi/HANGSYNTH8-AUDIT.md", "PIN-MISMATCH"),
    ("acpi/HANGSYNTH8-AUDIT.md", "EXAMPLE-DEAD-END"),
    ("RELEASE4-AUDIT.md", "CLOSED-EVIDENCE-PRESENT: 0"),
    ("RELEASE4-AUDIT.md", "PASS: 0 BLOCKED: 7"),
    ("TMPIMAGE4-AUDIT.md", "ZERO_PHASE_DIRS_LIVE 23"),
    ("TMPIMAGE4-AUDIT.md", "NONZERO_TOTAL_BYTES 7622662"),
    ("GUIDE31-AUDIT.md", "1517568"),
    ("PUSH73-AUDIT.md", "2e0f16eafe1389e96840382ed7554c31eccbd681"),
]

AUDIT_TOKENS = [
    "75489cf",
    "75489cfd59bcef1c8ba4b6279cdfa7fda0392e7c",
    "2e0f16ea",
    "2e0f16eafe1389e96840382ed7554c31eccbd681",
    "d2aefdd",
    "v0.1.0-alpha",
    "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb",
    "v0.2.0-alpha-absent",
    "CLAIMS: 12",
    "CHANGED: 5",
    "UNCHANGED: 7",
    "7998124032",
    "9429254144",
    "8997023744",
    "89034cbb",
    "mu_basecore-89034cbb",
    "mu_basecore-8f10084c",
    "FEEDHASH_VERDICT=HASH-EXPLAINED",
    "release/202608",
    "schema1 ref",
    "schema2 commit",
    "GENFW-BINARY-GAP",
    "BaseTools/Source/C/bin/GenFw",
    "FEEDRESTORE5",
    "schema2 refetch in flight/heavy",
    "exact-name path = FEEDRESTORE5 schema2 refetch",
    "PUSH74-AUDIT.md",
    "PUSH73-AUDIT.md",
    "D8-01",
    "D8-02",
    "D8-03",
    "D8-04",
    "FETCH-RC0",
    "PIN-MISMATCH",
    "SWEET-REPO-DEVICE-PATH",
    "EXAMPLE-DEAD-END",
    "REQUIRED_SOC_COMMIT",
    "No photo received/transcribed",
    "PASS: 0 BLOCKED: 7",
    "CLOSED-EVIDENCE-PRESENT: 0",
    "HOST-GATES-CHECKED: 5",
    "0/5 host gates",
    "ZERO_PHASE_DIRS_LIVE 23",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "NONZERO_TOTAL_BYTES 7622662",
    "7615140",
    "STOCKXBL_PRESENT True",
    "phase-sectouch",
    "phase-fvsize",
    "1517568",
    "GUIDE31",
    "STOCK-READY",
    "## Delta table",
    "## Git / tags",
    "## Device",
    "## Feed section",
    "## Disk",
    "## Tmp",
    "## Docs gates",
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
        flipped = text.replace("75489cf", "75489cX").replace("2e0f16ea", "2e0f16eX")
        assert flipped != text
        open(target, "w", encoding="utf-8").write(flipped)
        print(f"SEED flipped HEAD tokens 75489cf->75489cX, 2e0f16ea->2e0f16eX in {target}")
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
