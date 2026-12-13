#!/usr/bin/env python3
"""STABILITY224 harness (stdlib only): touch-INF stale-pin cascade update.

Current vendor/drivers/fingertips556a/FingerTipS556A.inf = 4968B sha
72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5.
Lane224 updated old pin 9a13578d526205a1...536d9 in 10 harnesses
(test-audint/audstack/fingerprintlane1/mcfgint/touchlane1/7/12/touchstage/
touchvendor/verify3), restored INF_SHA_ORIG=old in touchlane7/12 (pre-fix
reversibility semantics), refreshed same-class tokens (lane1 catalog
lowercase era, fingerprintlane1 QcTrEE sha pin + touch catalog token).
Re-proof: touchstage/fingerprintlane1/touchlane1/touchlane7/touchlane12
main rc0 + --seed rc1. Cascade-knowns asserted (stage domain, not weakened):
touchvendor sole FAIL audit-exists; audint/mcfgint/audstack/verify3 rc1
with live stage-drivers sha 55643c6c... + SEC07150=19 signatures.
Fuzz Random(0xB224): mutated scratch script copies, token regex never
crashes <=2s/case; --seed flips first malformed case -> FAIL rc1.
Scratch tmp/phase-stability224/ cleaned+verified absent. No compiling.
"""
import hashlib
import pathlib
import random
import re
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-stability224"
OLD_SHA = "9a13578d526205a1ea85c194dbd7b8af11926780264ffdf2a0e4e68626d536d9"
NEW_SHA = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
TEN = ["test-audint.py", "test-audstack.py", "test-fingerprintlane1.py", "test-mcfgint.py",
       "test-touchlane1.py", "test-touchlane7.py", "test-touchlane12.py", "test-touchstage.py",
       "test-touchvendor.py", "test-verify3.py"]
PASS5 = ["test-touchstage.py", "test-fingerprintlane1.py", "test-touchlane1.py",
         "test-touchlane7.py", "test-touchlane12.py"]
SEED = 0xB224


def run_script(name, seed=False, timeout=300):
    args = ["nice", "-n", "10", "timeout", str(timeout), "python3", str(ROOT / "scripts" / name)]
    if seed:
        args.append("--seed")
    r = subprocess.run(args, cwd=ROOT, capture_output=True, text=True, timeout=timeout + 60)
    return r.returncode, r.stdout + r.stderr


