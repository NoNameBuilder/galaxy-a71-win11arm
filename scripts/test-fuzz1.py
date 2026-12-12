#!/usr/bin/env python3
"""FUZZ1 harness. Stdlib only, text tokens only.

default                 validate FUZZ1-AUDIT.md + logs; scratch must be absent.
<path>                  validate that audit file instead (flipped tmp copy FAILs rc1).
--seed                  write flipped-token tmp copy under tmp/phase-fuzz1/,
                        validate it must FAIL; exits 1 by design (run pre-cleanup).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fuzz1"
NEEDLES = [
    "pit_cases=120 acpi_cases=110 total_cases=230",
    "violations_pit=0 violations_acpi=5 violations_total=5",
    "VERDICT VIOLATIONS-FOUND",
    "distinct_root_causes=1",
    "case acpi#040 kind=insert_lengthlie bytes=6739 rc=1 why=traceback",
    "case acpi#059 kind=insert_lengthlie bytes=6677 rc=1 why=traceback",
    "case acpi#062 kind=insert_lengthlie bytes=7059 rc=1 why=traceback",
    "case acpi#088 kind=insert_lengthlie bytes=7071 rc=1 why=traceback",
    "case acpi#110 kind=insert_lengthlie bytes=6824 rc=1 why=traceback",
    "scripts/check-acpi.py:825",
    "ValueError: Exceeds the limit (4300 digits)",
    "minimized_bytes=4371",
    "MINIMIZED_HEX acpi#40 496e7465727275707420285265736f75726365436f6e73756d65722c204c6576656c2c20",
]
LOG_NEEDLES = {
    "logs/phase-fuzz1-run.log": ["pit_cases=120 acpi_cases=110 total_cases=230",
                                 "violations_pit=0 violations_acpi=5 violations_total=5",
                                 "VERDICT VIOLATIONS-FOUND"],
    "logs/phase-fuzz1-minimize.log": ["MIN2_HEX ", "bytes=4371 viol=True rc=1"],
}


def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]


def read_or_fail(path):
    try:
        return path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return None


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    if arg == "--seed":
        text = read_or_fail(ROOT / "FUZZ1-AUDIT.md")
        if text is None:
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        flipped = text.replace("pit_cases=120", "pit_cases=119")
        seed_path.write_text(flipped)
        fails = validate(seed_path.read_text(errors="replace"))
        print(f"seed: flipped pit_cases=120->119 in {seed_path}: rejects={len(fails)}")
        for f in fails:
            print(f"  {f}")
        print("RESULT FAIL (seed, expected)" if fails else "RESULT FAIL (seed): flip NOT detected")
        return 1
    if arg:
        path = Path(arg)
        text = read_or_fail(path)
        if text is None:
            return 1
        fails = validate(text)
        for f in fails:
            print(f"FAIL {f}")
        print("PASS" if not fails else "FAIL")
        return 0 if not fails else 1

    fails = []
    text = read_or_fail(ROOT / "FUZZ1-AUDIT.md")
    if text is None:
        return 1
    fails += validate(text)
    flipped = text.replace("pit_cases=120", "pit_cases=119")
    if validate(flipped):
        print("ok   seed(internal): flipped pit_cases=120->119 rejected")
    else:
        print("FAIL seed(internal): flipped case-count accepted")
        fails.append("seed-internal")
    flipped2 = text.replace("VERDICT VIOLATIONS-FOUND", "VERDICT NONE-FOUND")
    if validate(flipped2):
        print("ok   seed(internal): flipped verdict VIOLATIONS-FOUND->NONE-FOUND rejected")
    else:
        print("FAIL seed(internal): flipped verdict accepted")
        fails.append("seed-internal-verdict")
    for rel, needles in LOG_NEEDLES.items():
        lt = read_or_fail(ROOT / rel)
        if lt is None:
            fails.append(f"log-missing:{rel}")
            continue
        for n in needles:
            if n not in lt:
                print(f"FAIL missing log token in {rel}: {n[:80]}")
                fails.append(f"log:{rel}:{n[:40]}")
    if SCRATCH.exists():
        print(f"FAIL scratch still present: {SCRATCH} (cleanup pending)")
        fails.append("scratch-present")
    else:
        print(f"ok   scratch absent: {SCRATCH}")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
