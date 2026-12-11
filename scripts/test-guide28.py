#!/usr/bin/env python3
"""GUIDE28 harness (stdlib only).

Asserts PHONE-READY.md U1-U8 tokens added per FLASHDRY-AUDIT.md,
plus lines <=52. --seed: strip one added line in a
tmp/phase-guide28/ copy -> FAIL rc1 expected, production untouched,
seed copy removed.
Usage: python3 scripts/test-guide28.py [--seed] [--doc PATH]
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import hashlib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-guide28"
SHA = "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82"
SEED_LINE_MARK = "sha256sum out/Mu-a71-boot-bisect.img"  # U1 line (also U7)

DOC_TOKENS = [
    ("sha256sum out/Mu-a71-boot-bisect.img", "U1 sha256sum bisect img"),
    (SHA, "U1 bisect sha256 full"),
    ("1517568 B", "U1 bisect size 1517568 B"),
    ("BOOT-SIZE-NOT-FOUND", "U2 BOOT-SIZE-NOT-FOUND token"),
    ("exit 2 is not a stop", "U2 exit 2 not a stop / no abort"),
    ("eyeball BOOT size", "U2 eyeball BOOT size fallback"),
    ("BOOT raw_token=... parsed_int=...", "U3 pit-parse success token recorded"),
    ("same session, before flash", "U4 same-session print-pit"),
    ("do not reuse old pit file", "U4 do not reuse old pit file"),
    ("transcribes all visible lines", "U5 transcribe all visible lines"),
    ("hex verbatim, last line first", "U5 hex verbatim last line first"),
    ("outcome class (A)/(B)/(C)", "U5 classify outcome (A)/(B)/(C)"),
    ("adb reboot download", "U6 adb reboot download alt entry"),
    ("from recovery", "U6 from recovery"),
    ("adb --version", "U7 adb --version sanity"),
    ("heimdall version", "U7 heimdall version sanity"),
    ("Gate: img size must be ≤ BOOT size else STOP", "U8 gate before flash bullet"),
    ("Volume Down + Power", "preserved Download/power buttons verbatim"),
    ("Volume Down + Power ~10 s", "preserved hung power-off ~10 s"),
    ("blue Download Mode screen showing model SM-A715F", "preserved Download screen"),
]

SOURCE_TOKENS = [
    ("BISECT-PROTOCOL.md", SHA, "BISECT bisect sha256"),
    ("BISECT-PROTOCOL.md", "sha256sum out/Mu-a71-boot-bisect.img", "BISECT sha256sum cmd"),
    ("BISECT-PROTOCOL.md", "BOOT-SIZE-NOT-FOUND", "BISECT rc2 token"),
    ("BISECT-PROTOCOL.md", "BOOT raw_token=... parsed_int=...", "BISECT success token"),
    ("BISECT-PROTOCOL.md", "adb reboot download", "BISECT adb reboot download"),
    ("BISECT-PROTOCOL.md", "heimdall version", "BISECT heimdall version"),
    ("BISECT-PROTOCOL.md", "adb --version", "BISECT adb --version"),
    ("BISECT-PROTOCOL.md", "img size must be ≤ BOOT size else STOP", "BISECT STOP gate"),
    ("TEST-GUIDE.md", "sha256sum out/Mu-a71-boot-bisect.img", "TEST-GUIDE sha256sum cmd"),
    ("TEST-GUIDE.md", "Gate: bisect img 1517568 B must be ≤ BOOT size else STOP", "TEST-GUIDE gate wording"),
]

fails = []
passes = 0


def norm(text):
    return re.sub(r"\s+", " ", text)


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


def order_ok(text):
    lines = text.splitlines()
    def idx(sub):
        for i, l in enumerate(lines):
            if sub in l:
                return i
        return -1
    flash = idx("heimdall flash --BOOT out/Mu-a71-boot-bisect.img")
    keys = ["sha256sum out/Mu-a71-boot-bisect.img",
            "heimdall print-pit > tmp/phase-flash-pit.txt",
            "python3 scripts/pit-parse.py tmp/phase-flash-pit.txt",
            "Gate: img size must be ≤ BOOT size else STOP"]
    idxs = [idx(k) for k in keys]
    return (flash > 0 and all(i >= 0 for i in idxs)
            and idxs == sorted(idxs) and idxs[-1] < flash)


def verify_doc(text, prefix=""):
    n = norm(text)
    for token, label in DOC_TOKENS:
        check(token in n, f"{prefix}doc token: {label}")
    check(len(text.splitlines()) <= 52,
          f"{prefix}doc lines <=52 (got {len(text.splitlines())})")
    check(order_ok(text), f"{prefix}order sha<print-pit<parse<gate<flash")
    for rel, token, label in SOURCE_TOKENS:
        src = read_rel(rel)
        check(src is not None and token in norm(src),
              f"{prefix}source: {label} ({rel})")


def main():
    args = sys.argv[1:]
    seed = "--seed" in args
    doc_path = ROOT / "PHONE-READY.md"
    if "--doc" in args:
        doc_path = pathlib.Path(args[args.index("--doc") + 1])
        if not doc_path.is_absolute():
            doc_path = (ROOT / doc_path).resolve()
    if not doc_path.exists():
        print(f"BLOCKED runbook absent: {doc_path}")
        return 2
    text = doc_path.read_text(errors="replace")

    if seed:
        if SEED_LINE_MARK not in text:
            print(f"FAIL seed added line not in doc: {SEED_LINE_MARK}")
            return 1
        before = hashlib.sha256(text.encode()).hexdigest()
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-PHONE-READY.md"
        seeded = "\n".join(
            l for l in text.splitlines() if SEED_LINE_MARK not in l) + "\n"
        seed_path.write_text(seeded)
        print(f"SEED stripped one added line (U1/U7 sha line) in "
              f"{seed_path.relative_to(ROOT)}")
        verify_doc(seeded, prefix="seed:")
        prod = ROOT / "PHONE-READY.md"
        now = hashlib.sha256(
            prod.read_text(errors="replace").encode()).hexdigest() if prod.exists() else None
        check(now == before, "seed: production doc untouched")
        try:
            seed_path.unlink()
            if SCRATCH.exists() and not any(SCRATCH.iterdir()):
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
