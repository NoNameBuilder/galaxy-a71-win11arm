#!/usr/bin/env python3
"""GUIDE22 harness (stdlib only).

Asserts BISECT-PROTOCOL.md Artifacts-table r09rev present row
(after r11rev, 2-B1c B1-split R09-only): img path, R09FD4 PASS /
87 desc / Heap 2/1 wording, flash gated on B1 photo sequence /
flash-gated-on-B1-photo-sequence (R08→R11→R09) wording per OUTCOME
R26, 4-column format (5 pipes), present size/sha tokens in row
mirroring r08rev/r11rev rows (1564672 B + backticked full sha),
against OUTCOME-AUDIT.md R26 and R09FD3-AUDIT.md STOP snapshot.
Live img hashed vs pinned 1564672 B / full sha (asset present).

Usage: python3 scripts/test-guide22.py [--seed] [--doc PATH]
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
--seed: flip img sha token in a tmp/phase-shafix40/guide22/ copy,
verify copy -> FAIL rc1 expected, production doc untouched,
seed copy removed.
"""
import hashlib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-shafix40" / "guide22"
IMG_SHA = "10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d"
IMG_PREFIX = "10cd638f"
FD_SHA = "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa"
IMG_SIZE = 1564672

DOC_TOKENS = [
    ("out/Mu-a71-boot-r09rev.img", "r09rev image path"),
    ("r09rev", "r09rev token"),
    ("2-B1c", "r09rev 2-B1c stage label"),
    ("B1-split R09-only", "r09rev B1-split R09-only label"),
    ("R09FD4 PASS", "r09rev R09FD4 PASS wording"),
    ("87 desc", "r09rev 87 desc wording"),
    ("Heap 2/1", "r09rev Heap 2/1 wording"),
    ("1564672 B", "r09rev present size wording (r08rev/r11rev form)"),
    (IMG_SHA, "r09rev present full sha"),
    (IMG_PREFIX, "r09rev sha prefix 10cd638f"),
    ("flash gated on B1 photo sequence only", "r09rev gated-on-sequence wording"),
    ("flash-gated-on-B1-photo-sequence", "r09rev flash-gated-on-B1-photo-sequence wording"),
    ("R08→R11→R09", "r09rev sequence R08→R11→R09"),
    ("asset only, not a fix", "branch asset-only not-a-fix wording"),
]

SOURCE_TOKENS = [
    ("OUTCOME-AUDIT.md", "(B1-split R09-only)", "OUTCOME R26 B1-split R09-only class"),
    ("OUTCOME-AUDIT.md", IMG_SHA, "OUTCOME r09rev present full sha"),
    ("OUTCOME-AUDIT.md", FD_SHA, "OUTCOME r09rev present FD full sha"),
    ("OUTCOME-AUDIT.md", "flash-gated-on-B1-photo-sequence", "OUTCOME R26 flash-gated-on-B1-photo-sequence"),
    ("OUTCOME-AUDIT.md", "R08→R11→R09", "OUTCOME R26 sequence R08→R11→R09"),
    ("OUTCOME-AUDIT.md", "R09FD4-AUDIT.md", "OUTCOME R09FD4 present sibling"),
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
        cols = [c.strip() for c in row.strip().strip("|").split("|")]
        check(row.count("|") == 5,
              f"{prefix}4-col table row r09rev pipes=5 (n={row.count('|')})")
        check(len(cols) == 4, f"{prefix}4-col table row r09rev cols=4 (n={len(cols)})")
        check(cols[2] == "1564672 B" if len(cols) == 4 else False,
              f"{prefix}size col 1564672 B (r08rev/r11rev form)")
        check(cols[3] == f"`{IMG_SHA}`" if len(cols) == 4 else False,
              f"{prefix}sha col full backticked sha (r08rev/r11rev form)")
        check("R09FD4 PASS" in row, f"{prefix}row R09FD4 PASS")
        check("87 desc" in row, f"{prefix}row 87 desc")
        check("Heap 2/1" in row, f"{prefix}row Heap 2/1")
        check("pending-build" not in row, f"{prefix}row no pending-build")
        check("1564672 B" in row, f"{prefix}row present size 1564672 B")
        check(IMG_PREFIX in row, f"{prefix}row sha prefix 10cd638f")
        check(bool(re.search(r"[0-9a-f]{64}", row)),
              f"{prefix}row present sha256")
        r11 = [i for i, ln in enumerate(text.splitlines()) if "Mu-a71-boot-r11rev.img" in ln]
        r09 = [i for i, ln in enumerate(text.splitlines()) if "Mu-a71-boot-r09rev.img" in ln]
        check(bool(r11 and r09 and r09[0] == r11[0] + 1),
              f"{prefix}r09rev row immediately after r11rev row")
    img = ROOT / "out" / "Mu-a71-boot-r09rev.img"
    check(img.exists(), f"{prefix}r09rev asset present")
    if img.exists():
        check(img.stat().st_size == IMG_SIZE,
              f"{prefix}r09rev img size 1564672 (n={img.stat().st_size})")
        check(hashlib.sha256(img.read_bytes()).hexdigest() == IMG_SHA,
              f"{prefix}r09rev img sha256 full 10cd638f...")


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
        token = IMG_SHA
        if token not in text:
            print(f"FAIL seed token {token} not in doc")
            return 1
        before = hashlib.sha256(text.encode()).hexdigest()
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "doc-seed.md"
        flipped = "0" + token[1:]
        seeded = text.replace(token, flipped)
        seed_path.write_text(seeded)
        print(f"SEED flipped sha token {token[:8]}... -> {flipped[:8]}... "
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
            SCRATCH.parent.rmdir()
        except OSError:
            pass
        print(f"RESULT seed passes={passes} fails={len(fails)}")
        return 1 if fails else 0

    verify_doc(text)
    print(f"RESULT passes={passes} fails={len(fails)}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
