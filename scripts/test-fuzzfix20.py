#!/usr/bin/env python3
"""FUZZFIX20 harness. Stdlib only.

default                 validate FUZZFIX20-AUDIT.md + logs + live checker sha;
                        live spots: oversize-hex-int clean rc1 no Traceback;
                        deep-500 nest RESULT FAIL token; merged9.dsl rc0
                        74/0/38; scratch absent after.
<path>                  validate that audit file instead (flipped tmp copy FAILs rc1).
--seed                  write count-token-flipped tmp copy under
                        tmp/phase-fuzzfix20/, validate it must FAIL; rc1 by design.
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
SCRATCH = ROOT / "tmp/phase-fuzzfix20"
AUDIT = ROOT / "FUZZFIX20-AUDIT.md"
CHECKER = ROOT / "scripts/check-acpi.py"
NEEDLES = [
    "VERDICT FUZZFIX20-FIXED",
    "check-acpi.py_sha256_start=24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433",
    "check-acpi.py_sha256_end=c7033f547f950b272eccb1b36b7f212162e19aee07817ca74849b136bebd304f",
    "seed=20261232",
    "launched=152",
    "violations_total=4",
    "violations_total=0",
    "wall_loop=44.5s",
    "FAIL dsl-int",
    "timeout=2",
    "0xFFFFFFFFFFFFFFFF",
    "RecursionError",
    "SUMMARY pass=74 fail=0 warn=38",
    "SUMMARY pass=74 fail=0 warn=45",
    "SUMMARY pass=88 fail=0 warn=39",
    "FAIL moorea-parsed-0",
    "VERDICT violations=0 CLEAN",
]
LOG_NEEDLES = {
    "logs/phase-fuzzfix20-run.log": ["VERDICT VIOLATIONS-FOUND", "violations_total=4", "seed=20261232"],
    "logs/phase-fuzzfix20-rerun.log": ["VERDICT violations=0 CLEAN", "violations_total=0", "SUMMARY pass=74 fail=0 warn=38"],
    "logs/phase-fuzzfix20-baselines.log": ["SUMMARY pass=74 fail=0 warn=45", "SUMMARY pass=88 fail=0 warn=39"],
    "logs/phase-fuzzfix20-minimize.log": ["hex-threshold", "MINIMIZE-DONE"],
    "logs/phase-fuzzfix20-unitcheck.log": ["UNIT-OK", "parse_int ok"],
}

MIN_DTS = ("/dts-v1/;\n/ {\n\tnode@0 {\n\t\treg = <0x0 0x1000>;\n\t};\n"
           "\tpdc: pdc@0 {\n\t\tqcom,pdc-ranges = <0 0 1>;\n\t};\n};\n")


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


def run_checker_timed(args, timeout=60):
    t0 = time.perf_counter()
    r = subprocess.run(["nice", "-n", "10", sys.executable, str(CHECKER)] + args,
                       capture_output=True, text=True, errors="replace", timeout=timeout,
                       cwd=str(ROOT))
    return r, time.perf_counter() - t0, r.stdout + r.stderr


def live_checks():
    fails = []
    min_dts = SCRATCH / "min.dts"
    min_dts.write_text(MIN_DTS)
    merged9 = ROOT / "acpi/merged9/a71-merged9.dsl"

    # spot 1: oversize hex int -> clean rc1 FAIL dsl-int, no Traceback, <5s
    p600 = b"".join(merged9.read_bytes().splitlines(True)[:600])
    case = SCRATCH / "oversize.dsl"
    case.write_bytes(p600.replace(b"{ 538 }", b"{ 0x" + b"F" * 5000 + b" }", 1))
    try:
        r, wall, out = run_checker_timed(
            [str(case), "--dts", str(min_dts), "--stock-dts", "off"], timeout=10)
        print(f"ok   live oversize-hex: rc={r.returncode} wall_s={wall:.3f}")
        if r.returncode != 1:
            fails.append("live oversize-hex: rc!=1")
        if "FAIL dsl-int" not in out:
            fails.append("live oversize-hex: missing FAIL dsl-int")
        if "Traceback" in out:
            fails.append("live oversize-hex: Traceback")
        if wall >= 5:
            fails.append(f"live oversize-hex: wall {wall:.2f} >= 5s")
    except subprocess.TimeoutExpired:
        fails.append("live oversize-hex: timeout>10s"); print("FAIL live oversize-hex: timeout>10s")

    # spot 2: deep-500 Scope nest -> RESULT FAIL verdict token, no Traceback, <5s
    deep = SCRATCH / "deep.dsl"
    nest = "".join(f" Scope (D{i}) {{\n" for i in range(500)) + " Name (ZZZ, 0x01)\n" + " }\n" * 500
    deep.write_text('DefinitionBlock ("", "DSDT", 2, "QCOMM ", "SDM7150 ", 0x00000003) {\n'
                    " Scope (\\_SB) {\n" + nest + " }\n}\n")
    try:
        r, wall, out = run_checker_timed(
            [str(deep), "--dts", str(min_dts), "--stock-dts", "off"], timeout=10)
        print(f"ok   live deep500: rc={r.returncode} wall_s={wall:.3f}")
        if r.returncode != 1:
            fails.append("live deep500: rc!=1")
        if "RESULT FAIL" not in out:
            fails.append("live deep500: missing RESULT FAIL verdict token")
        if "Traceback" in out or "RecursionError" in out:
            fails.append("live deep500: Traceback/RecursionError")
        if wall >= 5:
            fails.append(f"live deep500: wall {wall:.2f} >= 5s")
    except subprocess.TimeoutExpired:
        fails.append("live deep500: timeout>10s"); print("FAIL live deep500: timeout>10s")

    # spot 3: merged9.dsl default baseline rc0 74/0/38
    try:
        r, wall, out = run_checker_timed(["acpi/merged9/a71-merged9.dsl"], timeout=60)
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
        if f"check-acpi.py_sha256_end={live_sha()}" not in text:
            fails.append("missing token: check-acpi.py_sha256_end=<live>")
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
    if f"check-acpi.py_sha256_end={sha}" not in text:
        print("FAIL missing token: check-acpi.py_sha256_end=<live>")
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
            fails += live_checks()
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
