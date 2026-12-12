#!/usr/bin/env python3
"""GUIDE43 harness (host-only, stdlib, static text asserts).

Asserts WEBSTOCK2 supply verdict folded into STOCK-READY.md L40 in place:
SUPPLY-SOURCE-FOUND token + exact same-package CP/CSC/HOME_CSC filenames
as written (`.tar.md5` forms, WEBSTOCK2 S2), Samfrew fetched + Samfw
corroborates, user download same-package needed, retained SLOT-ORDER-PROVEN
map + slot readiness 2/4 + CP/CSC still NOT on disk (`CP-PRESENT: NO` form),
GUIDE31 <=BOOT gates preserved, line cap <=42.
Scratch: tmp/phase-guide43/ (own subdir, self-cleans every exit).
--seed: copies STOCK-READY.md to scratch, flips SUPPLY-SOURCE-FOUND ->
SUPPLY-SOURCE-NOT-FOUND in the copy -> asserts FAIL rc1 expected;
production doc untouched.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED (doc missing / scratch escapes).
No heimdall/Odin execution, no builds, no device ops.
"""
import argparse
import pathlib
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOC = ROOT / "STOCK-READY.md"
SCRATCH = ROOT / "tmp" / "phase-guide43"

TOKENS = [
    "SLOT-ORDER-PROVEN",
    "HOME_CSC",
    "BL file to BL slot",
    "AP file to AP slot",
    "CP file to CP slot",
    "CSC/HOME_CSC file to CSC slot",
    "CSC erases the phone, HOME_CSC keeps your data",
    "Odin fact (Windows only",
    "No temporal slot order asserted",
    "BL-PRESENT: YES",
    "AP-PRESENT: YES",
    "CP-PRESENT: NO",
    "CSC-PRESENT: NO",
    "HOME_CSC-PRESENT: NO",
    "slot readiness 2/4",
    "need same-package CP+CSC files for 4-slot load",
    "SUPPLY-SOURCE-FOUND",
    "WEBSTOCK2",
    "Samfrew fetched + Samfw corroborates",
    "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5",
    "CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5",
    "HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5",
    "named at source — user download same-package needed",
    "Heimdall cannot send `.lz4` files directly — UNSUPPORTED direct",
    "Gate: bisect img 1517568 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).",
    "Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP — do not flash (after external decompression; same-session print-pit/pit-parse).",
    "heimdall flash --BOOT out/Mu-a71-boot-bisect.img",
    "heimdall flash --BOOT out/stock-boot-DXB1.img",
]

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
    check(f"{label}: lines <= 42 ({len(lines)})", len(lines) <= 42)
    for gate_tok, flash_tok in [
        ("Gate: bisect img 1517568 B must be ≤ BOOT size",
         "heimdall flash --BOOT out/Mu-a71-boot-bisect.img"),
        ("Gate: decompressed stock boot.img size must be ≤ BOOT size",
         "heimdall flash --BOOT out/stock-boot-DXB1.img"),
    ]:
        g, f = line_no(lines, gate_tok), line_no(lines, flash_tok)
        check(f"{label}: gate above flash ({g}<{f}, within 3)",
               None not in (g, f) and 0 < f - g <= 3)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--seed", action="store_true",
                    help="flip SUPPLY-SOURCE-FOUND token in tmp copy; asserts must FAIL rc1")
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
            needle = "SUPPLY-SOURCE-FOUND"
            seeded = prod_before.decode(errors="replace").replace(
                needle, "SUPPLY-SOURCE-NOT-FOUND")
            copy = SCRATCH / "STOCK-READY-seed.md"
            copy.write_text(seeded)
            check("seed: flip applied in tmp copy",
                  "SUPPLY-SOURCE-NOT-FOUND" in seeded and needle not in seeded)
            verify(copy.read_text(errors="replace"), "seed")
            check("seed: production doc untouched", DOC.read_bytes() == prod_before)
            print(f"RESULT {'FAIL' if fails else 'PASS'} (seed): "
                  f"{len(fails)} failure(s), {checks} checks"
                  + (" - expected" if fails else " - UNEXPECTED"))
            return 1 if fails else 0
        text = DOC.read_text(errors="replace")
        verify(text, "guide43")
        check("guide43: production doc untouched", DOC.read_bytes() == prod_before)
        print(f"RESULT {'PASS' if not fails else 'FAIL'}: "
              f"{len(fails)} failure(s), {checks} checks")
        return 0 if not fails else 1
    finally:
        cleanup()


if __name__ == "__main__":
    sys.exit(main())
