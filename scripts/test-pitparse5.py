#!/usr/bin/env python3
"""Exit-contract harness PITPARSE5 (host-only, stdlib).

Runs 1-4 against scripts/pit-parse.py via nice -n 10 subprocess:
1. Real junk tmp/phase-flash-pit.txt (census size/lines only; ABSENT skip)
   -> expect rc2 BOOT-SIZE-NOT-FOUND.
2. Empty file -> expect rc2.
3. BOOT-only-no-count truncated entry (Entry #0 + Partition Name: BOOT,
   no Block Count, EOF) -> expect rc2, no invented parsed_int.
4. Leak check: Name BOOT in Entry #0, count 32768 only after Entry #1
   header (MODEM) -> expect rc2, NOT 32768-from-next-entry.

All fixtures synthetic/invented, never device data. Scratch:
tmp/phase-pitparse5/ (own subdir, self-cleans every exit).
--seed: fixture 3 mutated to valid (Block Count: 32768 added in-entry)
-> parser rc0 -> rc2 expectation FAIL -> harness exit 1 (expected).

Exit: 0 PASS, 1 FAIL, 2 BLOCKED (parser missing / scratch escapes project).
"""
import argparse
import hashlib
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PARSER = ROOT / "scripts" / "pit-parse.py"
BISECT = ROOT / "BISECT-PROTOCOL.md"
REAL = ROOT / "tmp" / "phase-flash-pit.txt"
SCRATCH = ROOT / "tmp" / "phase-pitparse5"
FIX = SCRATCH / "fixtures"

FAILS = []
CHECKS = 0

F_EMPTY = b""
F_TRUNC = b"--- Entry #0 ---\nPartition Name: BOOT\n"
F_LEAK = (
    b"--- Entry #0 ---\n"
    b"Partition Name: BOOT\n"
    b"--- Entry #1 ---\n"
    b"Partition Block Count: 32768\n"
    b"Partition Name: MODEM\n"
)
F_VALID = (
    b"--- Entry #0 ---\n"
    b"Partition Block Count: 32768\n"
    b"Partition Name: BOOT\n"
)


def check(name, ok, detail=""):
    global CHECKS
    CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(name)
    return ok


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None


def run_parser(path):
    r = subprocess.run(["nice", "-n", "10", sys.executable, str(PARSER), str(path)],
                       capture_output=True, text=True, errors="replace",
                       timeout=30, cwd=str(ROOT))
    print(f"$ nice -n 10 pit-parse.py {path} -> rc={r.returncode}")
    if r.stdout.strip():
        print(r.stdout.rstrip())
    if r.stderr.strip():
        print(f"[stderr] {r.stderr.rstrip()}")
    return r


def cleanup():
    if SCRATCH.is_dir():
        shutil.rmtree(SCRATCH, ignore_errors=True)
    print(f"cleaned {SCRATCH} exists={SCRATCH.exists()}")


