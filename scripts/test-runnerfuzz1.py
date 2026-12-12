#!/usr/bin/env python3
"""RUNNERFUZZ1 harness: live contract spots for scripts/run-host-tests.py.
Stdlib only, tiny patterns only (never runs the full suite).

default  excluded-only pattern refuse/0-run; bad+huge --timeout rc2 clean;
         --report traversal/dir refuse pre-run; empty --only refuse;
         one tiny valid run (--only test-statusrc1) with strict JSON report;
         scratch tmp/phase-runnerfuzz1/ self-cleaned, asserted absent.
--seed   flipped-token copy of the runner in scratch must FAIL rc1.

Exit 0=PASS 1=FAIL 2=BLOCKED.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUNNER = ROOT / "scripts" / "run-host-tests.py"
SCRATCH = ROOT / "tmp" / "phase-runnerfuzz1"
EXCLUDED = ("test-guide35.py", "test-outcome4.py",
            "test-specx2.py", "test-guide33.py")
NEEDLES = list(EXCLUDED) + [
    "--timeout", "--only", "--report", "--list", "default=60",
    "timeout too large", "must not be empty"]
RES_RE = re.compile(r"^(PASS|FAIL|TIMEOUT) \S+\.py ", re.M)
FAILS = []


def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond:
        FAILS.append(msg)
    return bool(cond)


def run_runner(extra, timeout=30):
    return subprocess.run(
        ["nice", "-n", "10", sys.executable, str(RUNNER), *extra],
        cwd=str(ROOT), stdin=subprocess.DEVNULL,
        capture_output=True, text=True, timeout=timeout)


def clean_out(out):
    return "Traceback" not in out and not RES_RE.search(out)


def cleanup_harness_files():
    (SCRATCH / "harness-report.json").unlink(missing_ok=True)
    (SCRATCH / "run-host-tests-seed.py").unlink(missing_ok=True)
    try:
        SCRATCH.rmdir()
    except OSError:
        pass


def seed_mode():
    if not RUNNER.is_file():
        print(f"BLOCKED: runner missing: {RUNNER}", file=sys.stderr)
        return 2
    SCRATCH.mkdir(parents=True, exist_ok=True)
    seed_path = SCRATCH / "run-host-tests-seed.py"
    flipped = RUNNER.read_text(encoding="utf-8").replace(
        "test-outcome4.py", "test-outcome4-seedflip.py")
    seed_path.write_text(flipped, encoding="utf-8")
    rejects = [n for n in NEEDLES if n not in flipped]
    print(f"seed: flipped test-outcome4.py token in {seed_path}: "
          f"rejects={len(rejects)} {rejects[:2]}")
    cleanup_harness_files()
    if rejects:
        print("RESULT FAIL (seed, expected: flipped token rejected)")
    else:
        print("RESULT FAIL (seed): flip NOT detected")
    return 1


def main(argv):
    if argv == ["--seed"]:
        return seed_mode()
    if argv:
        print("FAIL usage: test-runnerfuzz1.py [--seed]", file=sys.stderr)
        return 1
    if not RUNNER.is_file():
        print(f"BLOCKED: runner missing: {RUNNER}", file=sys.stderr)
        return 2
    try:
        rtext = RUNNER.read_text(encoding="utf-8", errors="replace")
        check(not [n for n in NEEDLES if n not in rtext],
              "runner tokens present (excluded set, flags, default=60, fixes)")

        r = run_runner(["--only", "test-outcome4"])
        out = r.stdout + r.stderr
        check(r.returncode == 2 and "Traceback" not in out
              and not re.search(r"^(PASS|FAIL|TIMEOUT) test-outcome4\.py", out, re.M),
              f"--only test-outcome4 (excluded-only) rc2, 0 run (rc={r.returncode})")

        for extra in (["--timeout", "abc", "--only", "test-statusrc1"],
                      ["--timeout", "999999999999", "--only", "test-statusrc1"]):
            r = run_runner(extra)
            out = r.stdout + r.stderr
            check(r.returncode == 2 and "Traceback" not in out
                  and "DISCOVERED" not in out and not RES_RE.search(out),
                  f"{' '.join(extra)} rc2 clean pre-run (rc={r.returncode})")

        SCRATCH.mkdir(parents=True, exist_ok=True)
        outside = ROOT.parent / "runnerfuzz1-harness-outside.json"
        existed_before = outside.exists()
        r = run_runner(["--only", "test-statusrc1", "--report", str(outside)])
        out = r.stdout + r.stderr
        check(r.returncode == 2 and clean_out(out),
              f"--report traversal outside root rc2 clean pre-run (rc={r.returncode})")
        if not existed_before:
            check(not outside.exists(), "--report traversal target not created")

        r = run_runner(["--only", "test-statusrc1", "--report", str(SCRATCH)])
        out = r.stdout + r.stderr
        check(r.returncode == 2 and clean_out(out),
              f"--report existing directory rc2 clean pre-run (rc={r.returncode})")

        r = run_runner(["--list", "--only", ""])
        out = r.stdout + r.stderr
        check(r.returncode == 2 and "Traceback" not in out,
              f"--list --only '' rc2 clean (rc={r.returncode})")

        report = SCRATCH / "harness-report.json"
        r = run_runner(["--only", "test-statusrc1", "--report", str(report)])
        out = r.stdout + r.stderr
        check(r.returncode in (0, 1) and "SUMMARY" in out
              and "Traceback" not in out,
              f"--only test-statusrc1 runs tiny, summary present (rc={r.returncode})")
        try:
            data = json.loads(report.read_text(encoding="utf-8"))
            s, res = data["summary"], data["results"]
            check(len(res) == 1 and res[0]["name"] == "test-statusrc1.py"
                  and s["PASS"] + s["FAIL"] + s["TIMEOUT"] == s["RUN"] == 1
                  and not {x["name"] for x in res} & set(EXCLUDED),
                  "report JSON strict-parses, 1 result, summary consistent")
        except Exception as exc:
            check(False, f"report JSON parses ({exc})")
    finally:
        cleanup_harness_files()
    check(not SCRATCH.exists(), f"scratch absent after cleanup: {SCRATCH}")
    print(f"RESULT {'FAIL' if FAILS else 'PASS'}: {len(FAILS)} failure(s)")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
