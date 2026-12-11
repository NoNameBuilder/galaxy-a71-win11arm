#!/usr/bin/env python3
"""GUIDE38 harness (host-only, stdlib, static text asserts).

Asserts PITGATE1 GO/STOP decision lines folded into TEST-GUIDE.md
(immediately after the FLASHDRY G3 + gate lines): arithmetic
`BOOT_bytes = parsed_int × F`, unknown -> STOP all, `< 1564672` ->
STOP oversize class, `>= 1564672` -> size-GO only, smallest
Stage-1 candidate bisect 1517568 B, pristine 1488896 B class-A only.
Scratch: tmp/phase-guide38/ (own subdir, self-cleans every exit).
--seed: copies TEST-GUIDE.md to scratch, flips decision token
`BOOT_bytes < 1564672` -> `< 1564673` in the copy -> asserts FAIL
rc1 expected; production doc untouched.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED (doc missing / scratch escapes).
No heimdall execution, no builds, no device ops.
"""
import argparse
import pathlib
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOC = ROOT / "TEST-GUIDE.md"
PROTOCOL = ROOT / "BISECT-PROTOCOL.md"
SCRATCH = ROOT / "tmp" / "phase-guide38"

TOKENS = [
    "1564672",
    "BOOT_bytes = parsed_int × F",
    "STOP all",
    "`BOOT_bytes < 1564672`",
    "`BOOT_bytes ≥ 1564672`",
    "PIT-BOOT-OVERSIZE",
    "1517568",
    "1488896",
    "1533952",
    "bisect 1517568 B, smallest Stage-1 candidate",
    "pristine 1488896 B class-A only",
    "boot10 1533952 B proven-fit class",
    "size-GO only (GO*)",
    "GO* alone never unlocks a branch",
]

G3 = ("Record BOOT size with its unit exactly as printed in the raw "
      "`tmp/phase-flash-pit.txt` BOOT entry;")
GATE = "Gate: image size must be ≤ BOOT size else STOP — do not flash."
DECISION = "BOOT_bytes = parsed_int × F"

fails = []
checks = 0


def check(name, ok, detail=""):
    global checks
    checks += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}"
          + (f" :: {detail}" if detail and not ok else ""))
    if not ok:
        fails.append(name)
    return ok


def cleanup():
    if SCRATCH.is_dir():
        shutil.rmtree(SCRATCH, ignore_errors=True)
    print(f"cleaned {SCRATCH} exists={SCRATCH.exists()}")


def line_no(lines, token):
    for i, ln in enumerate(lines):
        if token in ln:
            return i + 1
    return None


def verify(text, label):
    for tok in TOKENS:
        check(f"{label}: token present: {tok!r}", tok in text)
    lines = text.splitlines()
    g3, gate, dec = line_no(lines, G3), line_no(lines, GATE), line_no(lines, DECISION)
    check(f"{label}: order G3 < gate < decision ({g3}<{gate}<{dec})",
          None not in (g3, gate, dec) and g3 < gate < dec)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--seed", action="store_true",
                    help="flip decision token in tmp copy; asserts must FAIL rc1")
    args = ap.parse_args()
    if not DOC.is_file():
        print(f"BLOCKED: doc missing {DOC}", file=sys.stderr)
        return 2
    if ROOT.resolve() not in SCRATCH.resolve().parents:
        print(f"BLOCKED: scratch escapes project: {SCRATCH}", file=sys.stderr)
        return 2
    prod_before = DOC.read_bytes()
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if args.seed:
            needle = "`BOOT_bytes < 1564672`"
            seeded = prod_before.decode(errors="replace").replace(
                needle, "`BOOT_bytes < 1564673`")
            copy = SCRATCH / "TEST-GUIDE-seed.md"
            copy.write_text(seeded)
            check("seed: flip applied in tmp copy",
                  "`BOOT_bytes < 1564673`" in seeded and needle not in seeded)
            verify(copy.read_text(errors="replace"), "seed")
            check("seed: production doc untouched", DOC.read_bytes() == prod_before)
            print(f"RESULT {'FAIL' if fails else 'PASS'} (seed): "
                  f"{len(fails)} failure(s), {checks} checks"
                  + (" - expected" if fails else " - UNEXPECTED"))
            return 1 if fails else 0
        text = DOC.read_text(errors="replace")
        verify(text, "guide")
        check("guide: 1564672 token in inserted decision band",
              "`BOOT_bytes < 1564672`" in text and "`BOOT_bytes ≥ 1564672`" in text)
        if PROTOCOL.is_file():
            check("protocol: no BOOT_bytes decision copy (TEST-GUIDE copy only)",
                  "BOOT_bytes" not in PROTOCOL.read_text(errors="replace"))
        check("guide: production doc untouched", DOC.read_bytes() == prod_before)
        print(f"RESULT {'PASS' if not fails else 'FAIL'}: "
              f"{len(fails)} failure(s), {checks} checks")
        return 0 if not fails else 1
    finally:
        cleanup()


if __name__ == "__main__":
    sys.exit(main())
