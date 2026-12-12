#!/usr/bin/env python3
"""RUNNERSKIP1 harness: --skip-snapshot mode of scripts/run-host-tests.py.
Stdlib only. List-scale asserts (no suite run) + two tiny real runs of
test-accfix1.py (non-snapshot, PASS rc0 live; test-safety1.py FAILs live
rc1/9 checks race-census drift, so it cannot serve as PASS-1 target).
Scratch: tmp/phase-runnerskip1/, removed before exit.
--seed: flip taxonomy token 325+316+289+14+12+11+6=973 in a scratch copy
of RUNNERSKIP1-AUDIT.md -> validation fails -> rc1 (expected).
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
AUDIT = ROOT / "RUNNERSKIP1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-runnerskip1"
TINY = "test-accfix1.py"  # non-snapshot, tiny, live PASS (probed rc0)
EXCLUDED4 = {"test-guide35.py", "test-outcome4.py",
             "test-specx2.py", "test-guide33.py"}
TAX_TOK = "325+316+289+14+12+11+6=973"
TOKENS = (TAX_TOK, "--skip-snapshot", "SKIPPED-SNAPSHOT",
          "skip_snapshot", "skipped_snapshot")


def load_suite_report_prefixes():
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


def parse_list(out):
    run, skipex, skipsnap = [], [], []
    for line in out.splitlines():
        if line.startswith("RUN "):
            run.append(line[4:])
        elif line.startswith("SKIP-EXCLUDED ") and line[14:].endswith(".py"):
            skipex.append(line[14:])
        elif line.startswith("SKIP-SNAPSHOT ") and line[14:].endswith(".py"):
            skipsnap.append(line[14:])
    return run, skipex, skipsnap


def check_report_parse(fails, label, report_rel):
    rep = ROOT / report_rel
    p = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "suite-report.py"),
         str(rep), "--json"],
        cwd=str(ROOT), capture_output=True, text=True, timeout=60)
    if p.returncode != 0:
        fails.append(f"{label}: suite-report --json rc={p.returncode} "
                     f"err={p.stderr.strip()!r}")
        return None
    print(f"PASS {label}: suite-report.py --json parses flag report rc0")
    return json.loads(rep.read_text(encoding="utf-8"))


def main(argv):
    if "--seed" in argv:
        try:
            text = AUDIT.read_text(encoding="utf-8")
        except OSError as e:
            print(f"FAIL seed setup: {e}")
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        flipped = SCRATCH / "RUNNERSKIP1-AUDIT.seed.md"
        flipped.write_text(text.replace(TAX_TOK, "325+316+289+14+12+11+6=972"),
                           encoding="utf-8")
        fails = validate_audit(flipped)
        if fails:
            print(f"SEED_EXPECTED_FAIL fails={fails}")
            return 1
        print("FAIL seed: flipped count token accepted")
        return 1

    fails = []
    vfails = validate_audit(AUDIT)
    if vfails:
        fails += vfails
    else:
        print("PASS audit tokens present")

    # Independent live recount (not hardcoded: tree gains files concurrently).
    prefixes = load_suite_report_prefixes()
    all_names = sorted(p.name for p in (ROOT / "scripts").glob("test-*.py"))
    plain_exp = [n for n in all_names if n not in EXCLUDED4]
    snap_exp = [n for n in plain_exp if n.startswith(prefixes)]
    skip_exp = [n for n in plain_exp if not n.startswith(prefixes)]
    print(f"INFO live discovered={len(all_names)} plain={len(plain_exp)} "
          f"snapshot={len(snap_exp)} skip-runnable={len(skip_exp)}")

    try:
        p = run_runner("--list")
        if p.returncode != 0:
            fails.append(f"plain --list rc={p.returncode}")
        run, skipex, skipsnap = parse_list(p.stdout)
        if run != plain_exp:
            fails.append(f"plain --list RUN set != live recount "
                         f"({len(run)} vs {len(plain_exp)})")
        else:
            print(f"PASS plain --list == live recount ({len(run)}), "
                  f"pre-change behavior unchanged")
        if set(skipex) != EXCLUDED4 or skipsnap:
            fails.append(f"plain --list excluded4={sorted(skipex)} "
                         f"snapshot-section={len(skipsnap)}")
        else:
            print("PASS plain --list: EXCLUDED-4 section only, no snapshot section")
        if EXCLUDED4 & set(run):
            fails.append("plain --list: excluded-4 in RUN set")

        p = run_runner("--list", "--skip-snapshot")
        if p.returncode != 0:
            fails.append(f"skip --list rc={p.returncode}")
        run2, skipex2, skipsnap2 = parse_list(p.stdout)
        if run2 != skip_exp:
            fails.append(f"skip --list RUN set != plain-snapshot recount "
                         f"({len(run2)} vs {len(skip_exp)})")
        else:
            print(f"PASS skip --list == plain minus snapshot ({len(run2)} "
                  f"= {len(plain_exp)}-{len(snap_exp)})")
        if skipsnap2 != snap_exp:
            fails.append(f"skip --list SNAPSHOT section != recount "
                         f"({len(skipsnap2)} vs {len(snap_exp)})")
        else:
            print(f"PASS skip --list SNAPSHOT-SKIP section == recount "
                  f"({len(skipsnap2)})")
        if set(skipex2) != EXCLUDED4 or (EXCLUDED4 & set(run2)):
            fails.append("skip --list: excluded-4 wrong")

        # --only matching ONLY snapshot tests + flag -> rc2 clean, 0 run.
        # Pattern 'test-push': bare 'push' would also hit non-snapshot
        # test-docpush.py / test-testguide-push.py live.
        p = run_runner("--skip-snapshot", "--only", "test-push")
        if p.returncode != 2 or "Traceback" in p.stdout + p.stderr \
                or "matched no runnable" not in p.stderr:
            fails.append(f"skip --only test-push rc={p.returncode} "
                         f"err={p.stderr.strip()!r}")
        else:
            print("PASS skip --only test-push -> rc2 clean 0-run "
                  "(empty-after-filter contract)")

        # One tiny real run, flag ON, with report.
        SCRATCH.mkdir(parents=True, exist_ok=True)
        rel_on = "tmp/phase-runnerskip1/accfix1-skip.json"
        p = run_runner("--skip-snapshot", "--only", TINY,
                       "--report", rel_on)
        if p.returncode != 0 or f"PASS {TINY}" not in p.stdout \
                or f"SKIPPED-SNAPSHOT={len(snap_exp)}" not in p.stdout:
            fails.append(f"tiny flag-ON run rc={p.returncode} "
                         f"out={p.stdout.strip()!r} err={p.stderr.strip()!r}")
        else:
            print(f"PASS tiny flag-ON run: PASS 1 ({TINY}), "
                  f"SKIPPED-SNAPSHOT={len(snap_exp)} in summary")
        rep = check_report_parse(fails, "flag ON", rel_on)
        if rep is not None:
            if rep.get("skip_snapshot") is not True \
                    or rep.get("skipped_snapshot") != snap_exp \
                    or [r["name"] for r in rep["results"]] != [TINY] \
                    or rep["summary"].get("SKIPPED-SNAPSHOT") != len(snap_exp):
                fails.append(f"flag-ON report fields wrong: "
                             f"skip_snapshot={rep.get('skip_snapshot')!r} "
                             f"skipped={len(rep.get('skipped_snapshot', []))} "
                             f"results={[r['name'] for r in rep['results']]}")
            else:
                print("PASS flag-ON report: skip_snapshot=true, "
                      "skipped_snapshot==recount, RUN=1")

        # Tiny real run, flag OFF (default unchanged), with report.
        rel_off = "tmp/phase-runnerskip1/accfix1-plain.json"
        p = run_runner("--only", TINY, "--report", rel_off)
        if p.returncode != 0 or f"PASS {TINY}" not in p.stdout \
                or "SKIPPED-SNAPSHOT" in p.stdout:
            fails.append(f"tiny flag-OFF run rc={p.returncode} "
                         f"out={p.stdout.strip()!r}")
        else:
            print("PASS tiny flag-OFF run: PASS 1, plain summary unchanged")
        rep = check_report_parse(fails, "flag OFF", rel_off)
        if rep is not None:
            if rep.get("skip_snapshot") is not False \
                    or rep.get("skipped_snapshot") != [] \
                    or "SKIPPED-SNAPSHOT" in rep["summary"]:
                fails.append("flag-OFF report fields wrong")
            else:
                print("PASS flag-OFF report: skip_snapshot=false, "
                      "skipped_snapshot=[], no SKIPPED-SNAPSHOT summary key")
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
    if SCRATCH.exists():
        fails.append("scratch not cleaned")
    else:
        print("PASS scratch tmp/phase-runnerskip1 cleaned/absent")
    if fails:
        for f in fails:
            print(f"FAIL {f}")
        print("RESULT FAIL")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
