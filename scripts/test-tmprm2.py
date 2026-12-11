#!/usr/bin/env python3
"""TMPRM2 deletion proof: 3 stale dirs absent, 255331 token.

Stdlib only. Audit tokens: 255331, 161718, 77821, 15792, candidate
paths. Live: os.path.exists(tmp/phase-prodimg2)==False,
os.path.exists(tmp/phase-vendrv)==False, os.path.exists(tmp/phase-fd9)==False,
tmp/stockxbl exists.
--seed: creates tmp/phase-tmprm2/seedfile (re-create flip), then
asserts-absent-path on seedfile must FAIL rc1; seed cleans own seed.
"""
import argparse, os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "TMPRM2-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-tmprm2"
SEEDFILE = SCRATCH / "seedfile"
TARGETS = [ROOT / "tmp" / "phase-prodimg2", ROOT / "tmp" / "phase-vendrv", ROOT / "tmp" / "phase-fd9"]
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
    check("TMPRM2-AUDIT.md present", AUDIT.is_file())
    check("255331 token in audit", "255331" in audit_text)
    check("161718 token in audit", "161718" in audit_text)
    check("77821 token in audit", "77821" in audit_text)
    check("15792 token in audit", "15792" in audit_text)
    check("phase-prodimg2 token in audit", "/home/signalss/galaxy-a71-win11arm/tmp/phase-prodimg2" in audit_text)
    check("phase-vendrv token in audit", "/home/signalss/galaxy-a71-win11arm/tmp/phase-vendrv" in audit_text)
    check("phase-fd9 token in audit", "/home/signalss/galaxy-a71-win11arm/tmp/phase-fd9" in audit_text)
    for t in TARGETS:
        check(f"path absent assert os.path.exists({t.name})==False", os.path.exists(t) == False, f"exists={os.path.exists(t)}")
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
