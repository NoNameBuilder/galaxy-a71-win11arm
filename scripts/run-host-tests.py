#!/usr/bin/env python3
"""One-command runner for scripts/test-*.py (host-only, stdlib only).

Discovery: sorted glob scripts/test-*.py minus EXCLUDED (below).
Tests run plain: [sys.executable, test] cwd=repo root, no extra args
(no --seed), env inherited, sequential, per-test --timeout (default 60s).
* fuzz * harnesses included like any other test-*.py.

Excluded (never run, always listed):
  test-guide35.py, test-outcome4.py, test-specx2.py, test-guide33.py

Report rule: no report file by default (stdout only). --report PATH
only on explicit request, and only under repo root (resolved); outside,
empty, a directory, a .py file, an over-long component, a parent
chain blocked by a non-directory, a non-regular/unwritable target, or
an unwritable/inaccessible parent -> clean rc2 before any test runs.
Harness reports go in tmp/phase-runner1/.

Exit: 0 iff FAIL+TIMEOUT==0 else 1. Runner-own errors: clean rc2,
no traceback.

--skip-snapshot excludes snapshot-scoped-by-design harnesses
(SNAPSHOT_PREFIXES below) from the runnable pool: fast signal runs.
Default unchanged: plain run = all non-EXCLUDED tests.
"""
import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"
EXCLUDED = ("test-guide35.py", "test-outcome4.py",
            "test-specx2.py", "test-guide33.py")
EXCLUDED_SET = frozenset(EXCLUDED)
# sync: suite-report.py SNAPSHOT_PREFIXES (prefixes only; live-tmp / race /
# snapshot-sha / other clusters deliberately NOT skipped = signal).
# Copied, not imported: module name has a hyphen (needs importlib loader).
SNAPSHOT_PREFIXES = ("test-push", "test-assets", "test-release",
                     "test-status", "test-shafix", "test-hangsynth",
                     "test-feed", "test-testguide-push")


def _is_snapshot(name):
    return name.startswith(SNAPSHOT_PREFIXES)


def _pos_int(text):
    try:
        value = int(text)
    except (TypeError, ValueError):
        raise argparse.ArgumentTypeError(
            f"invalid timeout value: {text!r}") from None
    if value <= 0:
        raise argparse.ArgumentTypeError(
            f"timeout must be positive: {text!r}")
    if value > 86400:
        raise argparse.ArgumentTypeError(
            f"timeout too large (max 86400): {text!r}")
    return value


def _head_line(stdout, stderr, fallback):
    for chunk in (stderr, stdout):
        for line in (chunk or "").splitlines():
            if line.strip():
                return line.strip()[:300]
    return fallback


