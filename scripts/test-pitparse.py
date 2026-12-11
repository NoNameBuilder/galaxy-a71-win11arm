#!/usr/bin/env python3
"""Harness for scripts/pit-parse.py (host-only, stdlib, subprocess).

Default: writes SYNTHETIC fixtures (invented sizes; partition names
BOOT/RECOVERY/SYSTEM/USERDATA from PIT-AUDIT.md) + negative copy of the
failed-connection log into tmp/phase-pitparse/, runs the parser as a
subprocess on each, asserts rc/tokens, then removes tmp/phase-pitparse/.
Must PASS post-cleanup (scratch absent before run is fine).

--seed: renames exact `Name: BOOT` to `Name: BOOT_0` in the synthetic
copy (excluded token) -> parser rc2 -> BOOT-found assert FAILs -> exit 1
(expected). Parser + live dump hashes asserted unchanged.

Exit: 0 PASS, 1 FAIL, 2 BLOCKED (parser missing).
"""
import argparse
import hashlib
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PARSER = ROOT / "scripts" / "pit-parse.py"
AUDIT = ROOT / "PITPARSE-AUDIT.md"
LIVE = ROOT / "tmp" / "phase-flash-pit.txt"
SCRATCH = ROOT / "tmp" / "phase-pitparse"
FIX = SCRATCH / "fixtures"

MULTI = """\
# SYNTHETIC fixture (invented sizes, NOT device PIT) - names from PIT-AUDIT.md
Heimdall v2.2.2
PIT information:
Entry count: 4
Entry #0
Name: BOOTLOADER
Block Size: 512
Block Count: 99999999
Entry #1
Name: BOOT_0
Block Size: 512
Block Count: 88888888
Entry #2
Name: BOOT
Block Size: 512
Block Count: 32768
Entry #3
Name: RECOVERY
Block Size: 512
Block Count: 32768
Entry #4
Name: SYSTEM
Block Size: 512
Block Count: 8388608
Entry #5
Name: USERDATA
Block Size: 512
Block Count: 209715200
"""
SINGLE = "BOOT 16777216\nRECOVERY 32768\n"
LOWER = "boot 32,768 bytes\n"
NEGATIVE_EMBEDDED = """\
Heimdall v2.2.2

Copyright (c) 2010-2017 Benjamin Dobell, Glass Echidna https://glassechidna.com.au
Copyright (c) 2021-2024 Henrik Grimler
This software is provided free of charge. Copying and redistribution is encouraged.

Initialising connection...
Detecting device...
Claiming interface...
Initialising protocol...
ERROR: Protocol initialisation failed!

Releasing device interface...

"""
BINARY_JUNK = b"\xff\xfe\x00garbage\x80\nName: BOOT\nBlock Count: 32768\n\xff\x00tail"

FAILS = []
CHECKS = 0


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
    r = subprocess.run([sys.executable, str(PARSER), str(path)],
                       capture_output=True, text=True, errors="replace",
                       timeout=30, cwd=str(ROOT))
    print(f"$ pit-parse.py {path} -> rc={r.returncode}")
    if r.stdout.strip():
        print(r.stdout.rstrip())
    if r.stderr.strip():
        print(f"[stderr] {r.stderr.rstrip()}")
    return r


def setup(multi_text):
    FIX.mkdir(parents=True, exist_ok=True)
    (FIX / "synthetic-multi.txt").write_text(multi_text)
    (FIX / "synthetic-single.txt").write_text(SINGLE)
    (FIX / "synthetic-lower.txt").write_text(LOWER)
    (FIX / "binary-junk.bin").write_bytes(BINARY_JUNK)
    if LIVE.is_file():
        (FIX / "negative-failed.log").write_bytes(LIVE.read_bytes())
        print(f"negative fixture: copy of {LIVE} sha256={sha(LIVE)}")
    else:
        (FIX / "negative-failed.log").write_text(NEGATIVE_EMBEDDED)
        print("negative fixture: embedded failed-log text (live absent)")
    print(f"fixtures in {FIX} (SYNTHETIC sizes invented, NOT device PIT)")


def cleanup():
    if SCRATCH.is_dir():
        shutil.rmtree(SCRATCH, ignore_errors=True)
    print(f"cleaned {SCRATCH} exists={SCRATCH.exists()}")


