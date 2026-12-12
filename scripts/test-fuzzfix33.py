#!/usr/bin/env python3
"""FUZZFIX33 harness. Stdlib only, text tokens only.

default                 validate FUZZFIX33-AUDIT.md (+ FUZZ33 tokens) and
                        phase-fuzzfix33 logs; live spot checks (workdir
                        under ROOT/out/ refuse rc1 no Traceback + nothing
                        created; copyroot deploy-child-missing clean
                        REHEARSAL-FAIL step0 (loader) rc1; complete copyroot fresh chain
                        rc0 REHEARSAL-PASS steps=5, wall printed). Scratch
                        tmp/phase-fuzzfix33/ must be absent at end.
<path>                  validate that audit file instead (flipped tmp copy FAILs rc1).
--seed                  write flipped-token tmp copy under tmp/phase-fuzzfix33/,
                        validate it must FAIL; exits 1 by design (run pre-cleanup,
                        then remove tmp/phase-fuzzfix33/ and rerun default for PASS).
Exit 0=PASS 1=FAIL.
"""
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fuzzfix33"
NICE = shutil.which("nice") or "/usr/bin/nice"
PY = sys.executable
CHILDREN = ["rehearse-winpe-deploy.py", "make-gpt.py", "deploy-winpe-pe.py",
            "push-winpe-contents.py", "make-production-image.py"]
NEEDLES = [
    "cases=139 violations=10",
    "cases=139 violations=0",
    "32f918bee2ecbd1b348bcda61a674ae1a59a2acaed305f400dca62e1c9e89d3a",
    "e593f2d6e1f0800472f023a36535d2a857983a436b724cfe92516375b02edcc0",
    "d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed",
    "15604720fdd3302374f782443dfc13d8af26c19443710604b5fae77e64971244",
    "seed 20261245",
    "REHEARSAL-PASS steps=5",
    "CHECKS 30 FAILURES 0",
    "VERDICT VIOLATIONS-FOUND",
    "VERDICT NONE-FOUND",
]
LOG_NEEDLES = {
    "logs/phase-fuzzfix33-run.log": ["cases=139 violations=10",
                                     "seed 20261245",
                                     "VERDICT VIOLATIONS-FOUND"],
    "logs/phase-fuzzfix33-rerun.log": ["cases=139 violations=0",
                                       "wall_s=38.7",
                                       "VERDICT NONE-FOUND"],
    "logs/phase-fuzzfix33-minimize.log": ["G1 tilde-nosuch rc=1",
                                          "has_traceback=True",
                                          "G4 brokenlink outside_target_created=True"],
    "logs/phase-fuzzfix33-verify.log": ["workdir refused: '~nosuchuser33/x'",
                                        "image symlink escapes workdir",
                                        "G4 brokenlink outside_target_created=False"],
    "logs/phase-fuzzfix33-baseline-rehearse1.log": ["CHECKS 30 FAILURES 0",
                                                    "HARNESS-PASS",
                                                    "15604720fdd3302374f782443dfc13d8af26c19443710604b5fae77e64971244"],
}


def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]


def read_or_fail(path):
    try:
        return path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return None


def run_spot(script, argv, timeout=10):
    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    t0 = time.monotonic()
    r = subprocess.run([NICE, "-n", "10", PY, str(script)] + argv,
                       cwd=str(ROOT), env=env, capture_output=True, text=True, timeout=timeout)
    return r, time.monotonic() - t0


def col0_pass(out):
    return [ln for ln in out.splitlines() if ln.startswith("REHEARSAL-PASS")]


