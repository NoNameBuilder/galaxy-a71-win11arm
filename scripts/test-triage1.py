#!/usr/bin/env python3
"""TRIAGE1 harness: verify TRIAGE1-AUDIT.md internal consistency.

Checks stated verdict counts vs table rows, 13 baseline filenames,
PUSH72 candidate list == PUSHABLE-CANDIDATE rows in table order.
Seed (--seed flip-count) flips the stated pushable count in a tmp
copy of the audit and must FAIL rc1.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "TRIAGE1-AUDIT.md"
BASE13 = [
    "acpi/ASSERTSCAN-AUDIT.md",
    "scripts/test-amssrecover.py",
    "scripts/test-push18.py",
    "scripts/test-push19.py",
    "scripts/test-push22.py",
    "scripts/test-push23.py",
    "scripts/test-push30.py",
    "scripts/test-push31.py",
    "scripts/test-push32.py",
    "scripts/test-push33.py",
    "scripts/test-push34.py",
    "scripts/test-push35.py",
    "scripts/test-winpeploy.py",
]
VERDICTS = ("PUSHABLE-CANDIDATE", "HOLD", "REVERT-SPEC")


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"  {detail}" if detail else ""))
    return ok


def audit_rows(text):
    rows = []
    for line in text.splitlines():
        if line.startswith("| acpi/") or line.startswith("| scripts/"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 5 and cells[-1] in VERDICTS:
                rows.append((cells[0], cells[-1]))
    return rows


def push72_list(text):
    m = re.search(r"^## PUSH72 spec\s*$", text, re.M)
    if not m:
        return None
    rest = text[m.end():]
    nxt = re.search(r"^## ", rest, re.M)
    section = rest[:nxt.start()] if nxt else rest
    out = []
    for line in section.splitlines():
        line = line.strip()
        if line.startswith("- "):
            out.append(line[2:].strip())
    return out


def run_checks(text, label):
    ok = True
    ok &= check("audit-readable", bool(text.strip()), label)
    ok &= check("snapshot-timestamp", bool(re.search(r"SNAPSHOT: \d{4}-\d{2}-\d{2}T", text)))
    ok &= check("token-13-present", bool(re.search(r"\b13\b", text)))
    missing = [p for p in BASE13 if p not in text]
    ok &= check("baseline13-filenames-present", not missing, f"missing={missing}" if missing else "13/13")
    rows = audit_rows(text)
    actual = {v: sum(1 for _, verdict in rows if verdict == v) for v in VERDICTS}
    m = re.search(r"Counts: PUSHABLE-CANDIDATE=(\d+) HOLD=(\d+) REVERT-SPEC=(\d+) total=(\d+)", text)
    if m:
        stated = {
            "PUSHABLE-CANDIDATE": int(m.group(1)),
            "HOLD": int(m.group(2)),
            "REVERT-SPEC": int(m.group(3)),
            "total": int(m.group(4)),
        }
        ok &= check("stated-counts-match-rows", stated["total"] == len(rows) == 13
                    and all(stated[v] == actual[v] for v in VERDICTS),
                    f"stated={stated} actual={actual} rows={len(rows)}")
    else:
        ok &= check("stated-counts-match-rows", False, "Counts line not found")
    expected = [p for p, v in rows if v == "PUSHABLE-CANDIDATE"]
    got = push72_list(text)
    ok &= check("push72-list-eq-pushable-rows", got == expected, f"list={len(got) if got else got} rows={len(expected)}")
    ok &= check("harness-11of11-pass-statement", "11/11 PASS" in text)
    print(f"OVERALL {'PASS' if ok else 'FAIL'} ({sum(1 for _, v in rows if v == 'PUSHABLE-CANDIDATE')} pushable, "
          f"{actual['HOLD']} hold, {actual['REVERT-SPEC']} revert-spec, {len(rows)} rows)")
    return ok


def main(argv):
    if "--seed" in argv:
        if "flip-count" not in argv:
            print("FAIL  seed-mode  usage: --seed flip-count")
            return 1
        text = AUDIT.read_text(encoding="utf-8")
        seeded, n = re.subn(r"PUSHABLE-CANDIDATE=11", "PUSHABLE-CANDIDATE=12", text, count=1)
        if n != 1:
            print("FAIL  seed-flip-count  stated count token not found")
            return 1
        seed_path = ROOT / "tmp/phase-triage1/seed-audit.md"
        seed_path.parent.mkdir(parents=True, exist_ok=True)
        seed_path.write_text(seeded, encoding="utf-8")
        print(f"SEED flip-count written to {seed_path.relative_to(ROOT)} (PUSHABLE-CANDIDATE=11->12)")
        ok = run_checks(seeded, str(seed_path.relative_to(ROOT)))
        return 0 if ok else 1
    audit = AUDIT
    if "--audit" in argv:
        audit = Path(argv[argv.index("--audit") + 1])
        if not audit.is_absolute():
            audit = ROOT / audit
    if not audit.is_file():
        print(f"FAIL  audit-readable  {audit} absent")
        return 1
    ok = run_checks(audit.read_text(encoding="utf-8"), str(audit.relative_to(ROOT)))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
