#!/usr/bin/env python3
"""TEST-GUIDE.md PHOTO-INTAKE pointer present.

Stdlib only. Asserts PHOTO-INTAKE token (+ full pointer line mirroring
PHONE-READY step 4) present in TEST-GUIDE.md, and PHOTO-INTAKE.md source
token present.
--seed: tmp guide copy under tmp/phase-guide16/, PHOTO-INTAKE token
stripped -> FAIL rc1. Scratch self-cleaned.
"""
import argparse, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GUIDE = ROOT / "TEST-GUIDE.md"
SOURCE = ROOT / "PHOTO-INTAKE.md"
SCRATCH = ROOT / "tmp" / "phase-guide16"
TOKEN = "PHOTO-INTAKE"
POINTER = ("Fill PHOTO-INTAKE.md (one form per flash + boot) "
           "and send it with the photo.")
CHECKS = 0
FAILS = []

def check(name, ok, detail=""):
    global CHECKS
    CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(name)
    return ok

def verify(guide_path):
    text = guide_path.read_text(errors="replace") if guide_path.is_file() else ""
    check("PHOTO-INTAKE token present in TEST-GUIDE", TOKEN in text,
          f"count={text.count(TOKEN)}")
    check("PHOTO-INTAKE pointer line present (PHONE-READY step 4 wording)",
          POINTER in text)
    check("PHOTO-INTAKE.md present", SOURCE.is_file())
    if SOURCE.is_file():
        check("PHOTO-INTAKE source token", "Fill one form per flash + boot" in SOURCE.read_text(errors="replace"))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    check("TEST-GUIDE.md present", GUIDE.is_file())
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-TEST-GUIDE.md"
        text = GUIDE.read_text(errors="replace")
        if TOKEN not in text:
            check("seed precondition guide PHOTO-INTAKE token present", False)
            seeded = text
        else:
            seeded = text.replace(TOKEN, "")
            print(f"SEED tmp={seed_path} stripped PHOTO-INTAKE token (n={text.count(TOKEN)})")
        seed_path.write_text(seeded)
        try:
            verify(seed_path)  # must FAIL on stripped-token asserts
        finally:
            seed_path.unlink(missing_ok=True)
            try:
                SCRATCH.rmdir()
            except OSError:
                pass
        print(f"RESULT {'PASS' if not FAILS else 'FAIL'} {CHECKS - len(FAILS)}/{CHECKS} seed rc1 expected={bool(FAILS)}")
        return 1 if FAILS else 0
    verify(GUIDE)
    print(f"RESULT {'PASS' if not FAILS else 'FAIL'} {CHECKS - len(FAILS)}/{CHECKS}")
    return 0 if not FAILS else 1

if __name__ == "__main__":
    sys.exit(main())