def found_asserts(tag, r, raw, val, line):
    out = r.stdout + r.stderr
    check(f"{tag}: rc0", r.returncode == 0, f"rc={r.returncode}")
    check(f"{tag}: raw_token={raw}", f"raw_token={raw}" in out)
    check(f"{tag}: parsed_int={val}", f"parsed_int={val}" in out)
    check(f"{tag}: verbatim line {line!r}", line in out)
    check(f"{tag}: no traceback", "Traceback" not in out)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--seed", action="store_true",
                    help="rename BOOT->BOOT_0 in synthetic copy; must FAIL rc1")
    args = ap.parse_args()
    if not PARSER.is_file():
        print(f"BLOCKED: parser missing {PARSER}", file=sys.stderr)
        return 2
    if ROOT.resolve() not in SCRATCH.resolve().parents:
        print(f"BLOCKED: scratch escapes project: {SCRATCH}", file=sys.stderr)
        return 2
    parser_before, live_before = sha(PARSER), sha(LIVE)
    multi = MULTI
    if args.seed:
        multi = MULTI.replace("Name: BOOT\n", "Name: BOOT_0\n")
    try:
        setup(multi)
        if args.seed:
            check("seed: BOOT->BOOT_0 applied to tmp copy", multi != MULTI)
            r = run_parser(FIX / "synthetic-multi.txt")
            check("seed: parser finds BOOT (expected FAIL)", r.returncode == 0,
                  f"rc={r.returncode} (BOOT_0 correctly excluded)")
            check("seed: parser file untouched", sha(PARSER) == parser_before)
            check("seed: live dump untouched", sha(LIVE) == live_before)
            print(f"RESULT {'FAIL' if FAILS else 'PASS'} (seed): "
                  f"{len(FAILS)} failure(s), {CHECKS} checks"
                  + (" - expected" if FAILS else " - UNEXPECTED"))
            return 1 if FAILS else 0

        check("PITPARSE-AUDIT.md present", AUDIT.is_file())
        if AUDIT.is_file():
            a = AUDIT.read_text(errors="replace")
            for tok in ("UNKNOWN", "SYNTHETIC", "BOOT-SIZE-NOT-FOUND",
                        "tmp/phase-flash-pit.txt", "BOOT_0", "standalone"):
                check(f"audit token {tok!r}", tok in a)

        r = run_parser(FIX / "synthetic-multi.txt")
        found_asserts("synthetic-multi (exact Name field)", r,
                      "32768", 32768, "Name: BOOT")
        check("synthetic-multi: decoy BOOTLOADER size absent",
              "99999999" not in r.stdout)
        check("synthetic-multi: decoy BOOT_0 size absent",
              "88888888" not in r.stdout)
        check("synthetic-multi: size_line verbatim",
              "Block Count: 32768" in r.stdout)

        found_asserts("synthetic-single (standalone token)", 
                      run_parser(FIX / "synthetic-single.txt"),
                      "16777216", 16777216, "BOOT 16777216")
        found_asserts("synthetic-lower (comma int)", 
                      run_parser(FIX / "synthetic-lower.txt"),
                      "32,768", 32768, "boot 32,768 bytes")
        found_asserts("binary-junk", run_parser(FIX / "binary-junk.bin"),
                      "32768", 32768, "Name: BOOT")

        r = run_parser(FIX / "negative-failed.log")
        check("negative: rc2", r.returncode == 2, f"rc={r.returncode}")
        check("negative: BOOT-SIZE-NOT-FOUND token",
              "BOOT-SIZE-NOT-FOUND" in r.stdout + r.stderr)
        check("negative: no traceback", "Traceback" not in r.stderr)

        if LIVE.is_file():
            r = run_parser(LIVE)
            check("live dump: rc2", r.returncode == 2, f"rc={r.returncode}")
            check("live dump: BOOT-SIZE-NOT-FOUND",
                  "BOOT-SIZE-NOT-FOUND" in r.stdout + r.stderr)
            check("live dump: copy is byte-identical to fixture copy",
                  (FIX / "negative-failed.log").read_bytes()
                  == LIVE.read_bytes())

        r = run_parser(FIX / "does-not-exist.txt")
        check("missing file: rc2 + token, no traceback",
              r.returncode == 2 and "BOOT-SIZE-NOT-FOUND" in r.stdout + r.stderr
              and "Traceback" not in r.stderr)

        print(f"RESULT {'PASS' if not FAILS else 'FAIL'}: "
              f"{len(FAILS)} failure(s), {CHECKS} checks")
        return 0 if not FAILS else 1
    finally:
        cleanup()


if __name__ == "__main__":
    sys.exit(main())
