#!/usr/bin/env python3
"""GUIDE25 harness (stdlib only).

Asserts BISECT-PROTOCOL.md Stage 1 GUIDE18 note local-binary PIT
confirmation tokens (HEIMBIN citation, `--- Entry #%d ---` boundary,
`/usr/bin/heimdall` v2.2.2, Block Count before Name) against
HEIMBIN-AUDIT.md.

Usage: python3 scripts/test-guide25.py [--seed] [--doc PATH]
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
--seed: strip HEIMBIN token in a tmp/phase-guide25/ copy, verify
copy -> FAIL rc1 expected, production doc untouched, copy removed.
"""
import hashlib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-guide25"

DOC_TOKENS = [
    ("HEIMBIN-AUDIT.md", "HEIMBIN token citation"),
    ("--- Entry #%d ---", "Entry-boundary --- Entry #%d --- token"),
    ("/usr/bin/heimdall", "local /usr/bin/heimdall token"),
    ("v2.2.2", "heimdall v2.2.2 token"),
    ("Partition Block Count: %d", "Partition Block Count: %d token"),
    ("Partition Name: %s", "Partition Name: %s token"),
    ("before `Partition Name: %s`", "Block Count before Name wording"),
]

SOURCE_TOKENS = [
    ("HEIMBIN-AUDIT.md", "f343252891dd", "HEIMBIN sha256 prefix"),
    ("HEIMBIN-AUDIT.md", "108736", "HEIMBIN binary size"),
    ("HEIMBIN-AUDIT.md", "MATCHES-MASTER", "HEIMBIN verdict MATCHES-MASTER"),
    ("HEIMBIN-AUDIT.md", "--- Entry #%d ---", "HEIMBIN Entry #%d literal"),
    ("HEIMBIN-AUDIT.md", "0x146f2", "HEIMBIN Block Count offset 0x146f2"),
    ("HEIMBIN-AUDIT.md", "0x14743", "HEIMBIN Name offset 0x14743"),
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
    # Entry-boundary alternative: `--- Entry #%d ---` OR boundary wording.
    check("--- Entry #%d ---" in text or "Entry #N ---` boundary" in text
          or "Entry-boundary" in text,
          f"{prefix}doc token: Entry #%d / Entry-boundary wording")
    # Block Count (%d) before Name (%s) on the HEIMBIN-appended line.
    line = next((ln for ln in text.splitlines() if "HEIMBIN-AUDIT.md" in ln), "")
    check("Partition Block Count: %d" in line
          and "Partition Name: %s" in line
          and line.index("Partition Block Count: %d") < line.index("Partition Name: %s"),
          f"{prefix}doc order: Block Count before Name on HEIMBIN line")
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
        token = "HEIMBIN-AUDIT.md"
        if token not in text:
            print(f"FAIL seed token {token} not in doc")
            return 1
        before = hashlib.sha256(text.encode()).hexdigest()
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "doc-seed.md"
        seeded = text.replace(token, "HEIMBIN-STRIPPED")
        seed_path.write_text(seeded)
        print(f"SEED stripped HEIMBIN token `{token}` -> STRIPPED "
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