def spot_check(fails):
    """Live: workdir-escape refuse; child-missing clean FAIL; fresh chain rc0."""
    try:
        esc = ROOT / "out" / "f33-harness-escape"
        pre = esc.exists()
        r, dur = run_spot(ROOT / "scripts/rehearse-winpe-deploy.py",
                          ["--workdir", str(esc)])
        out = r.stdout + r.stderr
        print(f"spot: workdir-escape rc={r.returncode} dur={dur:.3f} out_head={out[:160]!r}")
        if r.returncode != 1 or "Traceback" in out or "REHEARSAL-FAIL step0" not in out or (esc.exists() and not pre):
            print("FAIL spot: workdir-escape not clean rc1 refuse")
            fails.append("spot-workdir-escape")
        else:
            print("ok   spot: workdir-escape refuse rc1 no Traceback, nothing created")

        def mcopy(name, skip=None):
            cr = SCRATCH / name
            scripts = cr / "scripts"
            scripts.mkdir(parents=True, exist_ok=True)
            for nm in CHILDREN:
                if nm != skip:
                    shutil.copy(ROOT / "scripts" / nm, scripts / nm)
            return cr, scripts

        cr_no, scr_no = mcopy("harness-nocopy", skip="deploy-winpe-pe.py")
        wd_no = cr_no / "tmp/phase-rehearse1/spotmiss"
        wd_no.mkdir(parents=True, exist_ok=True)
        r2, dur2 = run_spot(scr_no / "rehearse-winpe-deploy.py", ["--workdir", str(wd_no)])
        out2 = r2.stdout + r2.stderr
        print(f"spot: child-missing rc={r2.returncode} dur={dur2:.3f} out_head={out2[:200]!r}")
        if r2.returncode != 1 or "Traceback" in out2 or "REHEARSAL-FAIL step0" not in out2 or col0_pass(out2):
            print("FAIL spot: child-missing not clean rc1 REHEARSAL-FAIL step0")
            fails.append("spot-child-missing")
        else:
            print("ok   spot: child-missing clean REHEARSAL-FAIL step0 rc1 no Traceback no PASS token")

        cr_full, scr_full = mcopy("harness-fullcopy")
        wd_full = cr_full / "tmp/phase-rehearse1/spotfresh"
        r3, dur3 = run_spot(scr_full / "rehearse-winpe-deploy.py", ["--workdir", str(wd_full)], timeout=10)
        out3 = r3.stdout + r3.stderr
        print(f"spot: fresh-chain rc={r3.returncode} wall={dur3:.3f}s (valid-chain timeout 10s) out_tail={out3[-160:]!r}")
        if r3.returncode != 0 or "Traceback" in out3 or col0_pass(out3) != ["REHEARSAL-PASS steps=5"]:
            print("FAIL spot: fresh chain not rc0 REHEARSAL-PASS steps=5")
            fails.append("spot-fresh-chain")
        else:
            print("ok   spot: fresh chain rc0 REHEARSAL-PASS steps=5")
    except Exception as e:
        print(f"FAIL spot-check error: {e}")
        fails.append("spot-error")
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        if SCRATCH.exists():
            print(f"FAIL scratch cleanup: {SCRATCH} still exists")
            fails.append("scratch-cleanup")
        else:
            print(f"ok   scratch absent: {SCRATCH}")


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    if arg == "--seed":
        text = read_or_fail(ROOT / "FUZZFIX33-AUDIT.md")
        if text is None:
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        flipped = text.replace("cases=139 violations=10", "cases=139 violations=0", 1)
        seed_path.write_text(flipped)
        fails = validate(seed_path.read_text(errors="replace"))
        print(f"seed: flipped cases=139 violations=10->0 in {seed_path}: rejects={len(fails)}")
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
    text = read_or_fail(ROOT / "FUZZFIX33-AUDIT.md")
    if text is None:
        return 1
    fails += validate(text)
    text33 = read_or_fail(ROOT / "FUZZ33-AUDIT.md")
    if text33 is None:
        fails.append("fuzz33-audit-missing")
    else:
        for n in ["VERDICT VIOLATIONS-FOUND", "cases=139 violations=10", "seed 20261245"]:
            if n not in text33:
                print(f"FAIL FUZZ33-AUDIT.md missing token: {n}")
                fails.append(f"fuzz33:{n[:30]}")
    flipped = text.replace("cases=139 violations=10", "cases=139 violations=0", 1)
    if validate(flipped):
        print("ok   seed(internal): flipped pre-fix violations rejected")
    else:
        print("FAIL seed(internal): flipped pre-fix violations accepted")
        fails.append("seed-internal")
    flipped2 = text.replace("cases=139 violations=0", "cases=139 violations=10", 1)
    if validate(flipped2):
        print("ok   seed(internal): flipped post-fix violations rejected")
    else:
        print("FAIL seed(internal): flipped post-fix violations accepted")
        fails.append("seed-internal-rerun")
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
