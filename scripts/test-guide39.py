#!/usr/bin/env python3
"""GUIDE39 harness (host-only, stdlib, static text asserts).

Live guard on TEST-GUIDE.md (reads live doc, not GUIDE39-AUDIT.md):
exact-device SM-A715F web PIT BOOT 16384 blocks and the APPLICABLE-4096
arithmetic folded by GUIDE40 (replacing GUIDE39 both-factor block at
527-530): BOOT_bytes 67108864, rejected 512B candidate 8388608 still
noted as rejected, flash STOP pending same-session device print-pit.
Scratch: tmp/phase-shafix47/ (own subdir, self-cleans every exit).
--seed: copies TEST-GUIDE.md to scratch, flips token
`16384×4096=67108864` -> `16384×4096=67108865` in the copy -> asserts
FAIL rc1 expected; production doc untouched.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED (doc missing / scratch escapes).
No heimdall execution, no builds, no device ops.
"""
import argparse
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOC = ROOT / "TEST-GUIDE.md"
SCRATCH = ROOT / "tmp" / "phase-shafix47"

TOKENS = [
    "16384",
    "SM-A715F",
    "APPLICABLE-4096",
    "rejected 512B candidate 8388608 B",
    "16384×4096=67108864",
    "S-LK 512B Exynos lk3rd context not SM7150",
    "samloader-rs type8=UFS/4096B",
    "heimdall libpit no block-size field",
    "SM-A716 excluded",
    "BOOT_bytes=67108864",
    "Flash gate STOP pending same-session device print-pit",
    "heimdall print-pit > tmp/phase-flash-pit.txt",
]

ANCHOR = "GO* alone never unlocks a branch"
WEB = "Web PIT (WEBPIT1/WEBPIT2/WEBPIT3): exact-device SM-A715F BOOT `16384` blocks"
FLASH = "Flash gate STOP pending same-session device print-pit"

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
    check(f"{label}: standalone 8388608 token",
          re.search(r"(?<![0-9])8388608(?![0-9])", text) is not None)
    check(f"{label}: standalone 67108864 token",
          re.search(r"(?<![0-9])67108864(?![0-9])", text) is not None)
    lines = text.splitlines()
    a, w, f = line_no(lines, ANCHOR), line_no(lines, WEB), line_no(lines, FLASH)
    check(f"{label}: order anchor < web-pit < flash-stop ({a}<{w}<{f})",
          None not in (a, w, f) and a < w < f)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--seed", action="store_true",
                    help="flip 67108864 product token in tmp copy; asserts must FAIL rc1")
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
            needle = "16384×4096=67108864"
            seeded = prod_before.decode(errors="replace").replace(
                needle, "16384×4096=67108865")
            copy = SCRATCH / "TEST-GUIDE-seed.md"
            copy.write_text(seeded)
            check("seed: flip applied in tmp copy",
                  "16384×4096=67108865" in seeded and needle not in seeded)
            verify(copy.read_text(errors="replace"), "seed")
            check("seed: production doc untouched", DOC.read_bytes() == prod_before)
            print(f"RESULT {'FAIL' if fails else 'PASS'} (seed): "
                  f"{len(fails)} failure(s), {checks} checks"
                  + (" - expected" if fails else " - UNEXPECTED"))
            return 1 if fails else 0
        text = DOC.read_text(errors="replace")
        verify(text, "guide")
        check("guide: production doc untouched", DOC.read_bytes() == prod_before)
        print(f"RESULT {'PASS' if not fails else 'FAIL'}: "
              f"{len(fails)} failure(s), {checks} checks")
        return 0 if not fails else 1
    finally:
        cleanup()


if __name__ == "__main__":
    sys.exit(main())
