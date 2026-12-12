#!/usr/bin/env python3
"""GUIDE10 harness (stdlib only).

Asserts BISECT-PROTOCOL.md Stage 1 pit-parse wiring tokens
(exact parse cmd, BOOT-SIZE-NOT-FOUND fallback + no-abort wording,
chosen-img size compare + STOP gate) against PITPARSE-AUDIT.md
and scripts/pit-parse.py.

Usage: python3 scripts/test-guide10.py [--seed] [--doc PATH]
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
--seed: strip the exact parse cmd in a tmp/phase-guide10/ copy,
verify copy -> FAIL rc1 expected, production doc untouched,
seed copy removed.
"""
import hashlib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-guide10"

PARSE_CMD = "python3 scripts/pit-parse.py tmp/phase-flash-pit.txt"

DOC_TOKENS = [
    (PARSE_CMD, "exact pit-parse.py cmd"),
    ("heimdall print-pit > tmp/phase-flash-pit.txt", "print-pit capture cmd"),
    ("record the parser output line", "record parser output line"),
    ("BOOT raw_token=... parsed_int=...", "parser success output shape"),
    ("BOOT-SIZE-NOT-FOUND", "BOOT-SIZE-NOT-FOUND token"),
    ("exit 2", "parser exit 2 note"),
    ("record the raw `tmp/phase-flash-pit.txt` file and eyeball the BOOT",
     "fallback record raw + eyeball"),
    ("size line from it for the report", "fallback eyeball size line"),
    ("parser is format-tolerant", "format-tolerant wording"),
    ("print-pit format UNKNOWN", "real format UNKNOWN wording"),
    ("no abort", "fallback no-abort wording"),
    ("chosen img size from the Artifacts table", "chosen-img size source"),
    ("1517568 B", "bisect img size 1517568"),
    ("1488896 B", "pristine img size 1488896"),
    ("1542144 B", "seclog img size 1542144"),
    ("1564672 B", "boot11/memmaprev img size 1564672"),
    ("img size must be ≤ BOOT size else STOP", "img<=BOOT STOP gate"),
    ("Stage 1", "Stage 1 heading"),
]

SOURCE_TOKENS = [
    ("PITPARSE-AUDIT.md", "BOOT-SIZE-NOT-FOUND", "PITPARSE NOT-FOUND token"),
    ("PITPARSE-AUDIT.md", "format UNKNOWN", "PITPARSE format UNKNOWN"),
    ("PITPARSE-AUDIT.md", "Exact name-field match", "PITPARSE exact BOOT token rule"),
    ("scripts/pit-parse.py", "usage: pit-parse.py <print-pit.txt>",
     "pit-parse.py usage arg form"),
    ("scripts/pit-parse.py", "BOOT-SIZE-NOT-FOUND", "pit-parse.py NOT-FOUND"),
]

fails = []
passes = 0


def check(cond, label):
    global passes
    if cond:
        passes += 1
        print(f"PASS {label}")
    else:
        fails.append(label)
        print(f"FAIL {label}")


def read_rel(rel):
    p = ROOT / rel
    return p.read_text(errors="replace") if p.exists() else None


def verify_doc(text, prefix=""):
    norm = re.sub(r"\s+", " ", text)
    for token, label in DOC_TOKENS:
        check(token in text or token in norm, f"{prefix}doc token: {label}")
    for rel, token, label in SOURCE_TOKENS:
        src = read_rel(rel)
        check(src is not None and token in src, f"{prefix}source: {label} ({rel})")


def main():
    args = sys.argv[1:]
    seed = "--seed" in args
    doc_path = ROOT / "BISECT-PROTOCOL.md"
    if "--doc" in args:
        doc_path = pathlib.Path(args[args.index("--doc") + 1])
        if not doc_path.is_absolute():
            doc_path = (ROOT / doc_path).resolve()
    if not doc_path.exists():
        print(f"BLOCKED protocol doc absent: {doc_path}")
        return 2
    text = doc_path.read_text(errors="replace")

    if seed:
        if PARSE_CMD not in text:
            print(f"FAIL seed parse cmd not in doc: {PARSE_CMD}")
            return 1
        before = hashlib.sha256(text.encode()).hexdigest()
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "doc-seed.md"
        seeded = text.replace(PARSE_CMD, "python3 scripts/pit-parse.py STRIPPED")
        seed_path.write_text(seeded)
        print(f"SEED stripped parse cmd -> STRIPPED (all occurrences) "
              f"in {seed_path.relative_to(ROOT)}")
        verify_doc(seeded, prefix="seed:")
        prod = ROOT / "BISECT-PROTOCOL.md"
        now = hashlib.sha256(
            prod.read_text(errors="replace").encode()).hexdigest() if prod.exists() else None
        check(now == before, "seed: production doc untouched")
        try:
            seed_path.unlink()
            if not any(SCRATCH.iterdir()):
                SCRATCH.rmdir()
        except OSError:
            pass
        print(f"RESULT seed passes={passes} fails={len(fails)}")
        return 1 if fails else 0

    verify_doc(text)
    print(f"RESULT passes={passes} fails={len(fails)}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