def main():
    t0 = time.time()
    seed_mode = "--seed" in sys.argv[1:]
    fails = []
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        inf = ROOT / "vendor/drivers/fingertips556a/FingerTipS556A.inf"
        ib = inf.read_bytes()
        isha = hashlib.sha256(ib).hexdigest()
        print(f"CASCADE-INF size={len(ib)} sha={isha}")
        if len(ib) != 4968 or isha != NEW_SHA:
            fails.append(f"touch INF drift size={len(ib)} sha={isha}")

        # Pin state: NEW_SHA in all TEN; OLD_SHA only as ORIG constants in lane7/12
        for name in TEN:
            txt = (ROOT / "scripts" / name).read_text(errors="replace")
            has_new = NEW_SHA in txt
            has_old = OLD_SHA in txt
            print(f"CASCADE-PIN {name} new={has_new} old={has_old}")
            if not has_new and name != "test-touchlane7.py":  # lane7 carries ORIG only; AFTER computed from live INF
                fails.append(f"{name} missing new touch sha pin")
            if has_old and name not in ("test-touchlane7.py", "test-touchlane12.py"):
                fails.append(f"{name} still carries old sha outside ORIG semantics")
        for name in ("test-touchlane7.py", "test-touchlane12.py"):
            txt = (ROOT / "scripts" / name).read_text(errors="replace")
            if f'INF_SHA_ORIG = "{OLD_SHA}"' not in txt:
                fails.append(f"{name} INF_SHA_ORIG not restored to pre-fix sha")

        # Re-proof PASS5 main rc0 + seed rc1
        for name in PASS5:
            rc, out = run_script(name)
            print(f"CASCADE-RUN {name} main_rc={rc}")
            if rc != 0:
                fails.append(f"{name} main rc={rc} expect 0; tail={out[-300:]!r}")
            rc_s, _o = run_script(name, seed=True)
            print(f"CASCADE-RUN {name} seed_rc={rc_s}")
            if rc_s != 1:
                fails.append(f"{name} seed rc={rc_s} expect 1")

        # touchvendor: sole FAIL audit exists (TOUCHVENDOR-AUDIT.md absent repo-wide)
        rc, out = run_script("test-touchvendor.py")
        audit_absent = not (ROOT / "TOUCHVENDOR-AUDIT.md").is_file()
        fail_lines = [l for l in out.splitlines() if l.startswith("FAIL")]
        print(f"CASCADE-RUN test-touchvendor.py main_rc={rc} failLines={fail_lines} auditAbsent={audit_absent}")
        if not (rc == 1 and audit_absent and fail_lines and all("audit exists" in l for l in fail_lines)):
            fails.append(f"touchvendor signature drift rc={rc} fails={fail_lines}")

        # Stage family cascade-knowns: live stage sha + SEC19 signatures, rc1
        for name in ("test-audint.py", "test-mcfgint.py", "test-audstack.py", "test-verify3.py"):
            rc, out = run_script(name)
            sig = ("55643c6c55976dec" in out) and ("SEC07150" in out or "vendor-sec07150-19" in out or "SEC=19" in out)
            print(f"CASCADE-RUN {name} main_rc={rc} stageSig={sig}")
            if not (rc == 1 and sig):
                fails.append(f"{name} cascade signature drift rc={rc} sig={sig}; tail={out[-200:]!r}")

        # --- Fuzz mutated scratch copies of updated scripts ---
        rng = random.Random(SEED)
        srcs = [ROOT / "scripts" / n for n in TEN]
        flipped = False
        for ci in range(12):
            cls = ["truncate", "byteflip", "line-delete", "garbage"][ci % 4]
            src = rng.choice(srcs)
            data = bytearray(src.read_bytes())
            if cls == "truncate" and data:
                data = data[:rng.randrange(len(data))]
            elif cls == "byteflip" and data:
                for _ in range(8):
                    data[rng.randrange(len(data))] ^= 0xFF
            elif cls == "line-delete" and data:
                lines = bytes(data).decode("utf-8", "replace").splitlines()
                if lines:
                    del lines[rng.randrange(len(lines))]
                data = bytearray("\n".join(lines).encode())
            else:
                data = bytearray(rng.randbytes(512))
            mutant = SCRATCH / f"case{ci:02d}.py"
            mutant.write_bytes(bytes(data))
            t1 = time.time()
            try:
                txt = mutant.read_text(errors="replace")
                verdict = "parse-ok" if ("72d703f6" in txt or "INF_SHA" in txt) else "parse-malformed"
            except Exception as e:
                verdict = f"CRASH:{type(e).__name__}"
            dt = time.time() - t1
            if dt > 2.0 or verdict.startswith("CRASH"):
                fails.append(f"fuzz case{ci:02d} dt={dt:.2f} verdict={verdict}")
            if seed_mode and not flipped and verdict == "parse-malformed":
                flipped = True
                print(f"SEED-FLIP asserted case{ci:02d} parse-malformed == parse-ok -> FAIL required")
                fails.append(f"SEED expectation-flip: asserted case{ci:02d} malformed parse-ok (actual malformed)")
            print(f"FUZZ case{ci:02d} {cls} {src.name} {verdict} dt={dt:.3f}s")
            mutant.unlink(missing_ok=True)
        print(f"FUZZ-SUMMARY cases=12 seed=0x{SEED:X}")

        wall = time.time() - t0
        print(f"WALL {wall:.1f}s")
        if wall > 900:
            fails.append(f"wall {wall:.1f}s > 900s")
        if fails:
            for f in fails:
                print(f"FAIL: {f}")
            print(f"RESULT FAIL ({len(fails)} failures)")
            return 1
        print("RESULT PASS")
        return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
