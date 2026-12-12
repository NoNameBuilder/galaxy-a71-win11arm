#!/usr/bin/env python3
"""CHECKREG1 harness. Stdlib only.

default                 validate CHECKREG1-AUDIT.md + logs + live checker sha;
                        live re-measure merged9 .dsl and .aml once each (rc0,
                        74/0/38, wall vs audit max_wall_merged9aml_s token);
                        scratch removed, asserted absent.
<path>                  validate that audit file instead (flipped tmp copy FAILs rc1).
--seed                  write count-token-flipped tmp copy under
                        tmp/phase-checkreg1/, validate it must FAIL; rc1 by design.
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
SCRATCH = ROOT / "tmp/phase-checkreg1"
AUDIT = ROOT / "CHECKREG1-AUDIT.md"
CHECKER = ROOT / "scripts/check-acpi.py"
NEEDLES = [
    "VERDICT CHECKREG-CLEAR",
    "check-acpi.py_sha256=",
    "84da746233aa66fc75d04f85edb9ff8c9c8b16ab21f37eb65079c9ded3de0a82",
    'timeout=10',
    'timeout=4',
    "SUMMARY pass=74 fail=0 warn=45",
    "SUMMARY pass=74 fail=0 warn=38",
    "SUMMARY pass=74 fail=0 warn=47",
    "801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc",
    "max_wall_checker_s=1.839",
    "max_wall_merged9aml_s=1.754",
    "max_wall_site745_s=0.008",
    "max_wall_site828_s=0.022",
    "max_wall_site661_s=0.002",
    "ASL+ Optimizing Compiler/Disassembler version 20251212",
    "no .dsl/.aml tables parsed",
]
LOG_NEEDLES = {
    "logs/phase-checkreg1-merged6dsl.log": ["rc=0", "wall_s=1.672", "SUMMARY pass=74 fail=0 warn=45"],
    "logs/phase-checkreg1-merged7dsl.log": ["rc=0", "wall_s=1.839", "SUMMARY pass=74 fail=0 warn=45"],
    "logs/phase-checkreg1-merged8dsl.log": ["rc=0", "wall_s=1.588", "SUMMARY pass=74 fail=0 warn=45"],
    "logs/phase-checkreg1-merged9dsl.log": ["rc=0", "wall_s=1.511", "SUMMARY pass=74 fail=0 warn=38"],
    "logs/phase-checkreg1-merged9aml.log": ["rc=0", "wall_s=1.701", "SUMMARY pass=74 fail=0 warn=38"],
    "logs/phase-checkreg1-merged9aml-2.log": ["rc=0", "wall_s=1.680", "SUMMARY pass=74 fail=0 warn=38"],
    "logs/phase-checkreg1-merged9aml-3.log": ["rc=0", "wall_s=1.754", "SUMMARY pass=74 fail=0 warn=38"],
    "logs/phase-checkreg1-moorea.log": ["rc=0", "wall_s=1.469", "SUMMARY pass=74 fail=0 warn=47",
                                        "no .dsl/.aml tables parsed"],
    "logs/phase-checkreg1-iasl-timing.log": ["site745", "wall_s=0.008", "site828", "wall_s=0.022",
                                             "site661", "wall_s=0.002"],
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
    m = re.search(r"max_wall_merged9aml_s=([0-9.]+)", audit_text or "")
    if not m:
        fails.append("live: max_wall_merged9aml_s token not in audit")
        audit_max = None
    else:
        audit_max = float(m.group(1))
        print(f"ok   audit max_wall_merged9aml_s={audit_max}")
    for label, rel in [("merged9-dsl", "acpi/merged9/a71-merged9.dsl"),
                       ("merged9-aml", "acpi/merged9/a71-merged9.aml")]:
        try:
            r, wall, out = run_checker_timed([str(ROOT / rel)])
        except subprocess.TimeoutExpired:
            fails.append(f"live {label}: timeout>60s")
            print(f"FAIL live {label}: timeout>60s")
            continue
        print(f"ok   live {label}: rc={r.returncode} wall_s={wall:.3f}")
        if label == "merged9-aml":
            print(f"     remeasured merged9.aml wall_s={wall:.3f} vs audit max_wall_merged9aml_s={audit_max}")
            if audit_max is not None and not (0 < wall < 10):
                fails.append(f"live merged9-aml: remeasured wall {wall:.3f} not <10s")
        if r.returncode != 0:
            fails.append(f"live {label}: rc={r.returncode} != 0")
        if "Traceback" in out:
            fails.append(f"live {label}: Traceback in output")
        if "SUMMARY pass=74 fail=0 warn=38" not in out or "RESULT PASS" not in out:
            fails.append(f"live {label}: missing SUMMARY pass=74 fail=0 warn=38 / RESULT PASS")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    if arg == "--seed":
        text = read_or_fail(AUDIT)
        if text is None:
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        flipped = text.replace("SUMMARY pass=74 fail=0 warn=38",
                               "SUMMARY pass=74 fail=0 warn=99")
        seed_path.write_text(flipped)
        fails = validate(seed_path.read_text(errors="replace"))
        count_absent = "SUMMARY pass=74 fail=0 warn=38" not in seed_path.read_text(errors="replace")
        if count_absent:
            fails.append("count-token: flipped warn=38 token absent")
        print(f"seed: flipped count token in {seed_path}: rejects={len(fails)} count-token-absent={count_absent}")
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
    flipped = text.replace("SUMMARY pass=74 fail=0 warn=38",
                           "SUMMARY pass=74 fail=0 warn=99")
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
