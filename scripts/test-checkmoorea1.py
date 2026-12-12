#!/usr/bin/env python3
"""CHECKMOOREA1 harness. Stdlib only.

default                 validate CHECKMOOREA1-AUDIT.md + logs + live checker sha;
                        live smallest (only genuine) Moorea dir re-run parsed=7
                        rc0 88/0/39; live empty-dir guard rc1 in scratch;
                        scratch absent after.
<path>                  validate that audit file instead (flipped tmp copy FAILs rc1).
--seed                  write count-token-flipped tmp copy under
                        tmp/phase-checkmoorea1/, validate it must FAIL; rc1 by design.
Exit 0=PASS 1=FAIL.
"""
import hashlib
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-checkmoorea1"
AUDIT = ROOT / "CHECKMOOREA1-AUDIT.md"
CHECKER = ROOT / "scripts/check-acpi.py"
NEEDLES = [
    "VERDICT MOOREA-CLEAR",
    "check-acpi.py_sha256=",
    "24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433",
    'td + "/" + aml.stem',
    "FAIL moorea-parsed-0",
    "SUMMARY pass=88 fail=0 warn=39",
    "SUMMARY pass=74 fail=0 warn=38",
    "SUMMARY pass=74 fail=1 warn=46",
    "SUMMARY pass=75 fail=0 warn=46",
    "dirs_swept=6 parsed_moorea_fixed=7 parsed_merged9dir=1",
    "parsed_acpi=0 parsed_merged6=0 parsed_merged7=0 parsed_merged8=0 parsed_empty=0",
    "max_wall_s=1.794",
    "Decompiled",
    "no .dsl/.aml tables parsed in acpi (--moorea explicit)",
    "PASS moorea-table APIC addrs=9",
    "WARN moorea-table CSRT missing",
    "vendor",
]
LOG_NEEDLES = {
    "logs/phase-checkmoorea1-moorea-fixed.log": ["rc=0", "parsed_pass_moorea_table=7", "SUMMARY pass=88 fail=0 warn=39", "PASS moorea-table IORT"],
    "logs/phase-checkmoorea1-merged9.log": ["rc=0", "parsed_pass_moorea_table=1", "SUMMARY pass=75 fail=0 warn=46", "PASS moorea-table A71-MERGED9"],
    "logs/phase-checkmoorea1-acpi.log": ["rc=1", "parsed_pass_moorea_table=0", "FAIL moorea-parsed-0", "SUMMARY pass=74 fail=1 warn=46"],
    "logs/phase-checkmoorea1-merged6.log": ["rc=1", "FAIL moorea-parsed-0", "SUMMARY pass=74 fail=1 warn=46"],
    "logs/phase-checkmoorea1-merged7.log": ["rc=1", "FAIL moorea-parsed-0", "SUMMARY pass=74 fail=1 warn=46"],
    "logs/phase-checkmoorea1-merged8.log": ["rc=1", "FAIL moorea-parsed-0", "SUMMARY pass=74 fail=1 warn=46"],
    "logs/phase-checkmoorea1-empty-control.log": ["rc=1", "FAIL moorea-parsed-0"],
    "logs/phase-checkmoorea1-baseline-merged9dsl.log": ["rc=0", "SUMMARY pass=74 fail=0 warn=38"],
    "logs/phase-checkmoorea1-inventory.log": ["candidate dirs count=6", "acpi/moorea-fixed", "Decompiled dirs=0", "exists=False"],
}

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def read_or_fail(path):
    try:
        return path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return None

def live_sha():
    return hashlib.sha256(CHECKER.read_bytes()).hexdigest()

def run_checker_timed(args):
    t0 = time.perf_counter()
    r = subprocess.run(["nice", "-n", "10", sys.executable, str(CHECKER)] + args,
                       capture_output=True, text=True, errors="replace", timeout=60,
                       cwd=str(ROOT))
    return r, time.perf_counter() - t0, r.stdout + r.stderr