def _validate_report(raw):
    if not raw:
        raise ValueError(
            "--report path must not be empty "
            "(rule: explicit --report only, under repo root)")
    path = Path(raw).expanduser()
    resolved = path.resolve() if path.is_absolute() else (ROOT / path).resolve()
    root = ROOT.resolve()
    if not resolved.is_relative_to(root):
        raise ValueError(
            f"--report path outside repo root refused: {raw} "
            f"(rule: explicit --report only, under repo root)")
    if resolved.is_dir():
        raise ValueError(
            f"--report path is a directory refused: {raw} "
            f"(rule: explicit --report only, under repo root)")
    if resolved.suffix.lower() == ".py":
        raise ValueError(
            f"--report path must not overwrite a .py file refused: {raw} "
            f"(rule: explicit --report only, under repo root)")
    rel_parts = resolved.relative_to(root).parts
    for part in rel_parts:
        if len(part.encode("utf-8", "surrogateescape")) > 255:
            raise ValueError(
                f"--report path component too long refused: {raw} "
                f"(rule: explicit --report only, under repo root)")
    cur = root
    for part in rel_parts[:-1]:
        cur = cur / part
        if cur.exists() and not cur.is_dir():
            raise ValueError(
                f"--report parent is not a directory refused: {raw} "
                f"(rule: explicit --report only, under repo root)")
    # ponytail: shape/writability pre-run guard (FUZZFIX37): existing
    # target must be a writable regular file, nearest existing ancestor
    # a writable directory; symlink loops (stat ELOOP) refuse here,
    # not after tests already ran.
    try:
        resolved.stat()  # follows links: ELOOP on symlink loop -> refuse
    except FileNotFoundError:
        pass  # absent/dangling: the write at the end creates it
    except OSError as exc:
        raise ValueError(
            f"--report path inaccessible refused: {raw} "
            f"(rule: explicit --report only, under repo root)") from exc
    if resolved.exists() and not resolved.is_file():
        raise ValueError(
            f"--report path is not a regular file refused: {raw} "
            f"(rule: explicit --report only, under repo root)")
    if resolved.exists() and not os.access(resolved, os.W_OK):
        raise ValueError(
            f"--report path is not writable refused: {raw} "
            f"(rule: explicit --report only, under repo root)")
    anc = resolved.parent
    while True:
        try:
            os.lstat(anc)
            break
        except FileNotFoundError:
            if anc.parent == anc:
                break
            anc = anc.parent
        except OSError as exc:
            raise ValueError(
                f"--report path inaccessible refused: {raw} "
                f"(rule: explicit --report only, under repo root)") from exc
    if not anc.is_dir() or not os.access(anc, os.W_OK | os.X_OK):
        raise ValueError(
            f"--report parent directory not writable refused: {raw} "
            f"(rule: explicit --report only, under repo root)")
    return resolved


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="run-host-tests.py",
        description="Sequential runner for scripts/test-*.py "
                    "(minus hardcoded EXCLUDED).")
    parser.add_argument("--list", action="store_true",
                        help="list runnable + excluded tests, run none")
    parser.add_argument("--only", action="append", default=[],
                        metavar="PATTERN",
                        help="substring of test filename; repeatable")
    parser.add_argument("--timeout", type=_pos_int, default=60,
                        metavar="N", help="per-test timeout seconds "
                                          "(default 60)")
    parser.add_argument("--skip-snapshot", action="store_true",
                        help="exclude snapshot-scoped-by-design "
                             "harnesses (SNAPSHOT_PREFIXES) from runnable pool")
    parser.add_argument("--report", default=None, metavar="PATH",
                        help="write JSON report (explicit only; "
                             "must be under repo root)")
    args = parser.parse_args(argv)

    if any(p == "" for p in args.only):
        parser.error("--only pattern must not be empty")

    if args.list and args.report is not None:
        parser.error("--report cannot be combined with --list")

    report_path = None
    if args.report is not None:
        try:
            report_path = _validate_report(args.report)
        except (OSError, RuntimeError, ValueError) as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 2

    if not SCRIPTS.is_dir():
        print(f"ERROR: scripts directory missing: {SCRIPTS}",
              file=sys.stderr)
        return 2
    discovered = sorted(p.name for p in SCRIPTS.glob("test-*.py"))
    excluded_present = [n for n in discovered if n in EXCLUDED_SET]
    runnable_all = [n for n in discovered if n not in EXCLUDED_SET]
    skipped_snapshot = ([n for n in runnable_all if _is_snapshot(n)]
                        if args.skip_snapshot else [])
    pool = ([n for n in runnable_all if not _is_snapshot(n)]
            if args.skip_snapshot else runnable_all)

    if args.only:
        runnable = [n for n in pool
                    if any(p in n for p in args.only)]
        if not runnable:
            parser.error("--only matched no runnable tests: "
                         + ", ".join(args.only)
                         + " (excluded tests are never run)")
    else:
        runnable = pool

    print(f"DISCOVERED {len(discovered)}")
    print("EXCLUDED-HARDCODED " + ",".join(EXCLUDED))
    if args.list:
        print(f"RUNNABLE {len(runnable)}")
        for name in runnable:
            print(f"RUN {name}")
        print(f"SKIP-EXCLUDED {len(excluded_present)}")
        for name in excluded_present:
            print(f"SKIP-EXCLUDED {name}")
        if args.skip_snapshot:
            print(f"SKIP-SNAPSHOT {len(skipped_snapshot)}")
            for name in skipped_snapshot:
                print(f"SKIP-SNAPSHOT {name}")
        return 0

    wall_start = time.monotonic()
    results = []
    counts = {"PASS": 0, "FAIL": 0, "TIMEOUT": 0}
    for name in runnable:
        test_path = SCRIPTS / name
        start = time.monotonic()
        status, rc, head = "PASS", 0, ""
        try:
            proc = subprocess.run(
                [sys.executable, str(test_path)],
                cwd=str(ROOT), stdin=subprocess.DEVNULL,
                capture_output=True, text=True, timeout=args.timeout)
            rc = proc.returncode
            if rc != 0:
                status = "FAIL"
                head = _head_line(proc.stdout, proc.stderr, f"rc={rc}")
        except subprocess.TimeoutExpired as exc:
            status, rc = "TIMEOUT", None
            out = exc.stdout.decode(errors="replace") if isinstance(
                exc.stdout, bytes) else (exc.stdout or "")
            err = exc.stderr.decode(errors="replace") if isinstance(
                exc.stderr, bytes) else (exc.stderr or "")
            head = _head_line(out, err, f"timeout>{args.timeout}s")
        except OSError as exc:
            status, rc, head = "FAIL", None, str(exc)[:300]
        duration = round(time.monotonic() - start, 3)
        counts[status] += 1
        results.append({"name": name, "rc": rc, "status": status,
                        "duration_s": duration, "fail_head_line": head})
        line = f"{status} {name} rc={rc} {duration:.3f}s"
        if head:
            line += f" : {head}"
        print(line, flush=True)

    wall_s = round(time.monotonic() - wall_start, 3)
    summary = {"PASS": counts["PASS"], "FAIL": counts["FAIL"],
               "TIMEOUT": counts["TIMEOUT"],
               "SKIP-EXCLUDED": len(excluded_present),
               "RUN": len(results), "DISCOVERED": len(discovered)}
    if args.skip_snapshot:
        summary["SKIPPED-SNAPSHOT"] = len(skipped_snapshot)
    print("SUMMARY PASS={PASS} FAIL={FAIL} TIMEOUT={TIMEOUT} "
          "SKIP-EXCLUDED={SKIP-EXCLUDED} RUN={RUN} "
          "DISCOVERED={DISCOVERED}".format(**summary)
          + (f" SKIPPED-SNAPSHOT={len(skipped_snapshot)}"
             if args.skip_snapshot else ""))
    print(f"WALL_S {wall_s}")

    if report_path is not None:
        data = {"complete": True, "timeout_s": args.timeout,
                "only": list(args.only), "wall_s": wall_s,
                "skip_snapshot": bool(args.skip_snapshot),
                "skipped_snapshot": skipped_snapshot,
                "discovered": len(discovered),
                "excluded_hardcoded": list(EXCLUDED),
                "skip_excluded": excluded_present,
                "results": results, "summary": summary}
        try:
            report_path.parent.mkdir(parents=True, exist_ok=True)
            report_path.write_text(json.dumps(data, indent=2) + "\n",
                                   encoding="utf-8")
        except OSError as exc:
            print(f"ERROR: cannot write report {report_path}: {exc}",
                  file=sys.stderr)
            return 2
    return 0 if counts["FAIL"] + counts["TIMEOUT"] == 0 else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:
        sys.exit(2)
    except Exception as exc:  # runner-own error: clean rc2, no traceback
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(2)
