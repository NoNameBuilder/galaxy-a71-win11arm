#!/usr/bin/env python3
"""FUZZ9 harness. Stdlib only.

default                 validate FUZZFIX9-AUDIT.md + logs + live checker sha;
                        live runs in scratch: merged9 .aml rc0 74/0/38,
                        garbage .aml clean rc1, length=36 mutant clean rc1
                        (no Traceback), iasl-stub-hang clean rc1 within
                        internal 4s, iasl-absent clean rc1, FUZZ1 minimized
                        clean rc1; scratch removed, asserted absent.
<path>                  validate that audit file instead (flipped tmp copy FAILs rc1).
--seed                  write flipped-sha-token tmp copy under tmp/phase-fuzz9/,
                        validate it must FAIL; exits 1 by design (run pre-cleanup).
Exit 0=PASS 1=FAIL.
"""
import hashlib
import os
import re
import shutil
import struct
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fuzz9"
AUDIT = ROOT / "FUZZFIX9-AUDIT.md"
CHECKER = ROOT / "scripts/check-acpi.py"
AML9 = ROOT / "acpi/merged9/a71-merged9.aml"
NEEDLES = [
    "VERDICT FUZZFIX9-OK",
    "check-acpi.py_sha256=",
    "84da746233aa66fc75d04f85edb9ff8c9c8b16ab21f37eb65079c9ded3de0a82",
    "b66dba1d50bfdf9751d57c2bb1ba4b5c1b570757e61108947c1a28589796744f",
    "seed 20261220",
    "violations_total=0",
    "SUMMARY pass=74 fail=0 warn=38",
    "SUMMARY pass=74 fail=0 warn=45",
    "801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc",
    "FAIL aml iasl -d failed to run",
    "FAIL aml iasl not found on PATH; cannot disassemble .aml input (install acpica-tools)",
    "FAIL dsl-int",
    "ASL+ Optimizing Compiler/Disassembler version 20251212",
]
LOG_NEEDLES = {
    "logs/phase-fuzz9-run.log": ["violations_total=8", "VERDICT violations=8", "mutations=127"],
    "logs/phase-fuzz9-rerun.log": ["violations_total=0", "VERDICT violations=0",
                                   "SUMMARY pass=74 fail=0 warn=38"],
    "logs/phase-fuzz9-regression.log": ["SUMMARY pass=74 fail=0 warn=38",
                                        "SUMMARY pass=74 fail=0 warn=45", "FAIL dsl-int"],
}
MIN_DTS = ('/{ model="x"; };\n'
           'testdev { compatible="qcom,test"; reg=<0x1000 0x100>; interrupts=<GIC_SPI 10 4>; };\n'
           'pdc { compatible="qcom,pdc"; qcom,pdc-ranges=<0 100 100>; };\n')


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


def run_checker(args, env=None):
    r = subprocess.run([sys.executable, str(CHECKER)] + args,
                       capture_output=True, text=True, errors="replace", timeout=30,
                       env=env, cwd=str(ROOT))
    return r, r.stdout + r.stderr


def live_checks():
    fails = []
    SCRATCH.mkdir(parents=True, exist_ok=True)
    (SCRATCH / "emptybin").mkdir(exist_ok=True)
    stubbin = SCRATCH / "stubbin"
    stubbin.mkdir(exist_ok=True)
    (stubbin / "iasl").write_text("#!/bin/sh\nexec /usr/bin/sleep 30\n")
    (stubbin / "iasl").chmod(0o755)

    def expect(label, args, rc_want, needles, env=None):
        try:
            r, out = run_checker(args, env)
        except subprocess.TimeoutExpired:
            fails.append(f"live {label}: timeout")
            print(f"FAIL live {label}: timeout")
            return
        print(f"ok   live {label}: rc={r.returncode}")
        if r.returncode != rc_want:
            fails.append(f"live {label}: rc={r.returncode} != {rc_want}")
        if "Traceback" in out:
            fails.append(f"live {label}: Traceback in output")
        for n in needles:
            if n not in out:
                fails.append(f"live {label}: missing {n[:60]}")

    if AML9.exists():
        expect("merged9-aml", [str(AML9)], 0,
               ["SUMMARY pass=74 fail=0 warn=38", "RESULT PASS", "INFO input aml-disassembled="])
    else:
        fails.append("live merged9-aml: seed absent")

    (SCRATCH / "garbage.aml").write_bytes(b"garbage-not-aml\x00\x01\x02")
    expect("garbage-aml", [str(SCRATCH / "garbage.aml")], 1,
           ["FAIL aml iasl -d could not disassemble AML input"])

    mut = bytearray(AML9.read_bytes())
    struct.pack_into("<I", mut, 4, 36)
    (SCRATCH / "len36.aml").write_bytes(bytes(mut))
    expect("len36-aml", [str(SCRATCH / "len36.aml")], 1, ["INFO input aml="])

    env = dict(os.environ)
    env["PATH"] = str(stubbin)
    expect("stubhang-aml", [str(AML9)], 1,
           ["FAIL aml iasl -d failed to run"], env)

    env = dict(os.environ)
    env["PATH"] = str(SCRATCH / "emptybin")
    expect("noiasl-aml", [str(AML9)], 1,
           ["FAIL aml iasl not found on PATH; cannot disassemble .aml input (install acpica-tools)"], env)

    fuzz1 = read_or_fail(ROOT / "FUZZ1-AUDIT.md")
    m = re.search(r"MINIMIZED_HEX acpi#40 ([0-9a-f]+)", fuzz1 or "")
    if not m:
        fails.append("live fuzz1: MINIMIZED_HEX not found")
    else:
        data = bytes.fromhex(m.group(1))
        if len(data) != 4371:
            fails.append(f"live fuzz1: bytes={len(data)} != 4371")
        (SCRATCH / "case-min.dsl").write_bytes(data)
        (SCRATCH / "min.dts").write_text(MIN_DTS)
        env = dict(os.environ)
        env["PATH"] = str(SCRATCH / "emptybin")
        expect("fuzz1-minimized",
               [str(SCRATCH / "case-min.dsl"), "--dts", str(SCRATCH / "min.dts"),
                "--stock-dts", "off", "--patch",
                str(ROOT / "patches/moorea-a71-subsys.patch")],
               1, ["FAIL dsl-int", "RESULT FAIL"], env)
    return fails


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    if arg == "--seed":
        text = read_or_fail(AUDIT)
        if text is None:
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        flipped = text.replace(f"check-acpi.py_sha256={live_sha()}",
                               "check-acpi.py_sha256=" + "0" * 64)
        seed_path.write_text(flipped)
        fails = validate(seed_path.read_text(errors="replace"))
        sha_absent = f"check-acpi.py_sha256={live_sha()}" not in seed_path.read_text(errors="replace")
        if sha_absent:
            fails.append("sha-token: flipped live sha absent")
        print(f"seed: flipped sha token in {seed_path}: rejects={len(fails)} sha-token-absent={sha_absent}")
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
    flipped = text.replace(f"check-acpi.py_sha256={sha}", "check-acpi.py_sha256=" + "0" * 64)
    if validate(flipped) or f"check-acpi.py_sha256={sha}" not in flipped:
        print("ok   seed(internal): flipped sha token rejected")
    else:
        print("FAIL seed(internal): flipped sha accepted")
        fails.append("seed-internal-sha")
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
