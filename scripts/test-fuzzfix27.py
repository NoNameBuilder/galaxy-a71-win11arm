#!/usr/bin/env python3
"""FUZZFIX27 harness. Stdlib only.

default                 validate FUZZFIX27-AUDIT.md + FUZZ27-AUDIT.md + logs +
                        live checker sha; live spots: truncated .aml clean
                        rc1 <=5s no Traceback, fifo-as-.aml clean rc1 instant,
                        valid merged9.aml rc0 74/0/38; TMPDIR residue assert;
                        scratch removed, asserted absent.
<path>                  validate that audit file instead (flipped tmp copy FAILs rc1).
--seed                  write count-token-flipped tmp copy under
                        tmp/phase-fuzzfix27/, validate it must FAIL; rc1 by design.
Exit 0=PASS 1=FAIL.
"""
import hashlib
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fuzzfix27"
AUDIT = ROOT / "FUZZFIX27-AUDIT.md"
FUZZAUDIT = ROOT / "FUZZ27-AUDIT.md"
CHECKER = ROOT / "scripts/check-acpi.py"
NEEDLES = [
    "VERDICT FUZZFIX27-FIXED",
    "check-acpi.py_sha256_start=c7033f547f950b272eccb1b36b7f212162e19aee07817ca74849b136bebd304f",
    "check-acpi.py_sha256_end=0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000",
    "seed=20261239",
    "launched=174",
    "violations_total=0",
    "wall_loop=45.4s",
    "timeout=2",
    "AML input not a regular file",
    "AML input oversize",
    "AML disassembly oversize",
    "SUMMARY pass=74 fail=0 warn=38",
    "SUMMARY pass=74 fail=0 warn=45",
    "SUMMARY pass=88 fail=0 warn=39",
    "801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc",
    "VERDICT violations=0 CLEAN",
]
FUZZ_NEEDLES = [
    "VERDICT FUZZ27-VIOLATIONS-FOUND",
    "seed=20261239",
    "BOMB-1",
    "LINK-1",
    "dt=5.68",
    "dt=6.10",
    "Traceback",
    "801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc",
]
LOG_NEEDLES = {
    "logs/phase-fuzzfix27-run.log": ["seed=20261239", "planned_total=167", "launched=136"],
    "logs/phase-fuzzfix27-tail-pre.log": ["launched=40", "VERDICT CLEAN"],
    "logs/phase-fuzzfix27-rerun.log": ["VERDICT violations=0 CLEAN", "violations_total=0"],
    "logs/phase-fuzzfix27-minimize.log": ["BOMB-1 bomb17000 default", "MINIMIZE-DONE"],
    "logs/phase-fuzzfix27-minimize-post.log": ["BOMB-1 bomb17000 default rc=1", "MINIMIZE-POST-DONE"],
    "logs/phase-fuzzfix27-baselines.log": ["SUMMARY pass=74 fail=0 warn=38", "SUMMARY pass=88 fail=0 warn=39"],
}
MIN_DTS = "/{ };\n"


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


def live_checks():
    fails = []
    tmpdir = SCRATCH / "tmpdir"
    tmpdir.mkdir(parents=True, exist_ok=True)
    min_dts = SCRATCH / "min.dts"
    min_dts.write_text(MIN_DTS)
    env = dict(os.environ)
    env["TMPDIR"] = str(tmpdir)

    def timed(args):
        t0 = time.perf_counter()
        try:
            r = subprocess.run(["nice", "-n", "10", sys.executable, str(CHECKER)] + args,
                               capture_output=True, text=True, errors="replace", timeout=10,
                               env=env, cwd=str(ROOT))
            return r, time.perf_counter() - t0, r.stdout + r.stderr
        except subprocess.TimeoutExpired:
            return None, time.perf_counter() - t0, ""

    def residue(label):
        left = list(tmpdir.iterdir())
        if left:
            fails.append(f"live {label}: TMPDIR residue {[p.name for p in left]}")
        print(f"ok   live {label}: tmpdir_residue={len(left)}")

    def expect(label, args, rc_want, needles):
        r, wall, out = timed(args)
        print(f"ok   live {label}: rc={None if r is None else r.returncode} wall_s={wall:.3f}")
        if r is None:
            fails.append(f"live {label}: timeout>10s")
            return
        if r.returncode != rc_want:
            fails.append(f"live {label}: rc={r.returncode} != {rc_want}")
        if "Traceback" in out:
            fails.append(f"live {label}: Traceback")
        if wall >= 5:
            fails.append(f"live {label}: wall {wall:.2f} >= 5s")
        for n in needles:
            if n not in out:
                fails.append(f"live {label}: missing {n[:60]}")
        residue(label)

    merged9aml = ROOT / "acpi/merged9/a71-merged9.aml"
    (SCRATCH / "trunc512.aml").write_bytes(merged9aml.read_bytes()[:512])
    expect("trunc512-aml", [str(SCRATCH / "trunc512.aml"), "--dts", str(min_dts), "--stock-dts", "off"],
           1, ["FAIL aml iasl -d could not disassemble AML input"])
    fifo = SCRATCH / "fifo.aml"
    if not fifo.exists():
        os.mkfifo(fifo)
    expect("fifo-aml", [str(fifo), "--dts", str(min_dts), "--stock-dts", "off"],
           1, ["FAIL aml AML input not a regular file"])
    expect("merged9-aml", [str(merged9aml)], 0,
           ["SUMMARY pass=74 fail=0 warn=38", "RESULT PASS", "INFO input aml-disassembled="])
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
    fuzz = read_or_fail(FUZZAUDIT)
    if fuzz is None:
        fails.append("fuzz-audit-unreadable")
    else:
        fails += [f"fuzz-audit {n[:60]}" for n in FUZZ_NEEDLES if n not in fuzz]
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
