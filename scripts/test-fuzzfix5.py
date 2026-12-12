#!/usr/bin/env python3
"""FUZZFIX5 harness. Stdlib only, text tokens only.

default                 validate FUZZFIX5-AUDIT.md + logs, live spot-checks
                        (capture --out==--img collision refuses rc1 with img
                        sha unchanged; stub PIT-GO baseline rc0 with img sha
                        unchanged; stub heimdall first in PATH, real heimdall
                        never runs, stub flash calls must stay 0),
                        scratch must be absent at end.
<path>                  validate that audit file instead (flipped tmp copy FAILs rc1).
--seed                  write flipped-token tmp copy under tmp/phase-fuzzfix5/,
                        validate it must FAIL; exits 1 by design (run pre-cleanup,
                        then remove tmp/phase-fuzzfix5/ and rerun default for PASS).
Exit 0=PASS 1=FAIL.
"""
import hashlib
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fuzzfix5"
NICE = shutil.which("nice") or "/usr/bin/nice"
BASH = shutil.which("bash") or "/usr/bin/bash"
NEEDLES = [
    "flash_cases=100 capture_cases=100 total_cases=200",
    "stub_flash_calls_total=0 stub_printpit_calls_total=74",
    "violations_flash=0 violations_capture=0 violations_total=0",
    "VERDICT NONE-FOUND",
    "REFUSE rc1: --out and --img are the same file",
    "img_sha_before=1ae8dbde614bf91c166cc4ee95bc7151839e95c34f69b5dc396f7fd6c6681c0a",
    "img_sha_after=d156fc66aa337f52ebdb4966ad4208f59da36fee3dcac8b81b951c3db95a4460",
    "scripts/capture-pit.sh:43-62",
    "549380df3cf77c5909463a4841ac230f739e6c3db5f7d40aba5730f4375d454b",
    "973f5e8a406068db029df30f1573fd74e81f604d6eacc67d9b2328436a3fc87a",
    "FLASH-CLEAN-PROVEN",
    "wall_s=7.9",
    "guard_hits=0",
    "real_files_unchanged=1",
    "seed 20261216",
    "rc_dist_capture={0: 37, 1: 18, 2: 16, 3: 12, 4: 17}",
    "RESULT PASS: 0 failure(s), 27 checks",
    "RESULT PASS: 0 failure(s), 13 checks",
]
LOG_NEEDLES = {
    "logs/phase-fuzzfix5-repro.log": ["FUZZFIX5 repro pre-fix",
                                     "REPRO R1-direct-same rc=0",
                                     "img_changed=1 stub_printpit=1 stub_flash=0",
                                     "REPRO R10-flash-pit-eq-img-junk rc=2",
                                     "img_changed=0 stub_printpit=0 stub_flash=0"],
    "logs/phase-fuzzfix5-verify.log": ["VERIFY_RESULT PASS",
                                       "V10-baseline-PIT-GO-rc0",
                                       "V11-baseline-junk-rc2"],
    "logs/phase-fuzzfix5-fuzz.log": ["flash_cases=100 capture_cases=100 total_cases=200",
                                     "stub_flash_calls_total=0 stub_printpit_calls_total=74",
                                     "violations_flash=0 violations_capture=0 violations_total=0",
                                     "VERDICT NONE-FOUND",
                                     "wall_s=7.9"],
    "logs/phase-fuzzfix5-baselines.log": ["RESULT PASS: 0 failure(s), 27 checks",
                                         "RESULT PASS: 0 failure(s), 13 checks"],
}
SPOT_STUB = """#!/usr/bin/env bash
kind=other
case "${1:-}" in
  print-pit) kind=print-pit ;;
  flash) kind=flash ;;
esac
printf 'CALL kind=%s args=%s\\n' "$kind" "$*" >> "$STUB_LOG"
if [ "$kind" = flash ]; then exit 0; fi
if [ -n "${STUB_PAYLOAD:-}" ]; then cat -- "$STUB_PAYLOAD"; fi
exit 0
"""
VALID_PIT = b"--- Entry #1 ---\nPartition Block Count: 16384\nPartition Name: BOOT\n"
REFUSE = "REFUSE rc1: --out and --img are the same file"


def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]


def read_or_fail(path):
    try:
        return path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return None