def live_checks(audit_text):
    fails = []
    # smallest (only genuine) Moorea dir: parsed-count token
    try:
        r, wall, out = run_checker_timed(["acpi/merged9/a71-merged9.dsl", "--moorea", "acpi/moorea-fixed"])
    except subprocess.TimeoutExpired:
        fails.append("live moorea-fixed: timeout>60s"); print("FAIL live moorea-fixed: timeout>60s")
        out = ""
    else:
        parsed = len(re.findall(r"(?m)^PASS moorea-table ", out))
        print(f"ok   live moorea-fixed: rc={r.returncode} wall_s={wall:.3f} parsed={parsed}")
        if r.returncode != 0:
            fails.append("live moorea-fixed: rc!=0")
        if parsed != 7:
            fails.append(f"live moorea-fixed: parsed={parsed} != 7 (token parsed_moorea_fixed=7)")
        if "SUMMARY pass=88 fail=0 warn=39" not in out:
            fails.append("live moorea-fixed: missing SUMMARY pass=88 fail=0 warn=39")
        if "FAIL moorea-parsed-0" in out:
            fails.append("live moorea-fixed: unexpected guard FAIL")
        if "Traceback" in out:
            fails.append("live moorea-fixed: Traceback")
    # empty-dir explicit guard in scratch -> rc1
    empty = SCRATCH / "empty-moorea-harness"
    try:
        empty.mkdir(parents=True, exist_ok=True)
        r, wall, out = run_checker_timed(["acpi/merged9/a71-merged9.dsl", "--moorea", str(empty)])
        parsed = len(re.findall(r"(?m)^PASS moorea-table ", out))
        print(f"ok   live empty-guard: rc={r.returncode} wall_s={wall:.3f} parsed={parsed}")
        if r.returncode != 1:
            fails.append(f"live empty-guard: rc={r.returncode} != 1")
        if "FAIL moorea-parsed-0" not in out:
            fails.append("live empty-guard: missing FAIL moorea-parsed-0")
        if parsed != 0:
            fails.append(f"live empty-guard: parsed={parsed} != 0")
        if "Traceback" in out:
            fails.append("live empty-guard: Traceback")
    except subprocess.TimeoutExpired:
        fails.append("live empty-guard: timeout>60s"); print("FAIL live empty-guard: timeout>60s")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    if arg == "--seed":
        text = read_or_fail(AUDIT)
        if text is None:
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        flipped = text.replace("SUMMARY pass=88 fail=0 warn=39",
                               "SUMMARY pass=88 fail=0 warn=99")
        seed_path.write_text(flipped)
        fails = validate(seed_path.read_text(errors="replace"))
        count_absent = "SUMMARY pass=88 fail=0 warn=39" not in seed_path.read_text(errors="replace")
        if count_absent:
            fails.append("count-token: flipped warn=39 token absent")
        print(f"seed: flipped count token in {seed_path}: rejects={len(fails)} count-token-absent={count_absent}")
        for f in fails:
            print(f"  {f}")
        print("RESULT FAIL (seed, expected)" if fails else "RESULT FAIL (seed): flip NOT detected")
        return 1
    if arg:
        text = read_or_fail(Path(arg))
        if text is None:
            return 1
        fails = validate(text)
        if f"check-acpi.py_sha256={live_sha()}" not in text:
            fails.append("missing token: check-acpi.py_sha256=<live>")
        for f in fails:
            print(f"FAIL {f}")
        print("PASS" if not fails else "FAIL")
        return 0 if not fails else 1

    fails = []
    text = read_or_fail(AUDIT)
    if text is None:
        return 1
    fails += validate(text)
    sha = live_sha()
    print(f"ok   live checker sha256={sha}")
    if f"check-acpi.py_sha256={sha}" not in text:
        print("FAIL missing token: check-acpi.py_sha256=<live>")
        fails.append("sha-token")
    flipped = text.replace("SUMMARY pass=88 fail=0 warn=39",
                           "SUMMARY pass=88 fail=0 warn=99")
    if validate(flipped):
        print("ok   seed(internal): flipped count token rejected")
    else:
        print("FAIL seed(internal): flipped count token accepted")
        fails.append("seed-internal-count")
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
        try:
            SCRATCH.mkdir(parents=True, exist_ok=True)
            fails += live_checks(text)
        finally:
            shutil.rmtree(SCRATCH, ignore_errors=True)
        if SCRATCH.exists():
            print(f"FAIL scratch cleanup failed: {SCRATCH}")
            fails.append("scratch-cleanup")
        else:
            print(f"ok   scratch absent: {SCRATCH}")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
