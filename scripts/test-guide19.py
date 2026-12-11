#!/usr/bin/env python3
"""TEST-GUIDE.md pit-step tokens vs BISECT-PROTOCOL Stage 1 / GUIDE18.

Stdlib only. Asserts tokens actually present in TEST-GUIDE.md:
print-pit command, pit-parse reference, size-gate STOP wording.
Cross-checks source parser command + upstream shape in
BISECT-PROTOCOL.md / PHONE-READY.md (not asserted in TEST-GUIDE).
--seed: flip gate token (<= BOOT ... STOP) in tmp/phase-guide19/ copy
-> FAIL rc1. Scratch self-cleaned. Exit 0 PASS, 1 FAIL.
"""
import argparse, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GUIDE = ROOT / "TEST-GUIDE.md"
PROTOCOL = ROOT / "BISECT-PROTOCOL.md"
PHONE = ROOT / "PHONE-READY.md"
PITPARSE3 = ROOT / "PITPARSE3-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-guide19"

PRINT_PIT = "heimdall print-pit > tmp/phase-flash-pit.txt"
PARSER_REF = "pit-parse"  # TEST-GUIDE L634: Stage 1 pit-parse compare
PARSER_CMD = "python3 scripts/pit-parse.py tmp/phase-flash-pit.txt"  # protocol/PHONE-READY
GATE_GUIDE = "≤ BOOT size else STOP — do not flash"
GATE_PROTO = "img size must be ≤ BOOT size else STOP — do not flash"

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
    check("TEST-GUIDE print-pit command token", PRINT_PIT in text,
          f"count={text.count(PRINT_PIT)}")
    check("TEST-GUIDE pit-parse reference token", PARSER_REF in text,
          f"count={text.count(PARSER_REF)}")
    check("TEST-GUIDE size-gate token (STOP -- do not flash)", GATE_GUIDE in text,
          f"count={text.count(GATE_GUIDE)}")
    check("TEST-GUIDE BOOT size UNKNOWN (no real print-pit sample)",
          "BOOT" in text and "partition size UNKNOWN (no real print-pit sample)" in text.replace("\n", " ") or
          "partition size UNKNOWN" in text)
    proto = read("BISECT-PROTOCOL.md")
    check("source BISECT-PROTOCOL.md present", bool(proto))
    check("source parser command in protocol", PARSER_CMD in proto)
    check("source protocol gate wording", GATE_PROTO in proto.replace("\n", " ") or GATE_GUIDE in proto)
    check("source protocol Block Count before Name (GUIDE18)",
          "Partition Block Count:" in proto and "Partition Name:" in proto
          and proto.find("Partition Block Count:") < proto.find("Partition Name:"))
    check("source protocol Entry boundary token", "--- Entry #N ---" in proto)
    check("source protocol entry-aware wording", "entry-aware" in proto)
    phone = read("PHONE-READY.md")
    check("source PHONE-READY print-pit command", PRINT_PIT in phone)
    check("source PHONE-READY parser command", PARSER_CMD in phone)
    check("source PITPARSE3-AUDIT 5/5 token", "5/5 PASS" in read("PITPARSE3-AUDIT.md"))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    check("TEST-GUIDE.md present", GUIDE.is_file())
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-TEST-GUIDE.md"
        text = GUIDE.read_text(errors="replace")
        if GATE_GUIDE not in text:
            check("seed precondition guide gate token present", False)
            seeded = text
        else:
            seeded = text.replace(GATE_GUIDE, "> BOOT size else GO — flash")
            print(f"SEED flipped gate token in tmp copy n={text.count(GATE_GUIDE)}")
        seed_path.write_text(seeded)
        try:
            verify(seed_path)  # must FAIL on gate assert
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
