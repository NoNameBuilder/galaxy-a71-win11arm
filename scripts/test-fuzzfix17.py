#!/usr/bin/env python3
"""FUZZFIX17 harness: live contract spots for --skip-snapshot mode.
Stdlib only, list-scale + one tiny run (test-accfix1.py, non-snapshot PASS).
Scratch: tmp/phase-fuzzfix17/, removed before exit.
--seed: flip skipped_snapshot token in a scratch copy of FUZZ17-AUDIT.md
-> validation fails -> rc1 (expected).
Exit: 0=PASS 1=FAIL.
"""
import importlib.util
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUNNER = ROOT / "scripts" / "run-host-tests.py"
AUDIT = ROOT / "FUZZ17-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-fuzzfix17"
TINY = "test-accfix1.py"
EXCL4 = {"test-guide35.py", "test-outcome4.py",
         "test-specx2.py", "test-guide33.py"}
TOKENS = ("--skip-snapshot", "skip_snapshot", "skipped_snapshot",
          "20261229", "227")


def load_suite_prefixes():
    spec = importlib.util.spec_from_file_location(
        "suite_report", ROOT / "scripts" / "suite-report.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return tuple(p for p, _ in mod.SNAPSHOT_PREFIXES)


def validate_audit(path):
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as e:
        return [f"audit unreadable: {e}"]
    return [f"token missing: {t}" for t in TOKENS if t not in text]


def run_runner(*args, timeout=60):
    return subprocess.run(
        [sys.executable, str(RUNNER), *[str(a) for a in args]],
        cwd=str(ROOT), capture_output=True, text=True, timeout=timeout)


def parse_run(out):
    return [l[4:] for l in out.splitlines() if l.startswith("RUN ")]


def main(argv):
    if "--seed" in argv:
        try:
            text = AUDIT.read_text(encoding="utf-8")
        except OSError as e:
            print(f"FAIL seed setup: {e}")
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        flipped = SCRATCH / "FUZZ17-AUDIT.seed.md"
        flipped.write_text(text.replace("skipped_snapshot", "skipped_snapsh0t"),
                           encoding="utf-8")
        fails = validate_audit(flipped)
        shutil.rmtree(SCRATCH, ignore_errors=True)
        if fails:
            print(f"SEED_EXPECTED_FAIL fails={fails}")
            return 1
        print("FAIL seed: flipped token accepted")
        return 1

    fails = []
    vfails = validate_audit(AUDIT)
    if vfails:
        fails += vfails
    else:
        print("PASS audit tokens present")

    prefixes = load_suite_prefixes()
    all_names = sorted(p.name for p in (ROOT / "scripts").glob("test-*.py"))
    plain_exp = [n for n in all_names if n not in EXCL4]
    snap_exp = [n for n in plain_exp if n.startswith(prefixes)]
    skip_exp = [n for n in plain_exp if not n.startswith(prefixes)]
    print(f"INFO live discovered={len(all_names)} plain={len(plain_exp)} "
          f"snapshot={len(snap_exp)} skip-runnable={len(skip_exp)}")

    try:
        p = run_runner("--list")
        plain_run = parse_run(p.stdout)
        if p.returncode != 0 or plain_run != plain_exp:
            fails.append(f"plain --list rc={p.returncode} run={len(plain_run)} "
                         f"exp={len(plain_exp)}")
        else:
            print(f"PASS plain --list == live recount ({len(plain_run)})")

        p = run_runner("--list", "--skip-snapshot")
        skip_run = parse_run(p.stdout)
        delta = len(plain_run) - len(skip_run)
        if p.returncode != 0 or skip_run != skip_exp or delta <= 0 \
                or delta != len(snap_exp):
            fails.append(f"skip --list rc={p.returncode} run={len(skip_run)} "
                         f"delta={delta} exp_snap={len(snap_exp)}")
        else:
            print(f"PASS skip --list delta>0 ({delta} = snapshot recount), "
                  f"RUN == plain minus snapshot ({len(skip_run)})")
        if EXCL4 & set(skip_run) or \
                [n for n in skip_run if n.startswith(prefixes)]:
            fails.append("skip --list: excluded/snapshot name in RUN set")

        p = run_runner("--skip-snapshot", "--only", "test-push")
        if p.returncode != 2 or "Traceback" in p.stdout + p.stderr \
                or "matched no runnable" not in p.stderr \
                or "PASS " in p.stdout or "FAIL " in p.stdout:
            fails.append(f"snapshot-only --only+skip rc={p.returncode} "
                         f"err={p.stderr.strip()!r}")
        else:
            print("PASS snapshot-only --only test-push +skip -> rc2 clean 0-run")

        SCRATCH.mkdir(parents=True, exist_ok=True)
        rel = "tmp/phase-fuzzfix17/skip-report.json"
        p = run_runner("--skip-snapshot", "--only", TINY, "--report", rel)
        if p.returncode != 0 or f"PASS {TINY}" not in p.stdout \
                or f"SKIPPED-SNAPSHOT={len(snap_exp)}" not in p.stdout:
            fails.append(f"tiny skip run rc={p.returncode} "
                         f"out={p.stdout.strip()!r} err={p.stderr.strip()!r}")
        else:
            print(f"PASS tiny skip run PASS 1 ({TINY}), "
                  f"SKIPPED-SNAPSHOT={len(snap_exp)}")
        rep_path = ROOT / rel
        q = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "suite-report.py"),
             str(rep_path), "--json"],
            cwd=str(ROOT), capture_output=True, text=True, timeout=60)
        if q.returncode != 0:
            fails.append(f"suite-report --json rc={q.returncode} "
                         f"err={q.stderr.strip()!r}")
        else:
            rep = json.loads(rep_path.read_text(encoding="utf-8"))
            payload = json.loads(q.stdout)
            if rep.get("skip_snapshot") is not True \
                    or rep.get("skipped_snapshot") != snap_exp \
                    or [r["name"] for r in rep["results"]] != [TINY] \
                    or payload["totals"]["RUN"] != 1:
                fails.append("skip report fields / suite-report totals wrong")
            else:
                print("PASS suite-report parses skip-report rc0; "
                      "skip_snapshot/skipped_snapshot fields consistent")
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
    if SCRATCH.exists():
        fails.append("scratch not cleaned")
    else:
        print("PASS scratch tmp/phase-fuzzfix17 cleaned/absent")
    if fails:
        for f in fails:
            print(f"FAIL {f}")
        print("RESULT FAIL")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
