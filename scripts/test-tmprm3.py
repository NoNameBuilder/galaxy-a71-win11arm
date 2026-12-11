#!/usr/bin/env python3
"""TMPRM3 deletion proof: 2 stale dirs absent, 171585 token.

Stdlib only. Audit tokens: 171585, 155793, 15792, candidate
paths. Live: os.path.exists(tmp/phase-sectouch)==False,
os.path.exists(tmp/phase-fvsize)==False,
tmp/phase-fd10, tmp/phase-drivers2, tmp/phase-pack10, tmp/phase-ipa exist.
--seed: creates tmp/phase-tmprm3/seedfile (re-create flip), then
asserts-absent-path on seedfile must FAIL rc1; seed cleans own seed.
"""
import argparse, os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "TMPRM3-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-tmprm3"
SEEDFILE = SCRATCH / "seedfile"
TARGETS = [ROOT / "tmp" / "phase-sectouch", ROOT / "tmp" / "phase-fvsize"]
NEIGHBORS = [ROOT / "tmp" / "phase-fd10", ROOT / "tmp" / "phase-drivers2", ROOT / "tmp" / "phase-pack10", ROOT / "tmp" / "phase-ipa"]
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
    check("TMPRM3-AUDIT.md present", AUDIT.is_file())
    check("171585 token in audit", "171585" in audit_text)
    check("155793 token in audit", "155793" in audit_text)
    check("15792 token in audit", "15792" in audit_text)
    check("phase-sectouch token in audit", "/home/signalss/galaxy-a71-win11arm/tmp/phase-sectouch" in audit_text)
    check("phase-fvsize token in audit", "/home/signalss/galaxy-a71-win11arm/tmp/phase-fvsize" in audit_text)
    for t in TARGETS:
        check(f"path absent assert os.path.exists({t.name})==False", os.path.exists(t) == False, f"exists={os.path.exists(t)}")
    for n in NEIGHBORS:
        check(f"neighbor exists {n.name}", n.exists())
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
