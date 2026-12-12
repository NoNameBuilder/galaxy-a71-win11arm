#!/usr/bin/env python3
"""HEIM22 harness (host-only, stdlib): audit-token asserts for
HEIM22-AUDIT.md. Tokens: verdict UNREACHABLE-2.2.2, master template
`Partition Block Count:`.
--seed flips verdict token in a tmp copy of the audit (expected FAIL rc1).
Scratch: tmp/phase-heim22/, self-cleaned every exit.
"""
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRATCH = ROOT / "tmp" / "phase-heim22"
AUDIT = ROOT / "HEIM22-AUDIT.md"
PARSER = ROOT / "scripts" / "pit-parse.py"

TOKENS = (
    "UNREACHABLE-2.2.2",
    "Partition Block Count:",
    "Partition Block Count: %d",
    "Partition Name: %s",
    "--- Entry #%d ---",
    "Interface::PrintPit",
    "https://github.com/Benjamin-Dobell/Heimdall/tags",
    "https://github.com/Benjamin-Dobell/Heimdall/releases",
    "https://raw.githubusercontent.com/Benjamin-Dobell/Heimdall/2.2.2/heimdall/source/Interface.cpp",
    "https://raw.githubusercontent.com/Benjamin-Dobell/Heimdall/release/v2.2.2/heimdall/source/Interface.cpp",
    "https://raw.githubusercontent.com/Benjamin-Dobell/Heimdall/v2.2.2/heimdall/source/Interface.cpp",
    "https://github.com/Benjamin-Dobell/Heimdall/commits/master/heimdall/source/Interface.cpp",
    "v1.4.2",
    "v1.1.1",
    "There aren’t any releases here",
    "Bumped version to 1.4.2",
    "May 11, 2017",
    "404",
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
            flipped = text.replace("UNREACHABLE-2.2.2", "FORMAT-SAME")
            check(flipped != text, "seed flipped verdict token")
            audit_path = SCRATCH / "HEIM22-AUDIT-seed.md"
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
