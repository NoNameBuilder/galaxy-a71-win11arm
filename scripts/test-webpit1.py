#!/usr/bin/env python3
"""WEBPIT1 harness (host-only, stdlib, static text asserts).

Asserts WEBPIT1-AUDIT.md tokens: 1564672 threshold, 1533952 boot10,
verdict token NO-EVIDENCE, exact-device BOOT Block Count token 16384,
verbatim S2 print-pit tokens, SM-A716S/SM-A716B mismatch tokens,
BOOT-SIZE-NOT-FOUND contract, section-3 command literals.
Scratch: tmp/phase-webpit1/ (own subdir, self-cleans every exit).
--seed: copies audit to scratch, flips NO-EVIDENCE -> EVIDENCE-FOUND
in the copy -> token asserts FAIL -> harness exit 1 (expected).
Exit: 0 PASS, 1 FAIL, 2 BLOCKED (audit missing / scratch escapes).
No heimdall execution, no device ops.
"""
import argparse
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WEBPIT1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-webpit1"

TOKENS = [
    "1564672",
    "1533952",
    "NO-EVIDENCE",
    "16384",
    "103435",
    "SM-A715F",
    "SM-A716S",
    "SM-A716B",
    "Partition Block Count: 10240",
    "Partition Block Size/Offset: 14336",
    "BOOT-SIZE-NOT-FOUND",
    "parsed_int",
    "heimdall print-pit > tmp/phase-flash-pit.txt",
    "python3 scripts/pit-parse.py tmp/phase-flash-pit.txt",
    "PIT-BOOT-OVERSIZE",
    "A71_EUR_OPEN.pit",
]

VERDICT = "NO-EVIDENCE"
SEED_FLIP = "EVIDENCE-FOUND"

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
                    help="flip NO-EVIDENCE in tmp copy; asserts must FAIL rc1")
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
            copy = SCRATCH / "WEBPIT1-AUDIT-seed.md"
            seeded = prod_before.decode(errors="replace").replace(VERDICT, SEED_FLIP)
            copy.write_text(seeded)
            check("seed: flip applied in tmp copy",
                  SEED_FLIP in seeded and VERDICT not in seeded)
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
        check("audit: verdict token NO-EVIDENCE present", VERDICT in text)
        check("audit: exact-device count token 16384 present", "16384" in text)
        check("audit: production audit untouched", AUDIT.read_bytes() == prod_before)
        print(f"RESULT {'PASS' if not FAILS else 'FAIL'}: "
              f"{len(FAILS)} failure(s), {CHECKS} checks")
        return 0 if not FAILS else 1
    finally:
        cleanup()


if __name__ == "__main__":
    sys.exit(main())
