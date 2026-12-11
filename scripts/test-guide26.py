#!/usr/bin/env python3
"""GUIDE26 harness (stdlib only).

Asserts every TEST-GUIDE.md `heimdall flash --BOOT` line has a
`<= BOOT` gate token within +/-3 lines (same-session logic: gate
lines cite same-session print-pit/pit-parse where per-image), the
per-image gate sizes from SAFETY1-AUDIT A-1/A-2/A-3, and the
expanded ESP dd form from SAFETY1-AUDIT A-11 (shorthand gone).

Usage: python3 scripts/test-guide26.py [--seed] [--doc PATH]
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
--seed: strip one gate line (bisect gate) in a tmp/phase-guide26/
copy, verify copy -> FAIL rc1 expected, production doc untouched,
seed copy + scratch self-cleaned.
"""
import argparse
import hashlib
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-guide26"
GATE_TOKEN = "≤ BOOT"
FLASH_TOKEN = "heimdall flash --BOOT"

IMAGE_GATES = [
    ("bisect img 1517568 B must be ≤ BOOT size", "bisect gate (A-1)"),
    ("pristine img 1488896 B must be ≤ BOOT size", "pristine gate (A-2)"),
    ("boot12 img 1564672 B must be ≤ BOOT size", "boot12 gate (A-3)"),
    ("Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash.",
     "negated-block gate (boot10/boot11 do-not-run lines)"),
]
DD_EXPANDED = ("dd if=out/a71-winpe.img of=<host_esp_slice> "
               "bs=512 skip=34 count=1638400")
DD_WRITE = "device-write that slice to the ESP partition only — never the whole image"
DD_SHORTHAND = "dd ... bs=512 skip=34 count=1638400"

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
    lines = text.splitlines()
    flash = [(i + 1, ln) for i, ln in enumerate(lines) if FLASH_TOKEN in ln]
    check(len(flash) == 5, f"{prefix}flash census ==5 (n={len(flash)})")
    for n, ln in flash:
        lo = max(0, n - 1 - 3)
        hi = min(len(lines), n + 3)
        gated = any(GATE_TOKEN in w for w in lines[lo:hi])
        check(gated, f"{prefix}gate within +/-3 lines of flash L{n}: {ln.strip()[:60]}")
    for token, label in IMAGE_GATES:
        check(token in text, f"{prefix}gate token: {label}")
    check(DD_EXPANDED in text, f"{prefix}dd expanded A-11 form present")
    check(DD_WRITE in text, f"{prefix}dd ESP-only write wording present")
    check(DD_SHORTHAND not in text, f"{prefix}dd shorthand absent")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    ap.add_argument("--doc", default=None)
    args = ap.parse_args()
    doc_path = ROOT / "TEST-GUIDE.md"
    if args.doc:
        doc_path = pathlib.Path(args.doc)
        if not doc_path.is_absolute():
            doc_path = (ROOT / doc_path).resolve()
    if not doc_path.exists():
        print(f"BLOCKED guide doc absent: {doc_path}")
        return 2
    text = doc_path.read_text(errors="replace")

    if args.seed:
        seed_token = IMAGE_GATES[0][0]
        if seed_token not in text:
            print(f"FAIL seed gate token not in doc: {seed_token}")
            return 1
        before = hashlib.sha256(text.encode()).hexdigest()
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-TEST-GUIDE.md"
        seeded_lines = [ln for ln in text.splitlines() if seed_token not in ln]
        seeded = "\n".join(seeded_lines) + "\n"
        seed_path.write_text(seeded)
        print(f"SEED stripped one gate line ({IMAGE_GATES[0][1]}) "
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
        except OSError:
            pass
        print(f"RESULT seed passes={passes} fails={len(fails)}")
        return 1 if fails else 0

    verify_doc(text)
    print(f"RESULT passes={passes} fails={len(fails)}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
