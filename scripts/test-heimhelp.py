#!/usr/bin/env python3
"""Harness for HEIMHELP-AUDIT.md (host-only, stdlib, subprocess).

Default: asserts audit + capture-log tokens (v2.2.2, print-pit token in
help capture record, verbatim help phrases, format-ABSENT and
parser-NOT-edited statements), then live re-runs help-only
`heimdall version` / `heimdall help` / `heimdall print-pit --help`
(`nice -n 10 timeout 30`) asserting rc0/tokens and no device-connection
strings. No device commands. Default creates no scratch.

--seed: copies the audit into tmp/phase-heimhelp/ scratch, flips
`v2.2.2` -> `v9.9.9-seed` in the copy, audit-token asserts FAIL ->
exit 1 (expected); production audit + parser hashes unchanged.
Seed scratch self-cleans on every exit.

Exit: 0 PASS, 1 FAIL, 2 BLOCKED (audit/heimdall missing).
"""
import argparse
import hashlib
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "HEIMHELP-AUDIT.md"
PARSER = ROOT / "scripts" / "pit-parse.py"
CAPTURE_LOG = ROOT / "logs" / "phase-heimhelp-capture.log"
SCRATCH = ROOT / "tmp" / "phase-heimhelp"

AUDIT_TOKENS = [
    "v2.2.2",
    "/usr/bin/heimdall",
    "print-pit",
    "Usage: heimdall <action> <action arguments>",
    "Prints the contents of a PIT file in a human readable format",
    "Unknown argument: --help",
    "Missing parameter for argument: --help",
    "No partition name/size/LBA field format stated",
    "Format stated?: ABSENT",
    "no rule proven wrong",
    "heimdall flash --BOOT out/Mu-a71-boot-bisect.img",
    "heimdall detect",
    "heimdall print-pit > tmp/phase-flash-pit.txt",
    "BOOT upload successful",
    "UNKNOWN",
    "Displays the version number of this binary.",
    "Displays this dialogue.",
    "close-pc-screen, detect, download-pit, flash, help, info, print-pit, version",
]
DEVICE_TOKENS = ["Initialising connection", "Detecting device",
                 "Claiming interface", "Initialising protocol"]
DESC = "Prints the contents of a PIT file in a human readable format"

FAILS = []
CHECKS = 0


def check(name, ok, detail=""):
    global CHECKS
    CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}"
          + (f" :: {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(name)
    return ok


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None


def audit_fails(text):
    return [t for t in AUDIT_TOKENS if t not in text]


def run_heimdall(*args):
    cmd = ["nice", "-n", "10", "timeout", "30", "heimdall", *args]
    r = subprocess.run(cmd, capture_output=True, text=True,
                       errors="replace", timeout=60, cwd=str(ROOT))
    print(f"$ {' '.join(cmd)} -> rc={r.returncode}")
    if r.stdout.strip():
        print(r.stdout.rstrip())
    if r.stderr.strip():
        print(f"[stderr] {r.stderr.rstrip()}")
    return r


def no_device(r):
    return all(t not in (r.stdout + r.stderr) for t in DEVICE_TOKENS)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--seed", action="store_true",
                    help="flip v2.2.2 in tmp audit copy; must FAIL rc1")
    args = ap.parse_args()
    if not AUDIT.is_file() or not PARSER.is_file():
        print(f"BLOCKED: audit/parser missing audit={AUDIT.is_file()} "
              f"parser={PARSER.is_file()}", file=sys.stderr)
        return 2
    if ROOT.resolve() not in SCRATCH.resolve().parents:
        print(f"BLOCKED: scratch escapes project: {SCRATCH}", file=sys.stderr)
        return 2
    audit_before, parser_before = sha(AUDIT), sha(PARSER)

    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        try:
            text = AUDIT.read_text(errors="replace")
            flipped = text.replace("v2.2.2", "v9.9.9-seed")
            copy = SCRATCH / "HEIMHELP-AUDIT-seed.md"
            copy.write_text(flipped)
            print(f"seed copy: {copy} (v2.2.2 -> v9.9.9-seed)")
            check("seed: version token flipped in tmp copy",
                  flipped != text and "v9.9.9-seed" in flipped
                  and "v2.2.2" not in flipped)
            fails = audit_fails(flipped)
            check("seed: audit token asserts FAIL on flipped copy (expected)",
                  len(fails) > 0, f"missing={fails}")
            print(f"seed missing tokens (expected): {fails}")
            check("seed: production audit untouched", sha(AUDIT) == audit_before)
            check("seed: parser untouched", sha(PARSER) == parser_before)
            print(f"RESULT {'FAIL' if fails else 'PASS'} (seed): "
                  f"{len(fails)} token failure(s), {CHECKS} checks"
                  + (" - expected" if fails else " - UNEXPECTED"))
            return 1 if fails else 0
        finally:
            if SCRATCH.is_dir():
                shutil.rmtree(SCRATCH, ignore_errors=True)
            print(f"cleaned {SCRATCH} exists={SCRATCH.exists()}")

    if shutil.which("heimdall") is None:
        print("BLOCKED: heimdall not found", file=sys.stderr)
        return 2

    a = AUDIT.read_text(errors="replace")
    check("HEIMHELP-AUDIT.md present", AUDIT.is_file())
    check("which heimdall == /usr/bin/heimdall",
          shutil.which("heimdall") == "/usr/bin/heimdall",
          f"which={shutil.which('heimdall')}")
    for tok in AUDIT_TOKENS:
        check(f"audit token {tok!r}", tok in a)
    check("audit: parser NOT edited stated (sha token)",
          "7d40fdb3fdbf4d4db5e28c12c8045a280b1a3b3f6ca9ccba086ea51eedc518f3" in a)

    check("capture log present", CAPTURE_LOG.is_file())
    if CAPTURE_LOG.is_file():
        c = CAPTURE_LOG.read_text(errors="replace")
        for tok in ("v2.2.2", "print-pit",
                    "Usage: heimdall <action> <action arguments>", DESC):
            check(f"capture-log token {tok!r}", tok in c)

    r = run_heimdall("version")
    check("live version: rc0", r.returncode == 0, f"rc={r.returncode}")
    check("live version: v2.2.2", r.stdout.strip() == "v2.2.2",
          f"stdout={r.stdout!r}")
    check("live version: no device tokens, stderr empty",
          no_device(r) and not r.stderr.strip())

    r = run_heimdall("help")
    out = r.stdout + r.stderr
    check("live help: rc0 + stderr empty",
          r.returncode == 0 and not r.stderr.strip(), f"rc={r.returncode}")
    check("live help: Usage token",
          "Usage: heimdall <action> <action arguments>" in out)
    check("live help: print-pit token + description",
          "Action: print-pit" in out and DESC in out)
    check("live help: detect + flash actions",
          "Action: detect" in out and "Action: flash" in out)
    check("live help: no device tokens", no_device(r))

    r = run_heimdall("print-pit", "--help")
    out = r.stdout + r.stderr
    check("live print-pit --help: rc0 + stderr empty",
          r.returncode == 0 and not r.stderr.strip(), f"rc={r.returncode}")
    check("live print-pit --help: Unknown argument token",
          "Unknown argument: --help" in out)
    check("live print-pit --help: description token", DESC in out)
    check("live print-pit --help: no device tokens", no_device(r))

    check("parser untouched during harness", sha(PARSER) == parser_before)
    check("audit untouched during harness", sha(AUDIT) == audit_before)
    print(f"RESULT {'PASS' if not FAILS else 'FAIL'}: "
          f"{len(FAILS)} failure(s), {CHECKS} checks")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
