#!/usr/bin/env python3
"""FUZZFIX14 harness. Stdlib only, text tokens only.

default                 validate FUZZFIX14-AUDIT.md (+ FUZZ14 tokens) and
                        phase-fuzzfix14 logs; live spot checks (workdir-escape
                        refuse rc1 step0 no Traceback + nothing created;
                        child-missing deploy clean FAIL step0 rc1 no
                        Traceback via scratch copyroot vehicle; fresh chain
                        rc0 REHEARSAL-PASS steps=6). Scratch must be absent
                        at end. Harness wall is dominated by the fresh
                        chain run (~3s of the <=60s budget).
<path>                  validate that audit file instead (flipped tmp copy FAILs rc1).
--seed                  write flipped-token tmp copy under tmp/phase-fuzzfix14/,
                        validate it must FAIL; exits 1 by design (run pre-cleanup,
                        then remove tmp/phase-fuzzfix14/ and rerun default for PASS).
Exit 0=PASS 1=FAIL.
"""
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fuzzfix14"
CHAINDIR = ROOT / "tmp/phase-prod-rehearse2/fuzzfix14-harness"
NICE = shutil.which("nice") or "/usr/bin/nice"
PY = sys.executable
NEEDLES = [
    "cases=126 violations=27",
    "cases=126 violations=0",
    "rerun_wall_s=11.8",
    "6d7a5be69734a5ed4b1f5193f8aa25651ca9c93644797239c21d666a1bc63f6f",
    "8a0b79daf66310b04c2e1c2054f2333dd94d3fce29b27359dccb56b2547fd342",
    "da27d31877dcfa6f8176043e6406a4232a326cea6f9ec12a3230f43dc551df49",
    "seed 20261226",
    "REHEARSAL-PASS steps=6",
    "CHECKS 38 FAILURES 0",
    "HARNESS-PASS",
    "d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed",
    "VERDICT NONE-FOUND",
]
LOG_NEEDLES = {
    "logs/phase-fuzzfix14-run.log": ["cases=126 violations=27",
                                     "VERDICT VIOLATIONS-FOUND",
                                     "match=True"],
    "logs/phase-fuzzfix14-rerun.log": ["cases=126 violations=0",
                                       "VERDICT NONE-FOUND"],
    "logs/phase-fuzzfix14-minimize.log": ["G1 live --bogus rc=2",
                                          "UnicodeEncodeError",
                                          "G3 copyroot-nodeploy"],
    "logs/phase-fuzzfix14-verify.log": ["G1 live --bogus rc=1",
                                        "REHEARSAL-FAIL step0 rc=1 cannot import GPT parser"],
    "logs/phase-fuzzfix14-baseline-chain.log": ["REHEARSAL-PASS steps=6"],
    "logs/phase-fuzzfix14-baseline-prod-rehearse2.log": ["CHECKS 38 FAILURES 0",
                                                         "HARNESS-PASS"],
}


def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]


def read_or_fail(path):
    try:
        return path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return None


def run_spot(script, argv, timeout=30):
    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    t0 = time.monotonic()
    r = subprocess.run([NICE, "-n", "10", PY, str(script)] + argv,
                       cwd=str(ROOT), env=env, capture_output=True, text=True, timeout=timeout)
    return r, time.monotonic() - t0


