#!/usr/bin/env python3
"""RUNBOOK harness (stdlib only).

Asserts PHONE-READY.md tokens: Download-mode button words verbatim
per TEST-GUIDE.md, do-not-reflash rule, BISECT-PROTOCOL.md agent
commands + size STOP gate, STOCKAP-AUDIT.md AP filename.
Cross-checks source tokens in TEST-GUIDE.md / BISECT-PROTOCOL.md /
STOCKAP-AUDIT.md (whitespace-normalised).

Usage: python3 scripts/test-runbook.py [--seed] [--doc PATH]
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
--seed: flip button token (Volume Down -> Volume Up) in a
tmp/phase-runbook/ copy, verify copy -> FAIL rc1 expected,
production doc untouched, seed copy removed.
"""
import hashlib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-runbook"
AP_NAME = ("AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_"
           "user_low_ship_MULTI_CERT.tar.md5.zip")

DOC_TOKENS = [
    ("Volume Down + Power", "Download/power buttons verbatim (TEST-GUIDE)"),
    ("Volume Down + Power ~10 s", "hung power-off ~10 s (TEST-GUIDE)"),
    ("VolDn+Power", "VolDn+Power abbrev (BISECT)"),
    ("for 10 seconds", "10 seconds power-off (BISECT)"),
    ("Volume Down + Power until", "hold until screen (TEST-GUIDE Step 1)"),
    ("blue Download Mode screen showing model SM-A715F", "Download screen (BISECT)"),
    ("do not reflash boot10/boot11 just to recreate Stage 0", "do-not-reflash rule"),
    ("Stage 0 skipped — phone already off", "Stage 0 skipped wording"),
    ("Do not press Power, Volume, or any button", "Stage 0 do-not-press (BISECT)"),
    ("FD2 first", "FD2 first order (GUIDE8 R1)"),
    ('tell agent "ready"', "tell agent ready step"),
    ("heimdall detect", "agent detect cmd"),
    ("heimdall print-pit > tmp/phase-flash-pit.txt", "agent print-pit cmd"),
    ("python3 scripts/pit-parse.py tmp/phase-flash-pit.txt", "agent pit-parse cmd"),
    ("heimdall flash --BOOT out/Mu-a71-boot-bisect.img", "agent FD2 flash cmd"),
    ("BOOT upload successful", "flash success token"),
    ("img size must be ≤ BOOT size else STOP", "img<=BOOT STOP gate (BISECT)"),
    ("whole screen, top to bottom", "photo whole screen rule"),
    ("FULL screen, top to bottom", "photo FULL screen step"),
    ("SM-A715F only", "model only"),
    ("50%", "battery 50%"),
    (AP_NAME, "exact AP filename (STOCKAP)"),
    ("not present locally yet", "AP absent wording"),
    ("may not boot Android after a `--BOOT` flash", "may-not-boot wording"),
    ("CSC/OJM-only or BL-only files cannot restore the boot partition",
     "CSC/BL-only cannot restore (TEST-GUIDE/STOCKAP)"),
]

SOURCE_TOKENS = [
    ("TEST-GUIDE.md", "Volume Down + Power", "TEST-GUIDE button words"),
    ("TEST-GUIDE.md", "Volume Down + Power ~10 s", "TEST-GUIDE ~10 s words"),
    ("TEST-GUIDE.md", "do not reflash boot10/boot11 just to recreate Stage 0",
     "TEST-GUIDE do-not-reflash"),
    ("TEST-GUIDE.md", "Stage 0 skipped — phone already off", "TEST-GUIDE Stage 0 skipped"),
    ("TEST-GUIDE.md", AP_NAME, "TEST-GUIDE AP filename"),
    ("BISECT-PROTOCOL.md", "Volume Down + Power (VolDn+Power)", "BISECT button words"),
    ("BISECT-PROTOCOL.md", "for 10 seconds", "BISECT 10 seconds"),
    ("BISECT-PROTOCOL.md", "blue Download Mode screen showing model SM-A715F",
     "BISECT Download screen"),
    ("BISECT-PROTOCOL.md", "heimdall print-pit > tmp/phase-flash-pit.txt",
     "BISECT print-pit cmd"),
    ("BISECT-PROTOCOL.md", "python3 scripts/pit-parse.py tmp/phase-flash-pit.txt",
     "BISECT pit-parse cmd"),
    ("BISECT-PROTOCOL.md", "heimdall flash --BOOT out/Mu-a71-boot-bisect.img",
     "BISECT FD2 flash cmd"),
    ("BISECT-PROTOCOL.md", "img size must be ≤ BOOT size else STOP", "BISECT STOP gate"),
    ("BISECT-PROTOCOL.md", "BOOT upload successful", "BISECT success token"),
    ("BISECT-PROTOCOL.md", "whole screen, top to bottom", "BISECT photo rule"),
    ("STOCKAP-AUDIT.md", AP_NAME, "STOCKAP AP filename"),
    ("STOCKAP-AUDIT.md",
     "CSC/OJM-only or BL-only files cannot restore the boot partition",
     "STOCKAP CSC/BL-only words"),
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
    check(len(text.splitlines()) <= 60,
          f"{prefix}doc lines <=60 (got {len(text.splitlines())})")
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
        seed_path = SCRATCH / "runbook-seed.md"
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
