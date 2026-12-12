#!/usr/bin/env python3
"""CHECKFIX1 harness. Stdlib only.

default                 validate CHECKFIX1-AUDIT.md + logs + live checker sha;
                        live trailing-slash Moorea run parsed>0 rc0 88/0/39;
                        live merged9.dsl rc0 74/0/38; scratch absent after.
<path>                  validate that audit file instead (flipped tmp copy FAILs rc1).
--seed                  write count-token-flipped tmp copy under
                        tmp/phase-checkfix1/, validate it must FAIL; rc1 by design.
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
SCRATCH = ROOT / "tmp/phase-checkfix1"
AUDIT = ROOT / "CHECKFIX1-AUDIT.md"
CHECKER = ROOT / "scripts/check-acpi.py"
NEEDLES = [
    "VERDICT CHECKFIX1-FIXED",
    "check-acpi.py_sha256=",
    "24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433",
    "84da746233aa66fc75d04f85edb9ff8c9c8b16ab21f37eb65079c9ded3de0a82",
    'td + "/" + aml.stem',
    "FAIL moorea-parsed-0",
    "timeout=10",
    "timeout=4",
    "SUMMARY pass=88 fail=0 warn=39",
    "SUMMARY pass=74 fail=0 warn=38",
    "SUMMARY pass=74 fail=0 warn=45",
    "SUMMARY pass=74 fail=0 warn=47",
    "SUMMARY pass=74 fail=1 warn=46",
    "parsed_before=0 parsed_after=7",
    "max_wall_merged9aml_s=1.947",
    "4301 digits",
    "could not disassemble AML input rc=255",
    "no .dsl/.aml tables parsed",
]
LOG_NEEDLES = {
    "logs/phase-checkfix1-before-abs-slash.log": ["rc=0", "parsed_pass_moorea_table=0", "SUMMARY pass=74 fail=0 warn=47"],
    "logs/phase-checkfix1-after-abs-slash.log": ["rc=0", "parsed_pass_moorea_table=7", "SUMMARY pass=88 fail=0 warn=39"],
    "logs/phase-checkfix1-after-abs-noslash.log": ["rc=0", "parsed_pass_moorea_table=7", "SUMMARY pass=88 fail=0 warn=39"],
    "logs/phase-checkfix1-verify-merged9dsl.log": ["rc=0", "SUMMARY pass=74 fail=0 warn=38"],
    "logs/phase-checkfix1-verify-merged9aml.log": ["rc=0", "SUMMARY pass=74 fail=0 warn=38", "wall_s=1.947"],
    "logs/phase-checkfix1-verify-merged6dsl.log": ["rc=0", "SUMMARY pass=74 fail=0 warn=45"],
    "logs/phase-checkfix1-verify-empty-moorea-explicit.log": ["rc=1", "FAIL moorea-parsed-0"],
    "logs/phase-checkfix1-verify-garbage-aml.log": ["rc=1", "could not disassemble AML input rc=255"],
    "logs/phase-checkfix1-verify-fuzz1-oversize.log": ["rc=1", "4301 digits"],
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
    # trailing-slash Moorea run: parsed-count > 0
    moorea_abs = str(ROOT / "acpi/moorea-fixed") + "/"
    try:
        r, wall, out = run_checker_timed(["acpi/merged9/a71-merged9.dsl", "--moorea", moorea_abs])
    except subprocess.TimeoutExpired:
        fails.append("live moorea-slash: timeout>60s"); print("FAIL live moorea-slash: timeout>60s")
        out = ""
    else:
        parsed = len(re.findall(r"(?m)^PASS moorea-table ", out))
        print(f"ok   live moorea-slash: rc={r.returncode} wall_s={wall:.3f} parsed={parsed}")
        if r.returncode != 0:
            fails.append("live moorea-slash: rc!=0")
        if parsed != 7:
            fails.append(f"live moorea-slash: parsed={parsed} != 7 (token parsed_after=7)")
        if "SUMMARY pass=88 fail=0 warn=39" not in out:
            fails.append("live moorea-slash: missing SUMMARY pass=88 fail=0 warn=39")
        if "no .dsl/.aml tables parsed" in out:
            fails.append("live moorea-slash: still 0-parsed")
        if "Traceback" in out:
            fails.append("live moorea-slash: Traceback")
    # merged9.dsl rc0 baseline
    try:
        r, wall, out = run_checker_timed(["acpi/merged9/a71-merged9.dsl"])
        print(f"ok   live merged9-dsl: rc={r.returncode} wall_s={wall:.3f}")
        if r.returncode != 0:
            fails.append("live merged9-dsl: rc!=0")
        if "SUMMARY pass=74 fail=0 warn=38" not in out or "RESULT PASS" not in out:
            fails.append("live merged9-dsl: missing SUMMARY pass=74 fail=0 warn=38")
        if "Traceback" in out:
            fails.append("live merged9-dsl: Traceback")
    except subprocess.TimeoutExpired:
        fails.append("live merged9-dsl: timeout>60s"); print("FAIL live merged9-dsl: timeout>60s")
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
