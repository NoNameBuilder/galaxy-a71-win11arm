#!/usr/bin/env python3
"""GUIDE31 harness (stdlib only).

Asserts every STOCK-READY.md `heimdall flash --BOOT` line has a
`<= BOOT` gate token within +/-3 lines, and the two GUIDE31 gate
lines added above the former SAFETY1 A-9/A-10 lines (bisect flash,
stock boot-only pattern) are present verbatim.

Usage: python3 scripts/test-guide31.py [--seed] [--doc PATH]
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
--seed: strip the bisect gate line in a tmp/phase-guide31/ copy,
verify copy -> FAIL rc1 expected, production doc untouched,
seed copy + scratch self-cleaned.
"""
import argparse
import hashlib
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-guide31"
GATE_TOKEN = "≤ BOOT"
FLASH_TOKEN = "heimdall flash --BOOT"

GATES = [
    ("Gate: bisect img 1517568 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).",
     "bisect gate (A-9, above L11 flash)"),
    ("Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP — do not flash (after external decompression; same-session print-pit/pit-parse).",
     "stock gate (A-10, above L38 flash)"),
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
    lines = text.splitlines()
    flash = [(i + 1, ln) for i, ln in enumerate(lines) if FLASH_TOKEN in ln]
    check(len(flash) == 2, f"{prefix}flash census ==2 (n={len(flash)})")
    for n, ln in flash:
        lo = max(0, n - 1 - 3)
        hi = min(len(lines), n + 3)
        gated = any(GATE_TOKEN in w for w in lines[lo:hi])
        check(gated, f"{prefix}gate within +/-3 lines of flash L{n}: {ln.strip()[:60]}")
    for token, label in GATES:
        check(token in text, f"{prefix}gate token: {label}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    ap.add_argument("--doc", default=None)
    args = ap.parse_args()
    doc_path = ROOT / "STOCK-READY.md"
    if args.doc:
        doc_path = pathlib.Path(args.doc)
        if not doc_path.is_absolute():
            doc_path = (ROOT / doc_path).resolve()
    if not doc_path.exists():
        print(f"BLOCKED stock doc absent: {doc_path}")
        return 2
    text = doc_path.read_text(errors="replace")

    if args.seed:
        seed_token = GATES[0][0]
        if seed_token not in text:
            print(f"FAIL seed gate token not in doc: {seed_token}")
            return 1
        before = hashlib.sha256(text.encode()).hexdigest()
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-STOCK-READY.md"
        seeded_lines = [ln for ln in text.splitlines() if seed_token not in ln]
        seeded = "\n".join(seeded_lines) + "\n"
        seed_path.write_text(seeded)
        print(f"SEED stripped one gate line ({GATES[0][1]}) "
              f"in {seed_path.relative_to(ROOT)}")
        verify_doc(seeded, prefix="seed:")
        prod = ROOT / "STOCK-READY.md"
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
