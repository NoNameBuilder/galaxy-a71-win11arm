#!/usr/bin/env python3
"""TMPRM4 deletion proof: R1-R8 absent, mu kept, 347161698 token.

Stdlib only. Audit tokens: 347161698, each deleted name/path/size,
mu_basecore-89034cbb, mu_basecore-8f10084c, board prefix e2485a67.
Live: each deleted lexists==False, mu_basecore-89034cbb present
isdir-not-link, mu_basecore-8f10084c islink readlink==mu_basecore-89034cbb,
board sha256 prefix==e2485a67.
--seed: creates tmp/phase-tmprm4/seedfile (own-scratch flip), then
asserts-absent on seedfile must FAIL rc1; seed cleans own seed.
"""
import argparse, hashlib, os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "TMPRM4-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-tmprm4"
SEEDFILE = SCRATCH / "seedfile"
FEEDS = Path("/home/signalss/a71/UniXNU/out/feeds")
BOARD = Path("/home/signalss/a71/UniXNU-sweet/board.toml")
DELETED = [
    ("corecrypto-2023-5ef10490", "237191824"),
    ("xnu-0b4b910d", "92560217"),
    ("IOStorageFamily-ad2e13e0", "10622991"),
    ("libdispatch-50d3508d", "3693722"),
    ("libpthread-67dc7894", "1490446"),
    ("AvailabilityVersions-1c8ff76f", "813839"),
    ("libplatform-08d11127", "761207"),
    ("UniXNU-sm8550-common-3394c251", "27452"),
]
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
    check("TMPRM4-AUDIT.md present", AUDIT.is_file())
    check("347161698 token in audit", "347161698" in audit_text)
    check("mu_basecore-89034cbb token in audit", "mu_basecore-89034cbb" in audit_text)
    check("mu_basecore-8f10084c token in audit", "mu_basecore-8f10084c" in audit_text)
    check("board prefix e2485a67 token in audit", "e2485a67" in audit_text)
    for name, size in DELETED:
        check(f"{name} token in audit", name in audit_text)
        check(f"{name} size {size} token in audit", size in audit_text)
        check(f"{name} fullpath token in audit", f"/home/signalss/a71/UniXNU/out/feeds/{name}" in audit_text)
    for name, _ in DELETED:
        p = FEEDS / name
        check(f"deleted absent lexists({name})==False", os.path.lexists(p) == False, f"lexists={os.path.lexists(p)}")
    mu = FEEDS / "mu_basecore-89034cbb"
    check("mu_basecore-89034cbb present assert isdir-not-link", mu.is_dir() and not mu.is_symlink())
    link = FEEDS / "mu_basecore-8f10084c"
    check("mu_basecore-8f10084c symlink lexists assert", os.path.lexists(link))
    check("mu_basecore-8f10084c readlink==mu_basecore-89034cbb assert",
          link.is_symlink() and os.readlink(link) == "mu_basecore-89034cbb",
          f"readlink={os.readlink(link) if link.is_symlink() else '-'}")
    if BOARD.is_file():
        prefix = hashlib.sha256(BOARD.read_bytes()).hexdigest()[:8]
        check("board prefix==e2485a67 assert", prefix == "e2485a67", f"prefix={prefix}")
    else:
        check("board prefix==e2485a67 assert", False, "board absent")
    if seed_mode:
        check("seedfile absent assert (seed flip)", os.path.lexists(SEEDFILE) == False, f"lexists={os.path.lexists(SEEDFILE)}")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.is_file() else ""
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        SEEDFILE.write_text("seed\n")
        print(f"SEED created {SEEDFILE} (own-scratch flip)")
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
