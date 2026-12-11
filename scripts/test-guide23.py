#!/usr/bin/env python3
"""GUIDE23 harness (stdlib only).

Asserts TEST-GUIDE.md Boot-image-assets r09rev present row
(after r11rev row): img path, present size/sha/FD wording,
B1-split R09-only gated-on-B1-photo-sequence (R08->R11->R09)
wording per OUTCOME R26 / GUIDE22, 5-column format (6 pipes),
present size/sha tokens in row mirroring r08rev/r11rev rows
(1564672 B oversize + backticked full sha + embedded FD), vs
OUTCOME-AUDIT.md R26, BISECT-PROTOCOL.md 2-B1c row,
R09FD3-AUDIT.md STOP snapshot, ASSETS3-AUDIT.md absent verdict.
Live img hashed vs pinned 1564672 B / full sha (asset present).

Usage: python3 scripts/test-guide23.py [--seed] [--doc PATH]
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
--seed: flip img sha token in a tmp/phase-shafix40/guide23/ copy,
verify copy -> FAIL rc1 expected, production doc untouched,
seed copy removed.
"""
import hashlib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-shafix40" / "guide23"
IMG_SHA = "10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d"
IMG_PREFIX = "10cd638f"
FD_SHA = "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa"
IMG_SIZE = 1564672

DOC_TOKENS = [
    ("out/Mu-a71-boot-r09rev.img", "r09rev image path"),
    ("r09rev", "r09rev token"),
    ("B1-split R09-only", "r09rev B1-split R09-only label"),
    ("gated-on-B1-photo-sequence", "r09rev gated-on-B1-photo-sequence wording"),
    ("flash-gated-on-B1-photo-sequence", "r09rev flash-gated-on-B1-photo-sequence wording"),
    ("R08→R11→R09", "r09rev sequence R08->R11->R09"),
    ("R09FD4 PASS", "r09rev R09FD4 PASS wording"),
    ("87 desc", "r09rev 87 desc wording"),
    ("Heap 2/1", "r09rev Heap 2/1 wording"),
    ("1564672 B ⚠ oversize", "r09rev present size wording (r08rev/r11rev form)"),
    (IMG_SHA, "r09rev present full sha"),
    (IMG_PREFIX, "r09rev sha prefix 10cd638f"),
    (FD_SHA, "r09rev embedded FD full sha"),
    ("(embedded only)", "r09rev embedded-only FD wording"),
    ("NOT a fix", "r09rev NOT a fix wording"),
]

SOURCE_TOKENS = [
    ("OUTCOME-AUDIT.md", "(B1-split R09-only)", "OUTCOME R26 B1-split R09-only class"),
    ("OUTCOME-AUDIT.md", IMG_SHA, "OUTCOME r09rev present full sha"),
    ("OUTCOME-AUDIT.md", FD_SHA, "OUTCOME r09rev present FD full sha"),
    ("OUTCOME-AUDIT.md", "flash-gated-on-B1-photo-sequence", "OUTCOME R26 flash-gated-on-B1-photo-sequence"),
    ("OUTCOME-AUDIT.md", "R08→R11→R09", "OUTCOME R26 sequence R08->R11->R09"),
    ("OUTCOME-AUDIT.md", "R09FD4-AUDIT.md", "OUTCOME R09FD4 present sibling"),
    ("BISECT-PROTOCOL.md", "Mu-a71-boot-r09rev.img", "GUIDE22 protocol r09rev row"),
    ("BISECT-PROTOCOL.md", IMG_SHA, "GUIDE22 protocol present full sha"),
    ("BISECT-PROTOCOL.md", "87 desc", "GUIDE22 protocol 87 desc"),
    ("R09FD3-AUDIT.md", "STOP NEGATIVE", "R09FD3 STOP NEGATIVE headline"),
    ("ASSETS3-AUDIT.md", "Mu-a71-boot-r09rev.img ABSENT", "ASSETS3 r09rev absent"),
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
    sec = text.split("## Boot image assets", 1)[-1] if "## Boot image assets" in text else ""
    check("## Boot image assets" in text, f"{prefix}assets section present")
    rows = [ln for ln in sec.splitlines()
            if "Mu-a71-boot-r09rev.img" in ln and ln.strip().startswith("|")]
    check(len(rows) == 1, f"{prefix}one assets row r09rev (n={len(rows)})")
    if rows:
        row = rows[0]
        cols = [c.strip() for c in row.strip().strip("|").split("|")]
        check(row.count("|") == 6,
              f"{prefix}5-col assets row r09rev pipes=6 (n={row.count('|')})")
        check(len(cols) == 5, f"{prefix}5-col assets row r09rev cols=5 (n={len(cols)})")
        check("R09FD4 PASS" in row, f"{prefix}row R09FD4 PASS")
        check("87 desc" in row, f"{prefix}row 87 desc")
        check("Heap 2/1" in row, f"{prefix}row Heap 2/1")
        check("pending-build" not in row, f"{prefix}row no pending-build")
        if len(cols) == 5:
            check(cols[1] == "1564672 B ⚠ oversize", f"{prefix}size col 1564672 B oversize (r08rev/r11rev form) ({cols[1]})")
            check(cols[2] == f"`{IMG_SHA}`", f"{prefix}sha col full backticked sha (r08rev/r11rev form) ({cols[2]})")
            check(cols[3] == f"r09rev `{FD_SHA}` (embedded only)", f"{prefix}FD col embedded full sha (r08rev/r11rev form) ({cols[3]})")
            check("B1-split R09-only" in cols[4], f"{prefix}branch col B1-split R09-only")
            check("gated-on-B1-photo-sequence" in cols[4], f"{prefix}branch col gated-on-sequence")
        check("1564672 B" in row, f"{prefix}row present size 1564672 B")
        check(IMG_PREFIX in row, f"{prefix}row sha prefix 10cd638f")
        check(bool(re.search(r"[0-9a-f]{64}", row)),
              f"{prefix}row present sha256")
        check(FD_SHA in row, f"{prefix}row present FD full sha")
        r11 = [i for i, ln in enumerate(sec.splitlines()) if "Mu-a71-boot-r11rev.img" in ln]
        r09 = [i for i, ln in enumerate(sec.splitlines()) if "Mu-a71-boot-r09rev.img" in ln]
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
    doc_path = ROOT / "TEST-GUIDE.md"
    if "--doc" in args:
        doc_path = pathlib.Path(args[args.index("--doc") + 1])
        if not doc_path.is_absolute():
            doc_path = (ROOT / doc_path).resolve()
    if not doc_path.exists():
        print(f"BLOCKED guide doc absent: {doc_path}")
        return 2
    text = doc_path.read_text(errors="replace")

    if seed:
        token = IMG_SHA
        if token not in text:
            print(f"FAIL seed token {token} not in doc")
            return 1
        before = hashlib.sha256(text.encode()).hexdigest()
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-TEST-GUIDE.md"
        flipped = "0" + token[1:]
        seeded = text.replace(token, flipped)
        seed_path.write_text(seeded)
        print(f"SEED flipped sha token {token[:8]}... -> {flipped[:8]}... "
              f"in {seed_path.relative_to(ROOT)}")
        verify_doc(seeded, prefix="seed:")
        prod = ROOT / "TEST-GUIDE.md"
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
