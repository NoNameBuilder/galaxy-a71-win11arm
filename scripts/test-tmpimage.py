#!/usr/bin/env python3
"""TMPIMAGE audit tokens + live bounded checks.

Stdlib only. Audit tokens: size 540104008, verdict STALE-RESIDUE,
owner IMAGE-REHEARSAL, esp.fat 536870912, cleanup quote. Live:
depth<=2 total of tmp/phase-image via getsize only (no content
reads), phase-image in tmp listdir, ASSETS3/build.sh/Makefile/
config/a71.env contain no phase-image token.
--seed: size-token flip 540104008->540104009 in tmp audit copy under
tmp/phase-tmpimage/, verify must FAIL rc1; seed copy self-cleans.
"""
import argparse, os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "TMPIMAGE-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-tmpimage"
TARGET = ROOT / "tmp" / "phase-image"
TOTAL = 540104008
CHECKS = 0
FAILS = []

def check(name, ok, detail=""):
    global CHECKS
    CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(name)
    return ok

def depthle2_total(d):
    total = 0
    for n in sorted(os.listdir(d)):
        p = d / n
        if p.is_file():
            total += os.path.getsize(p)
        elif p.is_dir():
            for s in sorted(os.listdir(p)):
                p2 = p / s
                if p2.is_file():
                    total += os.path.getsize(p2)
    return total

def verify(audit_text):
    check("size token 540104008 in audit", "540104008" in audit_text)
    check("verdict STALE-RESIDUE in audit", "STALE-RESIDUE" in audit_text)
    check("owner IMAGE-REHEARSAL token in audit", "IMAGE-REHEARSAL" in audit_text)
    check("esp.fat size 536870912 token in audit", "536870912" in audit_text)
    check("cleanup quote token in audit", "is removed at lane end; both scripts recreate it on demand" in audit_text)
    check("candidate path token in audit", "/home/signalss/galaxy-a71-win11arm/tmp/phase-image" in audit_text)
    check("tmp/phase-image present in tmp listdir", "phase-image" in os.listdir(ROOT / "tmp"))
    live = depthle2_total(TARGET) if TARGET.is_dir() else -1
    print(f"CENSUS depth<=2 total={live} expected={TOTAL}")
    check("live depth<=2 total == 540104008", live == TOTAL, f"live={live}")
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
