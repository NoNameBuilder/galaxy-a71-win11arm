#!/usr/bin/env python3
"""RUNNER1 harness (unit only; never runs the full suite). Stdlib only.

default  live --list/--only/report checks against scripts/run-host-tests.py
         in scratch tmp/phase-runner1/ (self-cleaned; a complete
         full-report.json <=1MB there is validated then retained).
--seed   flipped-token copy of the runner in scratch must FAIL rc1.

Exit 0=PASS 1=FAIL 2=BLOCKED.
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUNNER = ROOT / "scripts" / "run-host-tests.py"
AUDIT = ROOT / "RUNNER1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-runner1"
FULL_REPORT = SCRATCH / "full-report.json"
EXCLUDED = ("test-guide35.py", "test-outcome4.py",
            "test-specx2.py", "test-guide33.py")
RUNNER_NEEDLES = list(EXCLUDED) + [
    "--timeout", "--only", "--report", "--list", "SKIP-EXCLUDED",
    "default=60"]
AUDIT_NEEDLES = [
    "scripts/run-host-tests.py", "SKIP-EXCLUDED", "--timeout 30",
    "full-report.json", "test-guide35.py", "test-outcome4.py",
    "test-specx2.py", "test-guide33.py"]
FAILS = []


def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond:
        FAILS.append(msg)
    return bool(cond)


def run_runner(extra, timeout=120):
    return subprocess.run(
        ["nice", "-n", "10", sys.executable, str(RUNNER), *extra],
        cwd=str(ROOT), stdin=subprocess.DEVNULL,
        capture_output=True, text=True, timeout=timeout)


def validate_runner_text(text):
    return [f"missing token: {n}" for n in RUNNER_NEEDLES if n not in text]


def snapshot():
    names = sorted(p.name for p in (ROOT / "scripts").glob("test-*.py"))
    present = [n for n in EXCLUDED if n in names]
    runnable = {n for n in names if n not in EXCLUDED}
    return runnable, set(present), len(names)


def cleanup(preserve_full):
    unit = SCRATCH / "unit-report.json"
    unit.unlink(missing_ok=True)
    if FULL_REPORT.exists() and not preserve_full:
        FULL_REPORT.unlink(missing_ok=True)
    for p in SCRATCH.glob("run-host-tests-seed.py"):
        p.unlink(missing_ok=True)
    try:
        SCRATCH.rmdir()
    except OSError:
        pass


def seed_mode():
    if not RUNNER.is_file():
        print(f"BLOCKED: runner missing: {RUNNER}", file=sys.stderr)
        return 2
    full_existed = FULL_REPORT.exists()
    preserve = full_existed and FULL_REPORT.stat().st_size <= 1024 * 1024
    SCRATCH.mkdir(parents=True, exist_ok=True)
    seed_path = SCRATCH / "run-host-tests-seed.py"
    flipped = RUNNER.read_text(encoding="utf-8").replace(
        "test-guide35.py", "test-guide35-seedflip.py")
    seed_path.write_text(flipped, encoding="utf-8")
    rejects = validate_runner_text(flipped)
    print(f"seed: flipped test-guide35.py token in {seed_path}: "
          f"rejects={len(rejects)} {rejects[:2]}")
    cleanup(preserve)
    if rejects:
        print("RESULT FAIL (seed, expected: flipped token rejected)")
    else:
        print("RESULT FAIL (seed): flip NOT detected")
    return 1


def full_report_checks():
    """Validate complete full-report.json vs audit, if present."""
    if not FULL_REPORT.is_file():
        print("ok   full-report.json absent: unit mode, full check skipped")
        return False
    try:
        data = json.loads(FULL_REPORT.read_text(encoding="utf-8"))
    except Exception as exc:
        check(False, f"full-report.json parses ({exc})")
        return False
    if not data.get("complete"):
        print("ok   full-report.json incomplete: full check skipped")
        return False
    summ = data.get("summary") or {}
    check(True, f"full-report.json complete discovered={data.get('discovered')}")
    audit_text = AUDIT.read_text(encoding="utf-8", errors="replace") \
        if AUDIT.is_file() else ""
    m = re.search(r"full_summary PASS=(\d+) FAIL=(\d+) TIMEOUT=(\d+) "
                  r"DISCOVERED=(\d+)", audit_text)
    if check(m is not None, "audit has full_summary line"):
        got = tuple(int(x) for x in m.groups())
        want = (summ.get("PASS"), summ.get("FAIL"),
                summ.get("TIMEOUT"), data.get("discovered"))
        check(got == want, f"audit full_summary {got} == report {want}")
    bad = [r["name"] for r in data.get("results", [])
           if r.get("status") in ("FAIL", "TIMEOUT")]
    missing = [n for n in bad if n not in audit_text]
    check(not missing,
          f"every FAIL/TIMEOUT name in audit (bad={len(bad)} "
          f"missing={missing[:5]})")
    return FULL_REPORT.stat().st_size <= 1024 * 1024


def main(argv):
    if argv == ["--seed"]:
        return seed_mode()
    if argv:
        print("FAIL usage: test-runner1.py [--seed]", file=sys.stderr)
        return 1
    if not RUNNER.is_file():
        print(f"BLOCKED: runner missing: {RUNNER}", file=sys.stderr)
        return 2
    if not AUDIT.is_file():
        print(f"BLOCKED: audit missing: {AUDIT}", file=sys.stderr)
        return 2

    preserve_full = False
    try:
        rtext = RUNNER.read_text(encoding="utf-8", errors="replace")
        check(not validate_runner_text(rtext),
              "runner tokens present (excluded set, flags, default=60)")
        atext = AUDIT.read_text(encoding="utf-8", errors="replace")
        check(not [n for n in AUDIT_NEEDLES if n not in atext],
              "audit tokens present")

        before = snapshot()
        r = run_runner(["--list"], timeout=60)
        after = snapshot()
        check(r.returncode == 0, f"--list rc0 (got {r.returncode})")
        check("Traceback" not in r.stdout + r.stderr, "--list no traceback")
        listed = {ln[4:] for ln in r.stdout.splitlines()
                  if ln.startswith("RUN ")}
        skipped = {ln.split()[1] for ln in r.stdout.splitlines()
                   if ln.startswith("SKIP-EXCLUDED ")
                   and len(ln.split()) == 2
                   and ln.split()[1].endswith(".py")}
        matched = before if listed == before[0] else (
            after if listed == after[0] else None)
        check(matched is not None,
              f"--list runnable == live glob-minus-excluded "
              f"(listed={len(listed)} live={len(before[0])})")
        if matched is not None:
            check(skipped == matched[1],
                  f"--list SKIP-EXCLUDED == present excluded {sorted(matched[1])}")
            check("test-runner1.py" in listed,
                  "--list contains test-runner1.py itself")
        check(not (set(EXCLUDED) & listed),
              "excluded never in run set")

        SCRATCH.mkdir(parents=True, exist_ok=True)
        unit_report = SCRATCH / "unit-report.json"
        # Runner contract for --only: exactly 1 dispatched, rc faithfully
        # propagated (runner rc0 iff test rc0). Target verdict is the
        # target harness's own snapshot, not the runner's.
        r = run_runner(["--only", "test-safety1", "--timeout", "60",
                        "--report", str(unit_report)], timeout=180)
        try:
            data = json.loads(unit_report.read_text(encoding="utf-8"))
            res = data["results"]
            summ = data["summary"]
            check(len(res) == 1 and res[0]["name"] == "test-safety1.py"
                  and summ["RUN"] == 1
                  and summ["PASS"] + summ["FAIL"] + summ["TIMEOUT"] == 1
                  and isinstance(res[0]["duration_s"], (int, float)),
                  "--only test-safety1 runs exactly 1 (report parses)")
            check(r.returncode == (0 if res[0]["rc"] == 0 else 1),
                  f"--only test-safety1 rc faithful "
                  f"(runner {r.returncode} vs test {res[0]['rc']})")
            check(data["summary"]["SKIP-EXCLUDED"] == len(before[1]),
                  "unit-report SKIP-EXCLUDED == present excluded count")
        except Exception as exc:
            check(False, f"--only test-safety1 report ({exc})")
        # PASS=1 dispatch on a text-token harness (fast, stable target).
        r = run_runner(["--only", "test-fuzz2", "--timeout", "60"],
                       timeout=180)
        check(r.returncode == 0
              and "PASS test-fuzz2.py" in r.stdout
              and "SUMMARY PASS=1 FAIL=0 TIMEOUT=0" in r.stdout
              and "RUN=1" in r.stdout,
              f"--only test-fuzz2 exactly 1, summary PASS=1 "
              f"(runner rc={r.returncode})")

        r = run_runner(["--only", "nonexistent-runner1-zzz"], timeout=60)
        check(r.returncode == 2 and "Traceback" not in r.stdout + r.stderr
              and "--only" in r.stdout + r.stderr,
              f"--only nonexistent rc2 clean (got {r.returncode})")

        r = run_runner(["--only", "test-guide35.py"], timeout=60)
        check(r.returncode == 2 and "Traceback" not in r.stdout + r.stderr
              and "PASS test-guide35" not in r.stdout,
              f"--only excluded-only rc2, never run (got {r.returncode})")

        for extra in (["--timeout", "abc", "--only", "test-safety1"],
                      ["--timeout", "0", "--only", "test-safety1"]):
            r = run_runner(extra, timeout=60)
            check(r.returncode == 2
                  and "Traceback" not in r.stdout + r.stderr,
                  f"{' '.join(extra)} rc2 clean (got {r.returncode})")

        outside = ROOT.parent / "runner1-outside-should-not-exist.json"
        existed_before = outside.exists()
        r = run_runner(["--only", "test-safety1", "--report",
                        str(outside)], timeout=60)
        check(r.returncode == 2 and "Traceback" not in r.stdout + r.stderr,
              f"--report outside repo root rc2 clean (got {r.returncode})")
        if not existed_before:
            check(not outside.exists(),
                  "--report outside repo root not created")

        preserve_full = full_report_checks()
    finally:
        cleanup(preserve_full)

    if preserve_full:
        print(f"ok   scratch retained: {FULL_REPORT} "
              f"({FULL_REPORT.stat().st_size}B <=1MB deliverable)")
    else:
        check(not SCRATCH.exists(), f"scratch absent after cleanup: {SCRATCH}")
    print(f"RESULT {'FAIL' if FAILS else 'PASS'}: {len(FAILS)} failure(s)")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