def notfound_case(tag, r, forbid=()):
    out = r.stdout + r.stderr
    check(f"{tag}: rc2", r.returncode == 2, f"rc={r.returncode} stdout={r.stdout.strip()!r}")
    check(f"{tag}: BOOT-SIZE-NOT-FOUND stdout", "BOOT-SIZE-NOT-FOUND" in r.stdout)
    check(f"{tag}: BOOT-SIZE-NOT-FOUND stderr", "BOOT-SIZE-NOT-FOUND" in r.stderr)
    check(f"{tag}: no parsed_int", "parsed_int" not in out)
    check(f"{tag}: no traceback", "Traceback" not in out)
    for bad in forbid:
        check(f"{tag}: forbidden {bad} absent", str(bad) not in r.stdout,
              f"stdout={r.stdout.strip()!r}")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--seed", action="store_true",
                    help="fixture3 mutated to valid; rc2 expectation must FAIL rc1")
    args = ap.parse_args()
    if not PARSER.is_file():
        print(f"BLOCKED: parser missing {PARSER}", file=sys.stderr)
        return 2
    if ROOT.resolve() not in SCRATCH.resolve().parents:
        print(f"BLOCKED: scratch escapes project: {SCRATCH}", file=sys.stderr)
        return 2
    parser_before = sha(PARSER)
    print(f"parser sha256 before={parser_before}")
    try:
        FIX.mkdir(parents=True, exist_ok=True)
        if args.seed:
            path = FIX / "3-truncated-seed-valid.txt"
            path.write_bytes(F_VALID)
            r = run_parser(path)
            print(f"seed expected rc2 BOOT-SIZE-NOT-FOUND | "
                  f"actual rc={r.returncode} stdout={r.stdout.strip()!r}")
            check("seed: mutation applied (Block Count present)",
                  b"Partition Block Count: 32768" in F_VALID
                  and b"Partition Block Count" not in F_TRUNC)
            notfound_case("seed", r)
            check("seed: parser file untouched", sha(PARSER) == parser_before)
            print(f"RESULT {'FAIL' if FAILS else 'PASS'} (seed): "
                  f"{len(FAILS)} failure(s), {CHECKS} checks"
                  + (" - expected" if FAILS else " - UNEXPECTED"))
            return 1 if FAILS else 0

        check("BISECT-PROTOCOL.md present", BISECT.is_file())
        if BISECT.is_file():
            b = BISECT.read_text(errors="replace")
            check("BISECT Stage-1 parser cmd present",
                  "python3 scripts/pit-parse.py tmp/phase-flash-pit.txt" in b)
            check("BISECT Stage-1 <=BOOT STOP gate present", "else STOP" in b)

        # Run 1: real junk, census only (no content dump).
        if REAL.is_file():
            size = REAL.stat().st_size
            print(f"real-junk census: path={REAL} size={size}")
            check("run1: real file <=1MB", size <= 1_000_000, f"size={size}")
            if size <= 1_000_000:
                nlines = len(REAL.read_bytes().splitlines())
                print(f"real-junk census: lines={nlines} size={size}")
                r = run_parser(REAL)
                print(f"run1 expected rc2 BOOT-SIZE-NOT-FOUND | "
                      f"actual rc={r.returncode} stdout={r.stdout.strip()!r}")
                notfound_case("run1-real-junk", r)
            else:
                print("run1: oversize >1MB recorded, parser run skipped")
        else:
            print("run1: ABSENT tmp/phase-flash-pit.txt - skip")

        # Run 2: empty.
        p2 = FIX / "2-empty.txt"
        p2.write_bytes(F_EMPTY)
        r = run_parser(p2)
        print(f"run2 expected rc2 BOOT-SIZE-NOT-FOUND | "
              f"actual rc={r.returncode} stdout={r.stdout.strip()!r}")
        notfound_case("run2-empty", r)

        # Run 3: BOOT-only-no-count truncated.
        p3 = FIX / "3-truncated.txt"
        p3.write_bytes(F_TRUNC)
        r = run_parser(p3)
        print(f"run3 expected rc2 BOOT-SIZE-NOT-FOUND (no invented size) | "
              f"actual rc={r.returncode} stdout={r.stdout.strip()!r}")
        notfound_case("run3-truncated", r)

        # Run 4: count after next entry header must not leak to BOOT.
        p4 = FIX / "4-leak.txt"
        p4.write_bytes(F_LEAK)
        r = run_parser(p4)
        print(f"run4 expected rc2 NOT 32768-from-next-entry | "
              f"actual rc={r.returncode} stdout={r.stdout.strip()!r}")
        notfound_case("run4-leak", r, forbid=(32768,))

        check("parser file untouched", sha(PARSER) == parser_before)
        print(f"parser sha256 after={sha(PARSER)}")
        print(f"RESULT {'PASS' if not FAILS else 'FAIL'}: "
              f"{len(FAILS)} failure(s), {CHECKS} checks")
        return 0 if not FAILS else 1
    finally:
        cleanup()


if __name__ == "__main__":
    sys.exit(main())
