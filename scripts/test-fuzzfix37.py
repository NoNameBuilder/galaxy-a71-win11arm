#!/usr/bin/env python3
"""FUZZFIX37 harness: live contract spots for scripts/run-host-tests.py
post report-validation shape/writability guard. Stdlib only, list-scale
+ refuse spots (no suite run, no tiny exec needed: all spots rc2/list).
Scratch: tmp/phase-fuzzfix37/, removed before exit.
--seed: flip violations=0 token in a scratch copy of FUZZFIX37-AUDIT.md
-> validation fails -> rc1 (expected).
Exit: 0=PASS 1=FAIL.
"""
import hashlib
import importlib.util
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUNNER = ROOT / "scripts" / "run-host-tests.py"
AUDIT = ROOT / "FUZZFIX37-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-fuzzfix37"
EXCL4 = {"test-guide35.py", "test-outcome4.py",
         "test-specx2.py", "test-guide33.py"}
TOKENS = ("32b7149c", "20261249", "183", "violations=0", "--skip-snapshot")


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


def run_runner(*args, timeout=30):
    return subprocess.run(
        [sys.executable, str(RUNNER), *[str(a) for a in args]],
        cwd=str(ROOT), capture_output=True, text=True, timeout=timeout)


def parse_run(out):
    return [l[4:] for l in out.splitlines() if l.startswith("RUN ")]


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main(argv):
    if "--seed" in argv:
        try:
            text = AUDIT.read_text(encoding="utf-8")
        except OSError as e:
            print(f"FAIL seed setup: {e}")
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        flipped = SCRATCH / "FUZZFIX37-AUDIT.seed.md"
        flipped.write_text(text.replace("violations=0", "violations=9"),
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

    try:
        p = run_runner("--list")
        plain_run = parse_run(p.stdout)
        p2 = run_runner("--list", "--skip-snapshot")
        skip_run = parse_run(p2.stdout)
        delta = len(plain_run) - len(skip_run)
        if p.returncode != 0 or p2.returncode != 0 \
                or plain_run != plain_exp or delta <= 0 \
                or delta != len(snap_exp) \
                or [n for n in skip_run if n.startswith(prefixes)]:
            fails.append(f"list delta rc={p.returncode}/{p2.returncode} "
                         f"plain={len(plain_run)} skip={len(skip_run)} "
                         f"delta={delta} snap={len(snap_exp)}")
        else:
            print(f"PASS plain-vs-skip --list delta>0 ({delta} = "
                  f"snapshot recount), skip RUN == plain minus snapshot")

        p = run_runner("--only", "test-accfix1.py", "--timeout",
                       "99999999999999999999")
        if p.returncode != 2 or "Traceback" in p.stdout + p.stderr \
                or "DISCOVERED" in p.stdout or "PASS " in p.stdout:
            fails.append(f"huge-timeout rc={p.returncode} "
                         f"err={p.stderr.strip()[:160]!r}")
        else:
            print("PASS huge-timeout rc2 clean pre-run (no Traceback)")

        victim = ROOT / "scripts" / "test-accfix1.py"
        before = sha(victim)
        p = run_runner("--only", "test-accfix1.py", "--report",
                       "scripts/test-accfix1.py")
        if p.returncode != 2 or "Traceback" in p.stdout + p.stderr \
                or "DISCOVERED" in p.stdout or "PASS " in p.stdout \
                or sha(victim) != before:
            fails.append(f"report-to-.py rc={p.returncode} "
                         f"err={p.stderr.strip()[:160]!r}")
        else:
            print("PASS report-to-.py rc2 clean pre-run, target unchanged")
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
    if SCRATCH.exists():
        fails.append("scratch not cleaned")
    else:
        print("PASS scratch tmp/phase-fuzzfix37 cleaned/absent")
    if fails:
        for f in fails:
            print(f"FAIL {f}")
        print("RESULT FAIL")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
