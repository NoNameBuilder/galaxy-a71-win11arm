#!/usr/bin/env python3
"""BINARY-LITERAL-TEMPLATE harness PITPARSE4 (host-only, stdlib).

Fixtures A/B built strictly from HEIMBIN-AUDIT.md quoted local-binary
literals (%d/%s filled): '--- PIT Header ---', '--- Entry #%d ---',
'Partition Block Size/Offset: %d', 'Partition Block Count: %d' (before
'Partition Name: %s'), 'Partition Name: %s'. No other literal invented.
Counts synthetic/invented, never device data. Parser run via subprocess
under nice -n 10. Scratch: tmp/phase-pitparse4/ (self-cleans every exit).

A: RECOVERY 65536, BOOT 32768 (Block Count first, then Name), MODEM decoy.
B: A + BOOT_0 111 entry before BOOT -> expect exact BOOT 32768.
--seed: fixture A 'Partition Name: BOOT' -> 'BOOT_0' -> parser rc2 ->
found-assert FAIL -> exit 1 (expected).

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
HEIMBIN = ROOT / "HEIMBIN-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-pitparse4"
FIX = SCRATCH / "fixtures"

FAILS = []
CHECKS = 0
BOOT_STD = 32768
SIZE_OFFSET = 512  # %d fill for Partition Block Size/Offset; excluded by parser


def entry(i, name, count):
    # Only HEIMBIN-quoted literals; Size/Offset before Block Count here is a
    # fixture choice (HEIMBIN proves literal, not runtime position); parser
    # excludes Block Size lines regardless of position.
    return (
        f"--- Entry #{i} ---\n"
        f"Partition Block Size/Offset: {SIZE_OFFSET}\n"
        f"Partition Block Count: {count}\n"
        f"Partition Name: {name}\n"
    )


def build_fixtures():
    a = (
        "--- PIT Header ---\n"
        + entry(0, "RECOVERY", 65536)
        + entry(1, "BOOT", BOOT_STD)
        + entry(2, "MODEM", 131072)
    )
    b = (
        "--- PIT Header ---\n"
        + entry(0, "RECOVERY", 65536)
        + entry(1, "BOOT_0", 111)
        + entry(2, "BOOT", BOOT_STD)
        + entry(3, "MODEM", 131072)
    )
    return {"A": a.encode(), "B": b.encode()}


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


def found_case(tag, r, expected):
    out = r.stdout + r.stderr
    check(f"{tag}: rc0", r.returncode == 0, f"rc={r.returncode}")
    check(f"{tag}: raw_token={expected}", f"raw_token={expected}" in out)
    check(f"{tag}: parsed_int={expected}", f"parsed_int={expected}" in out)
    check(f"{tag}: verbatim Partition Name: BOOT", "Partition Name: BOOT" in out)
    check(f"{tag}: verbatim Partition Block Count: {expected}",
          f"Partition Block Count: {expected}" in out)
    check(f"{tag}: no traceback", "Traceback" not in out)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--seed", action="store_true",
                    help="fixture A BOOT->BOOT_0 renamed; must FAIL rc1")
    args = ap.parse_args()
    if not PARSER.is_file():
        print(f"BLOCKED: parser missing {PARSER}", file=sys.stderr)
        return 2
    if ROOT.resolve() not in SCRATCH.resolve().parents:
        print(f"BLOCKED: scratch escapes project: {SCRATCH}", file=sys.stderr)
        return 2
    parser_before = sha(PARSER)
    fixtures = build_fixtures()
    try:
        FIX.mkdir(parents=True, exist_ok=True)
        if args.seed:
            text = fixtures["A"].decode()
            seeded = text.replace("Partition Name: BOOT\n",
                                  "Partition Name: BOOT_0\n", 1)
            check("seed: BOOT->BOOT_0 applied to fixture A copy", seeded != text)
            path = FIX / "A-seed.txt"
            path.write_bytes(seeded.encode())
            r = run_parser(path)
            out = r.stdout + r.stderr
            print(f"A-seed expected rc0 parsed_int={BOOT_STD} | "
                  f"actual rc={r.returncode} stdout={r.stdout.strip()!r}")
            check("seed: parser finds BOOT (expected FAIL)",
                  r.returncode == 0 and f"parsed_int={BOOT_STD}" in out,
                  f"rc={r.returncode} (BOOT_0 correctly excluded)")
            check("seed: parser file untouched", sha(PARSER) == parser_before)
            print(f"RESULT {'FAIL' if FAILS else 'PASS'} (seed): "
                  f"{len(FAILS)} failure(s), {CHECKS} checks"
                  + (" - expected" if FAILS else " - UNEXPECTED"))
            return 1 if FAILS else 0

        check("HEIMBIN-AUDIT.md present", HEIMBIN.is_file())
        if HEIMBIN.is_file():
            a_text = HEIMBIN.read_text(errors="replace")
            for tok in ("BINARY-LITERAL-TEMPLATE", "--- Entry #%d ---",
                        "Partition Block Count: %d", "Partition Name: %s",
                        "Partition Block Size/Offset: %d",
                        "--- PIT Header ---", "0x14626", "0x146f2", "0x14743"):
                # PITPARSE4 label lives in this file, not HEIMBIN; skip it here.
                if tok == "BINARY-LITERAL-TEMPLATE":
                    continue
                check(f"HEIMBIN audit token {tok!r}", tok in a_text)
            check("harness label BINARY-LITERAL-TEMPLATE", "BINARY-LITERAL-TEMPLATE" in __doc__)

        decoy_absent = {"A": (65536, 131072), "B": (111, 65536, 131072)}
        for tag in ("A", "B"):
            path = FIX / f"{tag}.txt"
            path.write_bytes(fixtures[tag])
            r = run_parser(path)
            print(f"{tag} expected rc0 parsed_int={BOOT_STD} | "
                  f"actual rc={r.returncode} stdout={r.stdout.strip()!r}")
            found_case(tag, r, BOOT_STD)
            for decoy in decoy_absent[tag]:
                check(f"{tag}: decoy count {decoy} absent",
                      str(decoy) not in r.stdout)
            check(f"{tag}: Size/Offset {SIZE_OFFSET} absent",
                  str(SIZE_OFFSET) not in r.stdout)

        check("parser file untouched", sha(PARSER) == parser_before)
        print(f"RESULT {'PASS' if not FAILS else 'FAIL'}: "
              f"{len(FAILS)} failure(s), {CHECKS} checks")
        return 0 if not FAILS else 1
    finally:
        cleanup()


if __name__ == "__main__":
    sys.exit(main())
