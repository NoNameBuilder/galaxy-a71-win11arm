#!/usr/bin/env python3
"""TMPIMAGE audit tokens + post-TMPRM1 live bounded checks.

Stdlib only. History audit tokens: deletion size 540104008, verdict
STALE-RESIDUE, owner IMAGE-REHEARSAL, esp.fat 536870912, cleanup
promise quote, candidate path. Live post-deletion contract (TMPRM1
deleted tmp/phase-image, 540104008 B; tmp/stockxbl untouched):
tmp/phase-image ABSENT (os.path.exists False, not in tmp listdir),
tmp/stockxbl present, ASSETS3/build.sh/Makefile/config/a71.env
contain no phase-image token.
--seed: flip 540104008->540104009 in tmp audit copy under
tmp/phase-shafix31/, verify must FAIL rc1; seed copy self-cleans
and never recreates tmp/phase-image.
"""
import argparse, os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "TMPIMAGE-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-shafix31"
TARGET = ROOT / "tmp" / "phase-image"
CHECKS = 0
FAILS = []

def check(name, ok, detail=""):
    global CHECKS
    CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(name)
    return ok

def verify(audit_text):
    check("deletion-size token 540104008 in audit", "540104008" in audit_text)
    check("verdict STALE-RESIDUE in audit", "STALE-RESIDUE" in audit_text)
    check("owner IMAGE-REHEARSAL token in audit", "IMAGE-REHEARSAL" in audit_text)
    check("esp.fat size 536870912 token in audit", "536870912" in audit_text)
    check("cleanup quote token in audit", "is removed at lane end; both scripts recreate it on demand" in audit_text)
    check("candidate path token in audit", "/home/signalss/galaxy-a71-win11arm/tmp/phase-image" in audit_text)
    check("tmp/phase-image absent (os.path.exists False)", not os.path.exists(TARGET))
    check("phase-image absent in tmp listdir", "phase-image" not in os.listdir(ROOT / "tmp"))
    print(f"CENSUS phase-image exists={os.path.exists(TARGET)} expected=False deleted_size=540104008")
    check("tmp/stockxbl present (untouched)", (ROOT / "tmp" / "stockxbl").is_dir())
    for rel in ("ASSETS3-AUDIT.md", "build.sh", "Makefile", "config/a71.env"):
        p = ROOT / rel
        txt = p.read_text(errors="replace") if p.is_file() and p.stat().st_size <= 512 * 1024 else ""
        check(f"{rel} has no phase-image token", "phase-image" not in txt, rel)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.is_file() else ""
    check("TMPIMAGE-AUDIT.md present", AUDIT.is_file())
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-audit.md"
        seed_path.write_text(audit_text.replace("540104008", "540104009"))
        print(f"SEED audit copy={seed_path} flipped 540104008->540104009 (all occurrences in copy)")
        try:
            verify(seed_path.read_text(errors="replace"))  # must FAIL on size token
        finally:
            seed_path.unlink(missing_ok=True)
            try:
                SCRATCH.rmdir()
            except OSError:
                pass
        print(f"RESULT {'PASS' if not FAILS else 'FAIL'} {CHECKS - len(FAILS)}/{CHECKS} seed rc1 expected={bool(FAILS)}")
        return 1 if FAILS else 0
    verify(audit_text)
    print(f"RESULT {'PASS' if not FAILS else 'FAIL'} {CHECKS - len(FAILS)}/{CHECKS}")
    return 0 if not FAILS else 1

if __name__ == "__main__":
    sys.exit(main())
