#!/usr/bin/env python3
"""TMPRM1 deletion proof: phase-image absent, stale size token.

Stdlib only. Audit tokens: 540104008, STALE-RESIDUE, candidate path,
esp.fat 536870912. Live: os.path.exists(tmp/phase-image) is False,
tmp/stockxbl exists.
--seed: creates tmp/phase-tmprm1/seedfile (re-create flip), then
asserts-absent-path on seedfile must FAIL rc1; seed cleans own seed.
"""
import argparse, os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "TMPRM1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-tmprm1"
TARGET = ROOT / "tmp" / "phase-image"
SEEDFILE = SCRATCH / "seedfile"
CHECKS = 0
FAILS = []

def check(name, ok, detail=""):
    global CHECKS
    CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(name)
    return ok

def verify(audit_text, seed_mode=False):
    check("TMPRM1-AUDIT.md present", AUDIT.is_file())
    check("540104008 token in audit", "540104008" in audit_text)
    check("STALE-RESIDUE token in audit", "STALE-RESIDUE" in audit_text)
    check("candidate path token in audit", "/home/signalss/galaxy-a71-win11arm/tmp/phase-image" in audit_text)
    check("esp.fat 536870912 token in audit", "536870912" in audit_text)
    check("path absent assert os.path.exists(phase-image)==False", os.path.exists(TARGET) == False, f"exists={os.path.exists(TARGET)}")
    check("tmp/stockxbl exists untouched", (ROOT / "tmp" / "stockxbl").exists())
    if seed_mode:
        check("seedfile absent assert (seed flip)", os.path.exists(SEEDFILE) == False, f"exists={os.path.exists(SEEDFILE)}")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.is_file() else ""
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        SEEDFILE.write_text("seed\n")
        print(f"SEED created {SEEDFILE} (re-create flip)")
        try:
            verify(audit_text, seed_mode=True)  # must FAIL on seedfile absent assert
        finally:
            SEEDFILE.unlink(missing_ok=True)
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
