#!/usr/bin/env python3
"""RUNBOOK3 harness (stdlib only).

Asserts PHONE-READY.md tokens: Download-mode buttons verbatim,
pit-parse gate token (referenced in doc), lines <= 55.
Cross-checks those tokens in BISECT-PROTOCOL.md / TEST-GUIDE.md.
--seed: flip button token (Volume Down -> Volume Up) in a
tmp/phase-runbook3/ copy -> FAIL rc1 expected, production untouched,
seed copy removed.
Usage: python3 scripts/test-runbook3.py [--seed] [--doc PATH]
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import hashlib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-runbook3"

DOC_TOKENS = [
    ("Volume Down + Power", "Download/power buttons verbatim"),
    ("Volume Down + Power ~10 s", "hung power-off ~10 s"),
    ("VolDn+Power", "VolDn+Power abbrev"),
    ("for 10 seconds", "10 seconds power-off"),
    ("blue Download Mode screen showing model SM-A715F", "Download screen"),
    ("python3 scripts/pit-parse.py tmp/phase-flash-pit.txt", "pit-parse cmd (referenced)"),
    ("img size must be ≤ BOOT size else STOP", "pit-parse gate token (referenced)"),
    ("heimdall flash --BOOT out/Mu-a71-boot-bisect.img", "agent FD2 flash cmd"),
]

SOURCE_TOKENS = [
    ("TEST-GUIDE.md", "Volume Down + Power ~10 s", "TEST-GUIDE ~10 s words"),
    ("BISECT-PROTOCOL.md", "Volume Down + Power (VolDn+Power)", "BISECT button words"),
    ("BISECT-PROTOCOL.md", "for 10 seconds", "BISECT 10 seconds"),
    ("BISECT-PROTOCOL.md", "blue Download Mode screen showing model SM-A715F", "BISECT Download screen"),
    ("BISECT-PROTOCOL.md", "python3 scripts/pit-parse.py tmp/phase-flash-pit.txt", "BISECT pit-parse cmd"),
    ("BISECT-PROTOCOL.md", "img size must be ≤ BOOT size else STOP", "BISECT pit-parse gate"),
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


def verify_doc(text, prefix=""):
    n = norm(text)
    for token, label in DOC_TOKENS:
        check(token in n, f"{prefix}doc token: {label}")
    check(len(text.splitlines()) <= 55,
          f"{prefix}doc lines <=55 (got {len(text.splitlines())})")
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
        if "Volume Down + Power" not in norm(text):
            print("FAIL seed button token not in doc: Volume Down + Power")
            return 1
        before = hashlib.sha256(text.encode()).hexdigest()
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-PHONE-READY.md"
        seeded = text.replace("Volume Down + Power", "Volume Up + Power")
        seed_path.write_text(seeded)
        print(f"SEED flipped Volume Down -> Volume Up (all occurrences) "
              f"in {seed_path.relative_to(ROOT)}")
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
