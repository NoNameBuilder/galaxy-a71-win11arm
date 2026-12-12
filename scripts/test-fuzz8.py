#!/usr/bin/env python3
"""FUZZ8 harness. Stdlib only, text tokens only.

default                 validate FUZZ8-AUDIT.md + logs, live spot-check
                        (prodimg iso-absent rc1 no Traceback; fetcher
                        non-allowlist refuse instant rc1), scratch must
                        be absent at end.
<path>                  validate that audit file instead (flipped tmp copy FAILs rc1).
--seed                  write flipped-token tmp copy under tmp/phase-fuzz8/,
                        validate it must FAIL; exits 1 by design (run pre-cleanup,
                        then remove tmp/phase-fuzz8/ and rerun default for PASS).
Exit 0=PASS 1=FAIL.
"""
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fuzz8"
NICE = shutil.which("nice") or "/usr/bin/nice"
PY = sys.executable
NEEDLES = [
    "prodimg_cases=152 fetch_cases=107 total_cases=259",
    "violations_prodimg_cases=20 violations_fetch_cases=1 violations_total_cases=21",
    "VERDICT VIOLATIONS-FOUND",
    "fuzz_cases_wall_s=24.7",
    "guard_hits=4",
    "real_files_unchanged=1",
    "seed 20261219",
    "MINIMIZED root=prodimg:rc_out_of_contract subkind=invalid_int",
    "MINIMIZED root=fetch:traceback first=fetch#102",
    "2d2d6f75741f746d702f70686173652d66757a7a382f6d696e2e696d671f2d2d73697a652d62797465731f616263",
    "35874ee45b97448002ce4149ad32626e56b38a0c2147216ac5b90bd23fdf1160",
    "30f3ef4aaf580828bb227b296e23d0fe7dfc4b0c0cf3d6cc8cc55c65d183da36",
    "ValueError: Invalid IPv6 URL",
]
LOG_NEEDLES = {
    "logs/phase-fuzz8-run.log": ["prodimg_cases=152 fetch_cases=107 total_cases=259",
                                 "guard_hits=4 execute_rc0=0",
                                 "VERDICT VIOLATIONS-FOUND",
                                 "fuzz_cases_wall_s=24.7"],
    "logs/phase-fuzz8-minimize.log": ["MINIMIZED root=fetch:traceback first=fetch#102",
                                      "corrected_tally violations_prodimg_cases=20",
                                      "ValueError: Invalid IPv6 URL"],
}


def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]


def read_or_fail(path):
    try:
        return path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return None


def run_spot(script, argv, env_extra=None):
    env = dict(os.environ)
    env.pop("WIN11ARM_ISO", None)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    if env_extra:
        env.update(env_extra)
    t0 = time.monotonic()
    r = subprocess.run([NICE, "-n", "10", PY, str(script)] + argv,
                       cwd=str(ROOT), env=env, capture_output=True, text=True, timeout=10)
    return r, time.monotonic() - t0


