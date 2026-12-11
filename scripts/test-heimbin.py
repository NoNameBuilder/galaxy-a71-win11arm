#!/usr/bin/env python3
"""HEIMBIN harness (host-only, stdlib): audit-token asserts for
HEIMBIN-AUDIT.md. Tokens: binary sha256 prefix f343252891dd, verdict
MATCHES-MASTER. --seed flips sha prefix in a tmp copy (expected FAIL rc1).
Scratch: tmp/phase-heimbin/, self-cleaned every exit.
"""
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRATCH = ROOT / "tmp" / "phase-heimbin"
AUDIT = ROOT / "HEIMBIN-AUDIT.md"
PARSER = ROOT / "scripts" / "pit-parse.py"
SHA_PREFIX = "f343252891dd"

TOKENS = (
    SHA_PREFIX,
    "f343252891dd34e0d22591d60aa111815d30b007b13ca80a8602e6f823cd0699",
    "108736",
    "MATCHES-MASTER",
    "--- Entry #%d ---",
    "Partition Block Count: %d",
    "Partition Name: %s",
    "Partition Block Size/Offset: %d",
    "File Offset (Obsolete): %d",
    "File Size (Obsolete): %d",
    "83698",
    "83779",
    "83494",
    "92272",
    "--- PIT Header ---",
    "Unknown string: %s",
    "CPU/bootloader tag: %s",
    "Logic unit count: %d",
    "UNREACHABLE-2.2.2",
    "/usr/bin/heimdall",
)

checks = failures = 0


def check(ok, label):
    global checks, failures
    checks += 1
    if not ok:
        failures += 1
    print(f"{'PASS' if ok else 'FAIL'} {label}")


def main():
    seed = "--seed" in sys.argv[1:]
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        audit_path = AUDIT
        if seed:
            text = AUDIT.read_text(errors="replace")
            flipped = text.replace(SHA_PREFIX, "f343252891de")
            check(flipped != text, "seed flipped sha prefix token")
            audit_path = SCRATCH / "HEIMBIN-AUDIT-seed.md"
            audit_path.write_text(flipped)
        text = (audit_path.read_text(errors="replace")
                if audit_path.exists() else "")
        for tok in TOKENS:
            check(tok in text, f"audit token {tok!r}")
        parser = (PARSER.read_text(errors="replace")
                  if PARSER.exists() else "")
        check(r"[\s\-]*entry" in parser, "parser dashed ENTRY_RE token")
        check("obsolete" in parser, "parser obsolete-guard token")
        print(f"RESULT {'PASS' if failures == 0 else 'FAIL'}: "
              f"{failures} failure(s), {checks} checks"
              + (" (seed expected FAIL)" if seed else ""))
        return 0 if failures == 0 else 1
    finally:
        if SCRATCH.exists():
            shutil.rmtree(SCRATCH)
        print(f"cleaned {SCRATCH} exists={SCRATCH.exists()}")


if __name__ == "__main__":
    sys.exit(main())
