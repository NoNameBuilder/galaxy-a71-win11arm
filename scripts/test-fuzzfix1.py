#!/usr/bin/env python3
"""FUZZFIX1 harness. Stdlib only.

default                 validate FUZZFIX1-AUDIT.md + logs + live checker sha;
                        rebuild minimized case from FUZZ1 hex in scratch,
                        run checker (empty PATH), assert clean rc + no
                        Traceback; scratch removed, asserted absent.
<path>                  validate that audit file instead (flipped tmp copy FAILs rc1).
--seed                  write flipped-token tmp copy under tmp/phase-fuzzfix1/,
                        validate it must FAIL; exits 1 by design (run pre-cleanup).
Exit 0=PASS 1=FAIL.
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fuzzfix1"
AUDIT = ROOT / "FUZZFIX1-AUDIT.md"
CHECKER = ROOT / "scripts/check-acpi.py"
NEEDLES = [
    "pit_cases=120 acpi_cases=110 total_cases=230",
    "violations_pit=0 violations_acpi=5 violations_total=5",
    "VERDICT FIXED",
    "scripts/check-acpi.py:825",
    "ValueError: Exceeds the limit (4300 digits)",
    "minimized_bytes=4371",
    "FAIL dsl-int",
    "merged6 rc=0",
    "merged7 rc=0",
    "merged8 rc=0",
    "SUMMARY pass=74 fail=0 warn=45",
]
LOG_NEEDLES = {
    "logs/phase-fuzzfix1-repro.log": ["Traceback (most recent call last):",
                                      "ValueError: Exceeds the limit (4300 digits)"],
    "logs/phase-fuzzfix1-fix-verify.log": ["FAIL dsl-int", "RESULT FAIL"],
    "logs/phase-fuzzfix1-fuzzrerun.log": ["acpi_cases=110 tracebacks_or_badrc=0", "VERDICT CLEAN"],
    "logs/phase-fuzzfix1-merged6.log": ["SUMMARY pass=74 fail=0 warn=45"],
    "logs/phase-fuzzfix1-merged7.log": ["SUMMARY pass=74 fail=0 warn=45"],
    "logs/phase-fuzzfix1-merged8.log": ["SUMMARY pass=74 fail=0 warn=45"],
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


def live_minimized():
    """Rebuild FUZZ1 minimized case in scratch, run checker, return fails."""
    fails = []
    fuzz1 = read_or_fail(ROOT / "FUZZ1-AUDIT.md")
    if fuzz1 is None:
        return ["live: cannot read FUZZ1-AUDIT.md"]
    m = re.search(r"MINIMIZED_HEX acpi#40 ([0-9a-f]+)", fuzz1)
    if not m:
        return ["live: FUZZ1 MINIMIZED_HEX not found"]
    data = bytes.fromhex(m.group(1))
    if len(data) != 4371:
        fails.append(f"live: minimized bytes={len(data)} != 4371")
    (SCRATCH / "emptybin").mkdir(parents=True, exist_ok=True)
    (SCRATCH / "case-min.dsl").write_bytes(data)
    (SCRATCH / "min.dts").write_text(MIN_DTS)
    env = dict(os.environ)
    env["PATH"] = str(SCRATCH / "emptybin")
    try:
        r = subprocess.run(
            [sys.executable, str(CHECKER), str(SCRATCH / "case-min.dsl"),
             "--dts", str(SCRATCH / "min.dts"), "--stock-dts", "off",
             "--patch", str(ROOT / "patches/moorea-a71-subsys.patch")],
            capture_output=True, text=True, timeout=30, env=env, cwd=str(ROOT))
        out = r.stdout + r.stderr
    except subprocess.TimeoutExpired:
        return fails + ["live: checker timeout"]
    print(f"ok   live minimized: rc={r.returncode} (clean-fail expected)")
    if r.returncode != 1:
        fails.append(f"live: rc={r.returncode} != 1")
    if "Traceback" in out:
        fails.append("live: Traceback in output")
    if "ValueError" in out:
        fails.append("live: ValueError in output")
    if "FAIL dsl-int" not in out:
        fails.append("live: FAIL dsl-int line missing")
    return fails


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    if arg == "--seed":
        text = read_or_fail(AUDIT)
        if text is None:
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        flipped = text.replace("VERDICT FIXED", "VERDICT UNFIXED")
        seed_path.write_text(flipped)
        fails = validate(seed_path.read_text(errors="replace"))
        print(f"seed: flipped VERDICT FIXED->UNFIXED in {seed_path}: rejects={len(fails)}")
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
    flipped = text.replace("VERDICT FIXED", "VERDICT UNFIXED")
    if validate(flipped):
        print("ok   seed(internal): flipped VERDICT FIXED->UNFIXED rejected")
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
        try:
            fails += live_minimized()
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
