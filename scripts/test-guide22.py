#!/usr/bin/env python3
"""GUIDE22 harness (stdlib only).

Asserts BISECT-PROTOCOL.md Artifacts-table r09rev pending-build row
(after r11rev, 2-B1c B1-split R09-only): img path, pending-build /
feed-blocked wording, flash gated on B1 photo sequence /
flash-gated-on-B1-photo-sequence (R08→R11→R09) wording per OUTCOME
R26, 4-column format (5 pipes), no invented size/sha token in row,
against OUTCOME-AUDIT.md R26 and R09FD3-AUDIT.md STOP snapshot.
No img hashing (asset absent).

Usage: python3 scripts/test-guide22.py [--seed] [--doc PATH]
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
--seed: strip r09rev token in a tmp/phase-guide22/ copy,
verify copy -> FAIL rc1 expected, production doc untouched,
seed copy removed.
"""
import hashlib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-guide22"

DOC_TOKENS = [
    ("out/Mu-a71-boot-r09rev.img", "r09rev image path"),
    ("r09rev", "r09rev token"),
    ("2-B1c", "r09rev 2-B1c stage label"),
    ("B1-split R09-only", "r09rev B1-split R09-only label"),
    ("pending-build", "r09rev pending-build wording"),
    ("feed-blocked", "r09rev feed-blocked wording"),
    ("STOP NEGATIVE", "r09rev R09FD3 STOP NEGATIVE wording"),
    ("flash gated on B1 photo sequence only", "r09rev gated-on-sequence wording"),
    ("flash-gated-on-B1-photo-sequence", "r09rev flash-gated-on-B1-photo-sequence wording"),
    ("R08→R11→R09", "r09rev sequence R08→R11→R09"),
    ("asset only, not a fix", "branch asset-only not-a-fix wording"),
    ("no size/sha claimed", "r09rev no invented size/sha wording"),
]

SOURCE_TOKENS = [
    ("OUTCOME-AUDIT.md", "(B1-split R09-only)", "OUTCOME R26 B1-split R09-only class"),
    ("OUTCOME-AUDIT.md", "pending-build", "OUTCOME R26 pending-build"),
    ("OUTCOME-AUDIT.md", "flash-gated-on-B1-photo-sequence", "OUTCOME R26 flash-gated-on-B1-photo-sequence"),
    ("OUTCOME-AUDIT.md", "R08→R11→R09", "OUTCOME R26 sequence R08→R11→R09"),
    ("OUTCOME-AUDIT.md", "R09FD3 STOP NEGATIVE", "OUTCOME R26 R09FD3 STOP NEGATIVE"),
    ("R09FD3-AUDIT.md", "STOP NEGATIVE", "R09FD3 STOP NEGATIVE headline"),
    ("OUTCOME4-AUDIT.md", "ABSENT", "OUTCOME4 r09rev asset ABSENT"),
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
    rows = [ln for ln in text.splitlines()
            if "Mu-a71-boot-r09rev.img" in ln and ln.strip().startswith("|")]
    check(len(rows) == 1, f"{prefix}one table row r09rev (n={len(rows)})")
    if rows:
        row = rows[0]
        check(row.count("|") == 5,
              f"{prefix}4-col table row r09rev pipes=5 (n={row.count('|')})")
        check("pending-build" in row, f"{prefix}row pending-build")
        check("1564672" not in row, f"{prefix}row no invented size 1564672")
        check(not re.search(r"[0-9a-f]{64}", row),
              f"{prefix}row no invented sha256")
        r11 = [i for i, ln in enumerate(text.splitlines()) if "Mu-a71-boot-r11rev.img" in ln]
        r09 = [i for i, ln in enumerate(text.splitlines()) if "Mu-a71-boot-r09rev.img" in ln]
        check(bool(r11 and r09 and r09[0] == r11[0] + 1),
              f"{prefix}r09rev row immediately after r11rev row")
    check(not (ROOT / "out" / "Mu-a71-boot-r09rev.img").exists(),
          f"{prefix}r09rev asset absent pending-build (no img hash)")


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
        token = "r09rev"
        if token not in text:
            print(f"FAIL seed token {token} not in doc")
            return 1
        before = hashlib.sha256(text.encode()).hexdigest()
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "doc-seed.md"
        seeded = text.replace(token, "z09z")
        seed_path.write_text(seeded)
        print(f"SEED stripped r09rev token {token} -> z09z (all occurrences) "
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