def spot_check(fails):
    """Live: workdir-escape refuse; child-missing clean FAIL; fresh chain PASS."""
    try:
        # workdir-escape: real out/ probe must refuse rc1 step0, create nothing
        esc = ROOT / "out" / "fz14-harness-escape"
        pre = esc.exists()
        r, dur = run_spot(ROOT / "scripts/rehearse-production.py",
                          ["--workdir", str(esc)])
        out = r.stdout + r.stderr
        print(f"spot: workdir-escape rc={r.returncode} dur={dur:.3f} out_head={out[:160]!r}")
        if r.returncode != 1 or "Traceback" in out or "REHEARSAL-FAIL step0" not in out or (esc.exists() and not pre):
            print("FAIL spot: workdir-escape not clean rc1 step0 refuse")
            fails.append("spot-workdir-escape")
        else:
            print("ok   spot: workdir-escape refuse rc1 step0 no Traceback")
        # child-missing: copyroot vehicle under lane scratch. Children resolve
        # via the script's own SCRIPTS path (find_root on __file__), so PATH
        # manipulation cannot hide them; omit deploy-winpe-pe.py from the copy.
        copyroot = SCRATCH / "copyroot"
        scripts = copyroot / "scripts"
        scripts.mkdir(parents=True, exist_ok=True)
        for nm in ["rehearse-production.py", "make-gpt.py", "make-production-image.py",
                   "push-winpe-contents.py"]:
            shutil.copy(ROOT / "scripts" / nm, scripts / nm)
        wd = copyroot / "tmp/phase-prod-rehearse2/spot"
        r2, dur2 = run_spot(scripts / "rehearse-production.py", ["--workdir", str(wd)])
        out2 = r2.stdout + r2.stderr
        print(f"spot: child-missing rc={r2.returncode} dur={dur2:.3f} out_head={out2[:200]!r}")
        if r2.returncode != 1 or "Traceback" in out2 or "REHEARSAL-FAIL step0" not in out2 or "cannot import GPT parser" not in out2:
            print("FAIL spot: child-missing not clean rc1 step0 FAIL")
            fails.append("spot-child-missing")
        else:
            print("ok   spot: child-missing clean FAIL step0 rc1 no Traceback")
        # fresh chain: live script, designated scratch, rc0 PASS token (slow spot, ~3s)
        shutil.rmtree(CHAINDIR, ignore_errors=True)
        r3, dur3 = run_spot(ROOT / "scripts/rehearse-production.py",
                            ["--workdir", str(CHAINDIR)], timeout=55)
        out3 = r3.stdout + r3.stderr
        print(f"spot: fresh-chain rc={r3.returncode} dur={dur3:.3f} tail={out3[-160:]!r}")
        if r3.returncode != 0 or "Traceback" in out3 or "REHEARSAL-PASS steps=6" not in out3:
            print("FAIL spot: fresh chain not rc0 REHEARSAL-PASS steps=6")
            fails.append("spot-fresh-chain")
        else:
            print("ok   spot: fresh chain rc0 REHEARSAL-PASS steps=6 no Traceback")
        shutil.rmtree(CHAINDIR, ignore_errors=True)
    except Exception as e:
        print(f"FAIL spot-check error: {e}")
        fails.append("spot-error")
    finally:
        shutil.rmtree(CHAINDIR, ignore_errors=True)
        shutil.rmtree(SCRATCH, ignore_errors=True)
        if SCRATCH.exists():
            print(f"FAIL scratch cleanup: {SCRATCH} still exists")
            fails.append("scratch-cleanup")
        else:
            print(f"ok   scratch absent: {SCRATCH}")
        if CHAINDIR.exists():
            print(f"FAIL chaindir cleanup: {CHAINDIR} still exists")
            fails.append("chaindir-cleanup")


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    if arg == "--seed":
        text = read_or_fail(ROOT / "FUZZFIX14-AUDIT.md")
        if text is None:
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        flipped = text.replace("cases=126 violations=27", "cases=126 violations=0")
        seed_path.write_text(flipped)
        fails = validate(seed_path.read_text(errors="replace"))
        print(f"seed: flipped cases=126 violations=27->0 in {seed_path}: rejects={len(fails)}")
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
    text = read_or_fail(ROOT / "FUZZFIX14-AUDIT.md")
    if text is None:
        return 1
    fails += validate(text)
    text14 = read_or_fail(ROOT / "FUZZ14-AUDIT.md")
    if text14 is None:
        fails.append("fuzz14-audit-missing")
    else:
        for n in ["VERDICT VIOLATIONS-FOUND", "cases=126 violations=27", "seed 20261226"]:
            if n not in text14:
                print(f"FAIL FUZZ14-AUDIT.md missing token: {n}")
                fails.append(f"fuzz14:{n[:30]}")
    flipped = text.replace("cases=126 violations=27", "cases=126 violations=0")
    if validate(flipped):
        print("ok   seed(internal): flipped violations=27->0 rejected")
    else:
        print("FAIL seed(internal): flipped pre-fix counts accepted")
        fails.append("seed-internal")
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
