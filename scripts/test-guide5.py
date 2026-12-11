#!/usr/bin/env python3
"""GUIDE5 harness (stdlib only).

Asserts BISECT-PROTOCOL.md GUIDE5 tokens: same-session print-pit
cmd before the Stage 1 flash (BOOT size line recorded), heimdall-
cannot-read-BOOT readback note, ROWSTRIAGE outcome-A (R01-first) /
outcome-B (R08+R09+R11 joint) suspect orders, SecLog photo warning,
and unchanged detect/flash commands. Cross-checks source audits.

Usage: python3 scripts/test-guide5.py [--seed] [--doc PATH]
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
--seed: strip the print-pit token in a tmp/phase-guide5/ copy,
verify copy -> FAIL rc1 expected, production doc untouched,
seed copy removed.
"""
import hashlib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-guide5"
DOC = ROOT / "BISECT-PROTOCOL.md"

PRINT_PIT_CMD = "heimdall print-pit > tmp/phase-flash-pit.txt"

DOC_TOKENS = [
    (PRINT_PIT_CMD, "print-pit cmd (READBACK §4 token)"),
    ("record the BOOT partition size line", "BOOT size line recorded"),
    ("Same session, before the flash", "print-pit before flash"),
    ("heimdall cannot read BOOT content", "readback-impossible line"),
    ("close-pc-screen, detect, download-pit, flash, help, info, print-pit, version",
     "heimdall actions list"),
    ("prefix-compare", "prefix-compare corruption check pointer"),
    ("READBACK-AUDIT.md", "READBACK-AUDIT pointer"),
    ("R01-first", "outcome-A R01-first suspect"),
    ("outside the patch stack", "outcome-A outside-stack suspect"),
    ("acpi/ROWSTRIAGE-AUDIT.md", "ROWSTRIAGE pointer"),
    ("acpi/R01TRACE-AUDIT.md", "R01TRACE pointer"),
    ("R08+R09+R11", "outcome-B R08+R09+R11 joint suspect"),
    ("R12", "outcome-B R12 suspect"),
    ("R14", "outcome-B R14 suspect"),
    ("SecLog override was dropped", "photo warning: SecLog dropped"),
    ("lines vanish", "photo warning: lines vanish"),
    ("not reached", "photo warning: vanish != not reached"),
    ("heimdall detect", "detect unchanged"),
    ("heimdall flash --BOOT out/Mu-a71-boot-bisect.img", "bisect flash unchanged"),
    ("heimdall flash --BOOT out/Mu-a71-boot11.img", "boot11 flash unchanged"),
]

SOURCE_TOKENS = [
    ("READBACK-AUDIT.md", PRINT_PIT_CMD, "READBACK print-pit cmd"),
    ("READBACK-AUDIT.md", "IMPOSSIBLE", "READBACK impossible verdict"),
    ("acpi/ROWSTRIAGE-AUDIT.md", "R09+R11 joint", "ROWSTRIAGE joint shrink"),
    ("acpi/ROWSTRIAGE-AUDIT.md", "Outside the patch stack", "ROWSTRIAGE outside-stack"),
    ("acpi/R01TRACE-AUDIT.md", "FrameBufferSerialPortLib", "R01TRACE FB routing"),
    ("SECLOG-AUDIT.md", "SecLogSerialPortLib", "SECLOG restore token"),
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


def verify_doc(text, prefix=""):
    norm = re.sub(r"\s+", " ", text)
    for token, label in DOC_TOKENS:
        check(token in text or token in norm, f"{prefix}doc token: {label}")
    # print-pit must sit in Stage 1, before the bisect flash command
    s1 = norm.find("## Stage 1")
    s2 = norm.find("## Stage 2", s1 + 1) if s1 >= 0 else -1
    stage1 = norm[s1:s2] if s1 >= 0 and s2 > s1 else ""
    pit = stage1.find(PRINT_PIT_CMD)
    fl = stage1.find("heimdall flash --BOOT out/Mu-a71-boot-bisect.img")
    check(0 <= pit < fl, f"{prefix}print-pit before flash in Stage 1")
    # outcome-A order before outcome-B joint token in Stage 3 table
    s3 = norm.find("## Stage 3")
    stage3 = norm[s3:] if s3 >= 0 else ""
    a = stage3.find("R01-first")
    b = stage3.find("R08+R09+R11")
    check(a >= 0 and b >= 0, f"{prefix}Stage 3: A-order (R01) + B-order (R08+R09+R11) present")
    for rel, token, label in SOURCE_TOKENS:
        src = ROOT / rel
        txt = src.read_text(errors="replace") if src.exists() else None
        check(txt is not None and token in txt, f"{prefix}source: {label} ({rel})")


def main():
    args = sys.argv[1:]
    seed = "--seed" in args
    doc_path = DOC
    if "--doc" in args:
        doc_path = pathlib.Path(args[args.index("--doc") + 1])
        if not doc_path.is_absolute():
            doc_path = (ROOT / doc_path).resolve()
    if not doc_path.exists():
        print(f"BLOCKED protocol doc absent: {doc_path}")
        return 2
    text = doc_path.read_text(errors="replace")

    if seed:
        if PRINT_PIT_CMD not in text:
            print(f"FAIL seed token not in doc: {PRINT_PIT_CMD}")
            return 1
        before = hashlib.sha256(text.encode()).hexdigest()
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "doc-seed.md"
        seed_path.write_text(text.replace(PRINT_PIT_CMD, "heimdall STRIPPED"))
        print(f"SEED stripped print-pit token in {seed_path.relative_to(ROOT)}")
        verify_doc(seed_path.read_text(errors="replace"), prefix="seed:")
        now = hashlib.sha256(
            DOC.read_text(errors="replace").encode()).hexdigest()
        check(now == before, "seed: production doc untouched")
        try:
            seed_path.unlink()
        except OSError:
            pass
        print(f"RESULT seed passes={passes} fails={len(fails)}")
        return 1 if fails else 0

    verify_doc(text)
    print(f"RESULT passes={passes} fails={len(fails)}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