def spot_check(fails):
    """Live: collision refuses rc1 (img sha unchanged, stub never called);
    distinct out/img PIT-GO baseline rc0 (img sha unchanged, flash calls 0)."""
    spot = SCRATCH / "spotcheck"
    try:
        bindir = spot / "bin"
        bindir.mkdir(parents=True, exist_ok=True)
        stub = bindir / "heimdall"
        stub.write_text(SPOT_STUB)
        stub.chmod(0o755)
        payload = spot / "valid-pit.txt"
        payload.write_bytes(VALID_PIT)
        env = dict(os.environ)
        env["PATH"] = f"{bindir}:/usr/bin:/bin"
        env["STUB_LOG"] = str(spot / "stub.log")
        env["STUB_PAYLOAD"] = str(payload)
        env.pop("PITGO", None)
        script = str(ROOT / "scripts/capture-pit.sh")

        img = spot / "img.bin"
        img.write_bytes(b"SENTINEL-IMG-" + b"Z" * 4000)
        before = hashlib.sha256(img.read_bytes()).hexdigest()
        r = subprocess.run([NICE, "-n", "10", BASH, script, "--out", str(img), "--img", str(img)],
                           cwd=str(ROOT), env=env, capture_output=True, text=True, timeout=10)
        after = hashlib.sha256(img.read_bytes()).hexdigest()
        log = (spot / "stub.log").read_text(errors="replace") if (spot / "stub.log").exists() else ""
        print(f"spot: collision rc={r.returncode} img_sha_unchanged={int(before == after)} "
              f"stub_calls={log.count('CALL')} stub_flash_calls={log.count('kind=flash')}")
        if r.returncode != 1 or REFUSE not in (r.stdout + r.stderr) or before != after or log.count("CALL") != 0:
            print(f"FAIL spot: collision did not clean-refuse rc1 with img untouched "
                  f"(rc={r.returncode}, out_head={(r.stdout + r.stderr)[:200]!r})")
            fails.append("spot-collision")
        else:
            print("ok   spot: collision refuses rc1, img sha unchanged, stub never called")

        img2 = spot / "small.img"
        img2.write_bytes(b"\0" * 4096)
        before2 = hashlib.sha256(img2.read_bytes()).hexdigest()
        out2 = spot / "out.txt"
        r = subprocess.run([NICE, "-n", "10", BASH, script, "--out", str(out2), "--img", str(img2)],
                           cwd=str(ROOT), env=env, capture_output=True, text=True, timeout=10)
        after2 = hashlib.sha256(img2.read_bytes()).hexdigest()
        log = (spot / "stub.log").read_text(errors="replace") if (spot / "stub.log").exists() else ""
        print(f"spot: PIT-GO baseline rc={r.returncode} img_sha_unchanged={int(before2 == after2)} "
              f"stub_flash_calls={log.count('kind=flash')}")
        if r.returncode != 0 or "PIT-GO" not in r.stdout or before2 != after2 or log.count("kind=flash") != 0:
            print(f"FAIL spot: PIT-GO baseline broken (rc={r.returncode}, out_head={r.stdout[:200]!r})")
            fails.append("spot-pitgo")
        else:
            print("ok   spot: PIT-GO baseline rc0 AND img sha unchanged AND stub flash calls==0")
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
        text = read_or_fail(ROOT / "FUZZFIX5-AUDIT.md")
        if text is None:
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        flipped = text.replace("stub_flash_calls_total=0", "stub_flash_calls_total=1")
        seed_path.write_text(flipped)
        fails = validate(seed_path.read_text(errors="replace"))
        print(f"seed: flipped stub_flash_calls_total=0->1 in {seed_path}: rejects={len(fails)}")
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
    text = read_or_fail(ROOT / "FUZZFIX5-AUDIT.md")
    if text is None:
        return 1
    fails += validate(text)
    flipped = text.replace("flash_cases=100", "flash_cases=99")
    if validate(flipped):
        print("ok   seed(internal): flipped flash_cases=100->99 rejected")
    else:
        print("FAIL seed(internal): flipped case-count accepted")
        fails.append("seed-internal")
    flipped2 = text.replace("stub_flash_calls_total=0", "stub_flash_calls_total=1")
    if validate(flipped2):
        print("ok   seed(internal): flipped stub_flash_calls_total=0->1 rejected")
    else:
        print("FAIL seed(internal): flipped stub-flash-total accepted")
        fails.append("seed-internal-flash")
    flipped3 = text.replace("VERDICT NONE-FOUND", "VERDICT VIOLATIONS-FOUND")
    if validate(flipped3):
        print("ok   seed(internal): flipped verdict NONE-FOUND->VIOLATIONS-FOUND rejected")
    else:
        print("FAIL seed(internal): flipped verdict accepted")
        fails.append("seed-internal-verdict")
    flipped4 = text.replace("549380df3cf77c5909463a4841ac230f739e6c3db5f7d40aba5730f4375d454b",
                            "0000000000000000000000000000000000000000000000000000000000000000")
    if validate(flipped4):
        print("ok   seed(internal): flipped capture sha rejected")
    else:
        print("FAIL seed(internal): flipped capture sha accepted")
        fails.append("seed-internal-sha")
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
