#!/usr/bin/env python3
"""GUIDE17 harness (stdlib only).

Asserts BISECT-PROTOCOL.md Artifacts-table r08rev/r11rev/boot12 rows
added per SPECX-AUDIT.md §3 (A1/A2/A3): full sha256 + prefix + size
1564672 B + img paths, B1-split R08-only / R11-only branch-gate labels,
flash-gated-on-B1-photo / B1-photo-sequence wording (OUTCOME R22/R25),
4-column table format (5 pipes per row), against R08FD2-AUDIT.md /
R11FD2-AUDIT.md / ASSETS2-AUDIT.md and live out/ artifacts (sha+size).

Usage: python3 scripts/test-guide17.py [--seed] [--doc PATH]
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
--seed: strip r11rev sha prefix cacbb7ad -> 00000000 in a
tmp/phase-guide17/ copy, verify copy -> FAIL rc1 expected,
production doc untouched, seed copy removed.
"""
import hashlib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-guide17"

R08REV_SHA = "7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb"
R11REV_SHA = "cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b"
BOOT12_SHA = "81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5"
SIZE = 1564672

DOC_TOKENS = [
    (R08REV_SHA, "r08rev image full sha256"),
    ("7518706f", "r08rev sha256 prefix 7518706f"),
    ("out/Mu-a71-boot-r08rev.img", "r08rev image path"),
    ("B1-split R08-only", "r08rev B1-split R08-only label"),
    ("flash gated on B1 photo only", "r08rev gated-on-B1-photo wording"),
    (R11REV_SHA, "r11rev image full sha256"),
    ("cacbb7ad", "r11rev sha256 prefix cacbb7ad"),
    ("out/Mu-a71-boot-r11rev.img", "r11rev image path"),
    ("B1-split R11-only", "r11rev B1-split R11-only label"),
    ("flash gated on B1 photo sequence only", "r11rev gated-on-sequence wording"),
    ("not immediate next flash", "r11rev sequence-gated not-immediate wording"),
    (BOOT12_SHA, "boot12 image full sha256"),
    ("81fbd008", "boot12 sha256 prefix 81fbd008"),
    ("out/Mu-a71-boot12.img", "boot12 image path"),
    ("1564672 B", "r08rev/r11rev/boot12 size 1564672"),
    ("asset only, not a fix", "branch asset-only not-a-fix wording"),
]

SOURCE_TOKENS = [
    ("R08FD2-AUDIT.md", R08REV_SHA, "R08FD2 r08rev image sha"),
    ("R08FD2-AUDIT.md", "1564672", "R08FD2 r08rev size"),
    ("R11FD2-AUDIT.md", R11REV_SHA, "R11FD2 r11rev image sha"),
    ("R11FD2-AUDIT.md", "1564672", "R11FD2 r11rev size"),
    ("ASSETS2-AUDIT.md", R08REV_SHA, "ASSETS2 r08rev sha"),
    ("ASSETS2-AUDIT.md", R11REV_SHA, "ASSETS2 r11rev sha"),
    ("ASSETS2-AUDIT.md", BOOT12_SHA, "ASSETS2 boot12 sha"),
    ("SPECX-AUDIT.md", "7518706f", "SPECX r08rev prefix spec"),
    ("SPECX-AUDIT.md", "cacbb7ad", "SPECX r11rev prefix spec"),
    ("SPECX-AUDIT.md", "81fbd008", "SPECX boot12 prefix spec"),
]

ARTIFACTS = [
    ("out/Mu-a71-boot-r08rev.img", R08REV_SHA),
    ("out/Mu-a71-boot-r11rev.img", R11REV_SHA),
    ("out/Mu-a71-boot12.img", BOOT12_SHA),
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
    for rel, sha in ARTIFACTS:
        rows = [ln for ln in text.splitlines() if rel in ln and ln.strip().startswith("|")]
        check(len(rows) == 1, f"{prefix}one table row {rel} (n={len(rows)})")
        if rows:
            check(rows[0].count("|") == 5,
                  f"{prefix}4-col table row {rel} pipes=5 (n={rows[0].count('|')})")
            check(sha in rows[0], f"{prefix}row sha {rel}")
    for rel, sha in ARTIFACTS:
        fp = ROOT / rel
        if not fp.exists():
            check(False, f"{prefix}live artifact present {rel}")
            continue
        data = fp.read_bytes()
        check(len(data) == SIZE, f"{prefix}live size {rel} == {SIZE}")
        check(hashlib.sha256(data).hexdigest() == sha, f"{prefix}live sha {rel}")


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
        token = "cacbb7ad"
        if token not in text:
            print(f"FAIL seed token {token} not in doc")
            return 1
        before = hashlib.sha256(text.encode()).hexdigest()
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "doc-seed.md"
        seeded = text.replace(token, "00000000")
        seed_path.write_text(seeded)
        print(f"SEED stripped r11rev token {token} -> 00000000 (all occurrences) "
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
