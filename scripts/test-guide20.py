#!/usr/bin/env python3
"""TEST-GUIDE.md pit step exact pit-parse command tokens.

Stdlib only. Asserts exact parser command (verbatim from
BISECT-PROTOCOL.md Stage 1) + substrings in TEST-GUIDE.md, entry-aware
wording, and source tokens in protocol / scripts/pit-parse.py usage.
--seed: strip parser-command token in tmp/phase-guide20/ copy -> FAIL rc1.
Scratch self-cleaned. Exit 0 PASS, 1 FAIL.
"""
import argparse, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GUIDE = ROOT / "TEST-GUIDE.md"
PROTOCOL = ROOT / "BISECT-PROTOCOL.md"
PARSER = ROOT / "scripts" / "pit-parse.py"
SCRATCH = ROOT / "tmp" / "phase-guide20"

PARSER_CMD = "python3 scripts/pit-parse.py tmp/phase-flash-pit.txt"

CHECKS = 0
FAILS = []

def check(name, ok, detail=""):
    global CHECKS
    CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(name)
    return ok

def read(rel):
    p = ROOT / rel
    return p.read_text(errors="replace") if p.is_file() else ""

def verify(guide_path):
    text = guide_path.read_text(errors="replace") if guide_path.is_file() else ""
    check("TEST-GUIDE exact parser command", PARSER_CMD in text,
          f"count={text.count(PARSER_CMD)}")
    check("TEST-GUIDE pit-parse.py token", "pit-parse.py" in text,
          f"count={text.count('pit-parse.py')}")
    check("TEST-GUIDE parser command substrings",
          "python3 scripts/pit-parse.py" in text
          and "scripts/pit-parse.py tmp/phase-flash-pit.txt" in text
          and "tmp/phase-flash-pit.txt" in text)
    check("TEST-GUIDE entry-aware wording",
          "entry-aware" in text and "BOOT one entry among many" in text)
    check("TEST-GUIDE gate token", "≤ BOOT size else STOP — do not flash" in text)
    proto = read("BISECT-PROTOCOL.md")
    check("source BISECT-PROTOCOL.md present", bool(proto))
    check("source protocol exact parser command", PARSER_CMD in proto)
    check("source protocol entry-aware wording", "entry-aware" in proto)
    parser = read("scripts/pit-parse.py")
    check("source pit-parse.py argv usage form",
          "usage: pit-parse.py <print-pit.txt>" in parser)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    check("TEST-GUIDE.md present", GUIDE.is_file())
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-TEST-GUIDE.md"
        text = GUIDE.read_text(errors="replace")
        if PARSER_CMD not in text:
            check("seed precondition guide parser command present", False)
            seeded = text
        else:
            seeded = text.replace(PARSER_CMD, "python3 scripts/pit-parse.py STRIPPED")
            print(f"SEED stripped parser-command token in tmp copy n={text.count(PARSER_CMD)}")
        seed_path.write_text(seeded)
        try:
            verify(seed_path)  # must FAIL on exact-command asserts
        finally:
            seed_path.unlink(missing_ok=True)
            try:
                SCRATCH.rmdir()
            except OSError:
                pass
        print(f"RESULT {'PASS' if not FAILS else 'FAIL'} {CHECKS-len(FAILS)}/{CHECKS} seed rc1 expected={bool(FAILS)}")
        return 1 if FAILS else 0
    verify(GUIDE)
    print(f"RESULT {'PASS' if not FAILS else 'FAIL'} {CHECKS-len(FAILS)}/{CHECKS}")
    return 0 if not FAILS else 1

if __name__ == "__main__":
    sys.exit(main())
