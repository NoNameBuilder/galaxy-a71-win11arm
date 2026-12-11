#!/usr/bin/env python3
"""GUIDE18 harness (stdlib only).

Asserts BISECT-PROTOCOL.md Stage 1 upstream PIT format note tokens
(Entry boundary `--- Entry #`, `Partition Block Count:` before
`Partition Name:`, entry-aware parser, BOOT 32768 example labelled
synthetic not device value) against PITWEB-AUDIT.md and
scripts/pit-parse.py.

Usage: python3 scripts/test-guide18.py [--seed] [--doc PATH]
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
--seed: strip `Partition Block Count:` token in a
tmp/phase-guide18/ copy, verify copy -> FAIL rc1 expected,
production doc untouched, seed copy removed.
"""
import hashlib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-guide18"

DOC_TOKENS = [
    ("PITWEB-AUDIT.md", "PITWEB-AUDIT.md attribution"),
    ("--- Entry #", "Entry boundary --- Entry # token"),
    ("Partition Block Count:", "Partition Block Count: token"),
    ("Partition Name:", "Partition Name: token"),
    ("before `Partition Name:`", "Block Count before Name wording"),
    ("multi-entry", "multi-entry wording"),
    ("BOOT one entry among many", "BOOT one entry among many wording"),
    ("entry-aware", "parser entry-aware wording"),
    ("BOOT raw_token=32768 parsed_int=32768", "example BOOT 32768 output token"),
    ("PITWEB synthetic, not device value", "example synthetic not-device label"),
]

SOURCE_TOKENS = [
    ("PITWEB-AUDIT.md", "Interface::PrintPit", "PITWEB Interface::PrintPit"),
    ("PITWEB-AUDIT.md", "--- Entry #%d ---", "PITWEB entry boundary format"),
    ("PITWEB-AUDIT.md", "Partition Block Count:", "PITWEB Partition Block Count:"),
    ("PITWEB-AUDIT.md", "32768", "PITWEB BOOT 32768 synthetic value"),
    ("scripts/pit-parse.py", "entry\\s*#\\d+", "parser ENTRY_RE entry-aware pattern"),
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
        token = "Partition Block Count:"
        if token not in text:
            print(f"FAIL seed token {token} not in doc")
            return 1
        before = hashlib.sha256(text.encode()).hexdigest()
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "doc-seed.md"
        seeded = text.replace(token, "Partition Block Count STRIPPED")
        seed_path.write_text(seeded)
        print(f"SEED stripped Block-Count token `{token}` -> STRIPPED "
              f"(all occurrences) in {seed_path.relative_to(ROOT)}")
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