def spot_check(fails):
    """Live: prodimg iso-absent rc1 no Traceback; fetcher evil host refuses instant."""
    spot = SCRATCH / "spotcheck"
    try:
        spot.mkdir(parents=True, exist_ok=True)
        r, dur = run_spot(ROOT / "scripts/make-production-image.py",
                          ["--iso", str(spot / "missing.iso"), "--out", str(spot / "out.img")])
        out = r.stdout + r.stderr
        print(f"spot: prodimg iso-absent rc={r.returncode} dur={dur:.3f} out_head={out[:120]!r}")
        if r.returncode != 1 or "Traceback" in out or "FAIL" not in out:
            print(f"FAIL spot: prodimg iso-absent not clean rc1 (rc={r.returncode})")
            fails.append("spot-prodimg")
        else:
            print("ok   spot: prodimg iso-absent rc1 no Traceback")
        tok = "CP_A715FXXSBDXB1"
        r2, dur2 = run_spot(ROOT / "scripts/fetch-stock-cp-csc.py",
                            ["--url", f"https://evil.com/x/{tok}_f.zip",
                             "--out", str(spot / f"out_{tok}.zip"),
                             "--token", tok, "--member-regex", ".*"])
        out2 = r2.stdout + r2.stderr
        print(f"spot: fetch non-allowlist rc={r2.returncode} dur={dur2:.3f} out_head={out2[:120]!r}")
        if r2.returncode != 1 or "not in allowlist" not in out2 or "Traceback" in out2 or dur2 >= 1.0:
            print("FAIL spot: fetcher non-allowlist did not refuse instant rc1")
            fails.append("spot-fetch")
        else:
            print("ok   spot: fetcher non-allowlist refuse instant rc1")
    except Exception as e:
        print(f"FAIL spot-check error: {e}")
        fails.append("spot-error")
    finally:
        shutil.rmtree(spot, ignore_errors=True)
        try:
            SCRATCH.rmdir()  # only succeeds if empty (post-cleanup state)
        except OSError:
            pass


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    if arg == "--seed":
        text = read_or_fail(ROOT / "FUZZ8-AUDIT.md")
        if text is None:
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        flipped = text.replace("violations_total_cases=21", "violations_total_cases=0")
        seed_path.write_text(flipped)
        fails = validate(seed_path.read_text(errors="replace"))
        print(f"seed: flipped violations_total_cases=21->0 in {seed_path}: rejects={len(fails)}")
        for f in fails:
            print(f"  {f}")
        print("RESULT FAIL (seed, expected)" if fails else "RESULT FAIL (seed): flip NOT detected")
        return 1
    if arg:
        path = Path(arg)
        text = read_or_fail(path)
        if text is None:
            return 1
        fails = validate(text)
        for f in fails:
            print(f"FAIL {f}")
        print("PASS" if not fails else "FAIL")
        return 0 if not fails else 1

    fails = []
    text = read_or_fail(ROOT / "FUZZ8-AUDIT.md")
    if text is None:
        return 1
    fails += validate(text)
    flipped = text.replace("prodimg_cases=152", "prodimg_cases=151")
    if validate(flipped):
        print("ok   seed(internal): flipped prodimg_cases=152->151 rejected")
    else:
        print("FAIL seed(internal): flipped case-count accepted")
        fails.append("seed-internal")
    flipped2 = text.replace("violations_total_cases=21", "violations_total_cases=0")
    if validate(flipped2):
        print("ok   seed(internal): flipped violations_total_cases=21->0 rejected")
    else:
        print("FAIL seed(internal): flipped violations-total accepted")
        fails.append("seed-internal-violations")
    flipped3 = text.replace("VERDICT VIOLATIONS-FOUND", "VERDICT NONE-FOUND")
    if validate(flipped3):
        print("ok   seed(internal): flipped verdict VIOLATIONS-FOUND->NONE-FOUND rejected")
    else:
        print("FAIL seed(internal): flipped verdict accepted")
        fails.append("seed-internal-verdict")
    for rel, needles in LOG_NEEDLES.items():
        lt = read_or_fail(ROOT / rel)
        if lt is None:
            fails.append(f"log-missing:{rel}")
            continue
        for n in needles:
            if n not in lt:
                print(f"FAIL missing log token in {rel}: {n[:80]}")
                fails.append(f"log:{rel}:{n[:40]}")
    preexisting = SCRATCH.exists() and any(SCRATCH.iterdir())
    if preexisting:
        print(f"FAIL scratch still present: {SCRATCH} (cleanup pending; remove it, then rerun)")
        fails.append("scratch-present")
    else:
        spot_check(fails)
        if SCRATCH.exists():
            print(f"FAIL scratch still present after spot-check cleanup: {SCRATCH}")
            fails.append("scratch-present-after-spot")
        else:
            print(f"ok   scratch absent: {SCRATCH}")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
