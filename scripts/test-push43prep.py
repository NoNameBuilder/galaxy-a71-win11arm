#!/usr/bin/env python3
"""PUSH43PREP harness (stdlib): verify PUSH43PREP-AUDIT inventory vs live tree.

Snapshot-scoped (2026-12-11T23:32:17+02:00, HEAD c82cfe4dcfdb2c6bb8eb3d87f67b4bafe72e280f);
sibling lanes were landing files during prep, so this asserts the audit's
internal counts and immutable refs, not live `git status` totals:
- inventory table in PUSH43PREP-AUDIT.md: per-class counts b/c/e == embedded,
  candidate rows == 16, row total == 38;
- each candidate file exists at its snapshot byte size;
- scripts/stage-drivers.py working-tree sha256 == 7b45ef9c...;
  blob at snapshot HEAD == 7b45ef9c...; blob at parent 6488defa... == db6c118e...;
- scripts/test-push*.py `db6c118e` occurrences: test-push27..42 == 2 each,
  total across all test-push*.py == 32.
--seed <path>: read the audit copy at <path> instead of PUSH43PREP-AUDIT.md
(runner flips a count token in a tmp copy; must FAIL, exit 1).
"""
import hashlib
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SNAPSHOT_HEAD = "c82cfe4dcfdb2c6bb8eb3d87f67b4bafe72e280f"
PARENT_HEAD = "6488defa5a20ea93951b311653982d29ab442049"
WT_SHA = "7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39"
DB6C_SHA = "db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831"
EXPECTED = {"b": 16, "c": 20, "e": 2}
TOTAL_ROWS = 38
CANDIDATE_SIZES = {
    "FD11BUILD-AUDIT.md": 6952,
    "PRODREHEARSE-AUDIT.md": 9440,
    "PUSH43-AUDIT.md": 5196,
    "SCRIPTDIFF-AUDIT.md": 11544,
    "acpi/ASSERTSCAN-AUDIT.md": 18361,
    "acpi/AUDSTACK-AUDIT.md": 10719,
    "acpi/BDSWIN-AUDIT.md": 20811,
    "acpi/PAGETBL-AUDIT.md": 12634,
    "patches/fd11-defaults.patch": 7241,
    "patches/stage-drivers-audstack.patch": 2621,
    "scripts/test-bdswin.py": 22395,
    "scripts/test-fd11build.py": 12603,
    "scripts/test-pagetbl.py": 13418,
    "scripts/test-prodreh.py": 13330,
    "scripts/test-push43.py": 8334,
    "scripts/test-scriptdiff.py": 8993,
}
DB6C_TWO = [f"test-push{n}.py" for n in range(27, 43)]

audit_path = ROOT / "PUSH43PREP-AUDIT.md"
seed = None
if "--seed" in sys.argv:
    i = sys.argv.index("--seed")
    seed = Path(sys.argv[i + 1]) if i + 1 < len(sys.argv) else None
    if seed is None:
        print("FAIL --seed requires a path")
        sys.exit(1)
    audit_path = seed if seed.is_absolute() else ROOT / seed

fails = []

def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f" {detail}" if detail else ""))
    if not ok:
        fails.append(name)

text = audit_path.read_text(errors="ignore") if audit_path.is_file() else ""
check("audit-exists", bool(text), str(audit_path))
check("audit-head-recorded", SNAPSHOT_HEAD in text, SNAPSHOT_HEAD[:12])

row_re = re.compile(r"^\| \d+ \| (\S+) \| \S+ \| \d+ \| ([bce]) \|", re.M)
rows = row_re.findall(text)
counts = {}
for _, cls in rows:
    counts[cls] = counts.get(cls, 0) + 1
check("table-total", len(rows) == TOTAL_ROWS, f"rows={len(rows)} want {TOTAL_ROWS}")
for cls, want in EXPECTED.items():
    check(f"table-count-{cls}", counts.get(cls, 0) == want, f"got {counts.get(cls, 0)} want {want}")
table_candidates = {p for p, cls in rows if cls == "b"}
check("candidate-count-eq-table", len(table_candidates) == len(CANDIDATE_SIZES),
      f"table={len(table_candidates)} embedded={len(CANDIDATE_SIZES)}")
check("candidate-set-eq", table_candidates == set(CANDIDATE_SIZES),
      "" if table_candidates == set(CANDIDATE_SIZES) else str(sorted(table_candidates ^ set(CANDIDATE_SIZES))))

for rel, want in sorted(CANDIDATE_SIZES.items()):
    p = ROOT / rel
    got = p.stat().st_size if p.is_file() else -1
    check(f"candidate-size-{rel}", got == want, f"got {got} want {want}")

wt = hashlib.sha256((ROOT / "scripts/stage-drivers.py").read_bytes()).hexdigest()
check("stage-drivers-wt-sha", wt == WT_SHA, wt[:12])

def blob_sha(ref):
    b = subprocess.run(["git", "show", f"{ref}:scripts/stage-drivers.py"],
                       cwd=ROOT, capture_output=True).stdout
    return hashlib.sha256(b).hexdigest()

check("stage-drivers-head-blob-sha", blob_sha(SNAPSHOT_HEAD) == WT_SHA)
check("stage-drivers-parent-blob-sha", blob_sha(PARENT_HEAD) == DB6C_SHA)

total_db6c = 0
for name in sorted(p.name for p in (ROOT / "scripts").glob("test-push*.py")):
    if name == Path(__file__).name:
        continue
    c = (ROOT / "scripts" / name).read_text(errors="ignore").count("db6c118e")
    total_db6c += c
    if name in DB6C_TWO:
        check(f"db6c-count-{name}", c == 2, f"got {c} want 2")
check("db6c-total", total_db6c == 32, f"got {total_db6c} want 32")

print("RESULT: " + ("FAIL (%d)" % len(fails) if fails else "PASS"))
sys.exit(1 if fails else 0)
