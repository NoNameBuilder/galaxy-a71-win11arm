#!/usr/bin/env python3
"""PITGATE1 harness (host-only, stdlib, static text asserts).

Asserts PITGATE1-AUDIT.md tokens: 1564672, 1533952, 1517568,
BOOT-SIZE-NOT-FOUND exit 2, PIT-BOOT-OVERSIZE, G2-NOT-LANDED,
parsed_int arithmetic, print-pit + pit-parse command literals.
Scratch: tmp/phase-pitgate1/ (own subdir, self-cleans every exit).
--seed: copies audit to scratch, flips 1564672 -> 1564673 in the
copy -> token asserts FAIL -> harness exit 1 (expected).
Exit: 0 PASS, 1 FAIL, 2 BLOCKED (audit missing / scratch escapes).
No heimdall execution, no device ops.
"""
import argparse
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "PITGATE1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-pitgate1"

TOKENS = [
    "1564672",
    "1533952",
    "1517568",
    "1488896",
    "1542144",
    "BOOT-SIZE-NOT-FOUND",
    "exit 2",
    "PIT-BOOT-OVERSIZE",
    "G2-NOT-LANDED",
    "parsed_int",
    "BOOT_bytes = parsed_int × F",
    "heimdall print-pit > tmp/phase-flash-pit.txt",
    "python3 scripts/pit-parse.py tmp/phase-flash-pit.txt",
    "heimdall flash --BOOT out/Mu-a71-boot-bisect.img",
    "heimdall flash --BOOT out/Mu-a71-boot12-fd12.img",
    "BOOT upload successful",
    "no reboot command",
    "do not flash on an unstated conversion",
]

FAILS = []
CHECKS = 0


def check(name, ok, detail=""):
    global CHECKS
    CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(name)
    return ok


def cleanup():
    if SCRATCH.is_dir():
        shutil.rmtree(SCRATCH, ignore_errors=True)
    print(f"cleaned {SCRATCH} exists={SCRATCH.exists()}")


def verify(text, label):
    for tok in TOKENS:
        check(f"{label}: token present: {tok!r}", tok in text)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--seed", action="store_true",
                    help="flip 1564672 in tmp copy; asserts must FAIL rc1")
    args = ap.parse_args()
    if not AUDIT.is_file():
        print(f"BLOCKED: audit missing {AUDIT}", file=sys.stderr)
        return 2
    if ROOT.resolve() not in SCRATCH.resolve().parents:
        print(f"BLOCKED: scratch escapes project: {SCRATCH}", file=sys.stderr)
        return 2
    prod_before = AUDIT.read_bytes()
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if args.seed:
            copy = SCRATCH / "PITGATE1-AUDIT-seed.md"
            seeded = prod_before.decode(errors="replace").replace("1564672", "1564673")
            copy.write_text(seeded)
            check("seed: flip applied in tmp copy", "1564673" in seeded and "1564672" not in seeded)
            verify(copy.read_text(errors="replace"), "seed")
            check("seed: production audit untouched", AUDIT.read_bytes() == prod_before)
            print(f"RESULT {'FAIL' if FAILS else 'PASS'} (seed): "
                  f"{len(FAILS)} failure(s), {CHECKS} checks"
                  + (" - expected" if FAILS else " - UNEXPECTED"))
            return 1 if FAILS else 0

        text = AUDIT.read_text(errors="replace")
        verify(text, "audit")
        check("audit: 1564672 token count >= 3", text.count("1564672") >= 3,
              f"count={text.count('1564672')}")
        check("audit: 1533952 token present", "1533952" in text)
        check("audit: exit-2 token present", "exit 2" in text and "BOOT-SIZE-NOT-FOUND" in text)
        check("audit: production audit untouched", AUDIT.read_bytes() == prod_before)
        print(f"RESULT {'PASS' if not FAILS else 'FAIL'}: "
              f"{len(FAILS)} failure(s), {CHECKS} checks")
        return 0 if not FAILS else 1
    finally:
        cleanup()


if __name__ == "__main__":
    sys.exit(main())
