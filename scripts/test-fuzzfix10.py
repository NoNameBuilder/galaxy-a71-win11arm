#!/usr/bin/env python3
"""FUZZFIX10 harness. Stdlib only, text tokens only.

default                 validate FUZZFIX10-AUDIT.md (+ FUZZ10 tokens) and
                        phase-fuzzfix10 logs; live spot checks (flash
                        workdir-escape refuse rc1 no Traceback + nothing
                        created; winpe truncated-GPT refuse rc1 step2 no
                        Traceback, via scratch copy vehicle). Scratch must
                        be absent at end.
<path>                  validate that audit file instead (flipped tmp copy FAILs rc1).
--seed                  write flipped-token tmp copy under tmp/phase-fuzzfix10/,
                        validate it must FAIL; exits 1 by design (run pre-cleanup,
                        then remove tmp/phase-fuzzfix10/ and rerun default for PASS).
Exit 0=PASS 1=FAIL.
"""
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fuzzfix10"
NICE = shutil.which("nice") or "/usr/bin/nice"
PY = sys.executable
NEEDLES = [
    "flash_cases=116 winpe_cases=110 total_cases=226",
    "violations_flash_cases=22 violations_winpe_cases=27 violations_total_cases=49",
    "violations_flash_cases=0 violations_winpe_cases=0 violations_total_cases=0",
    "52a994d9343713030477e2a221f1fcaa620c4e7ec549419df392f3bef0d48e3d",
    "32f918bee2ecbd1b348bcda61a674ae1a59a2acaed305f400dca62e1c9e89d3a",
    "a3621a22c7728a68e906feb7466c70a4c47776715f062d4b2fa88406f0230fcb",
    "28e593e3490e306a4cb56cef444a48ea0178189be4cd40b9c404b6571de2a848",
    "seed 20261221",
    "REHEARSAL-PASS legs=5",
    "RESULT PASS: 0 failure(s), 16 checks",
    "REHEARSAL-PASS steps=5",
    "CHECKS 30 FAILURES 0",
    "15604720fdd3302374f782443dfc13d8af26c19443710604b5fae77e64971244",
    "VERDICT VIOLATIONS-FOUND",
]
LOG_NEEDLES = {
    "logs/phase-fuzzfix10-run.log": ["violations_total_cases=49",
                                     "stub_flash_total=0",
                                     "VERDICT VIOLATIONS-FOUND"],
    "logs/phase-fuzzfix10-rerun.log": ["violations_total_cases=0",
                                       "stub_flash_total=0",
                                       "VERDICT NONE-FOUND"],
    "logs/phase-fuzzfix10-minimize.log": ["UnicodeEncodeError",
                                          "winpe missing deploy child"],
    "logs/phase-fuzzfix10-verify.log": ["flash surrogate workdir",
                                        "stub.log flash count: 0"],
    "logs/phase-fuzzfix10-baseline-flashrehearse1.log": ["RESULT PASS: 0 failure(s), 16 checks",
                                                         "stub_flash=0"],
    "logs/phase-fuzzfix10-baseline-rehearse1.log": ["CHECKS 30 FAILURES 0",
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


def run_spot(script, argv):
    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    t0 = time.monotonic()
    r = subprocess.run([NICE, "-n", "10", PY, str(script)] + argv,
                       cwd=str(ROOT), env=env, capture_output=True, text=True, timeout=10)
    return r, time.monotonic() - t0


def spot_check(fails):
    """Live: flash workdir-escape refuse; winpe truncated refuse; no Traceback."""
    try:
        # flash: workdir under real out/ must refuse rc1, create nothing
        esc = ROOT / "out" / "fz10-harness-escape"
        pre = esc.exists()
        r, dur = run_spot(ROOT / "scripts/rehearse-flash.py",
                          ["--img", str(ROOT / "out/Mu-a71-boot15-fd15.img"),
                           "--workdir", str(esc)])
        out = r.stdout + r.stderr
        print(f"spot: flash workdir-escape rc={r.returncode} dur={dur:.3f} out_head={out[:160]!r}")
        if r.returncode != 1 or "Traceback" in out or "REFUSE rc1" not in out or (esc.exists() and not pre):
            print("FAIL spot: flash workdir-escape not clean rc1 refuse")
            fails.append("spot-flash-escape")
        else:
            print("ok   spot: flash workdir-escape refuse rc1 no Traceback")
        # winpe: copy vehicle under scratch (keeps lane scratch-only), truncated GPT
        copyroot = SCRATCH / "wincopy"
        scripts = copyroot / "scripts"
        scripts.mkdir(parents=True, exist_ok=True)
        for nm in ["rehearse-winpe-deploy.py", "make-gpt.py", "deploy-winpe-pe.py",
                   "push-winpe-contents.py", "make-production-image.py"]:
            shutil.copy(ROOT / "scripts" / nm, scripts / nm)
        wd = copyroot / "tmp/phase-rehearse1/spot"
        wd.mkdir(parents=True, exist_ok=True)
        (wd / "disk.img").write_bytes(b"X" * 1500)
        r2, dur2 = run_spot(scripts / "rehearse-winpe-deploy.py", ["--workdir", str(wd)])
        out2 = r2.stdout + r2.stderr
        print(f"spot: winpe truncated rc={r2.returncode} dur={dur2:.3f} out_head={out2[:200]!r}")
        if r2.returncode != 1 or "Traceback" in out2 or "REHEARSAL-FAIL step2" not in out2:
            print("FAIL spot: winpe truncated not clean rc1 REHEARSAL-FAIL step2")
            fails.append("spot-winpe-truncated")
        else:
            print("ok   spot: winpe truncated refuse rc1 step2 no Traceback")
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
        text = read_or_fail(ROOT / "FUZZFIX10-AUDIT.md")
        if text is None:
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        flipped = text.replace("violations_total_cases=49", "violations_total_cases=0")
        # note: post-fix token line also contains =0 variants; flipping the
        # pre-fix token check is detected via the combined token string
        seed_path.write_text(flipped)
        fails = validate(seed_path.read_text(errors="replace"))
        print(f"seed: flipped violations_total_cases=49->0 in {seed_path}: rejects={len(fails)}")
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
    text = read_or_fail(ROOT / "FUZZFIX10-AUDIT.md")
    if text is None:
        return 1
    fails += validate(text)
    text10 = read_or_fail(ROOT / "FUZZ10-AUDIT.md")
    if text10 is None:
        fails.append("fuzz10-audit-missing")
    else:
        for n in ["VERDICT VIOLATIONS-FOUND", "violations_total_cases=49", "seed 20261221"]:
            if n not in text10:
                print(f"FAIL FUZZ10-AUDIT.md missing token: {n}")
                fails.append(f"fuzz10:{n[:30]}")
    flipped = text.replace("flash_cases=116", "flash_cases=115")
    if validate(flipped):
        print("ok   seed(internal): flipped flash_cases=116->115 rejected")
    else:
        print("FAIL seed(internal): flipped case-count accepted")
        fails.append("seed-internal")
    flipped2 = text.replace("violations_total_cases=49", "violations_total_cases=0")
    if validate(flipped2):
        print("ok   seed(internal): flipped violations_total_cases=49->0 rejected")
    else:
        print("FAIL seed(internal): flipped violations-total accepted")
        fails.append("seed-internal-violations")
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
