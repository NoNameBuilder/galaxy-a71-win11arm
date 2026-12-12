#!/usr/bin/env python3
"""FUZZ5 harness. Stdlib only, text tokens only.

default                 validate FUZZ5-AUDIT.md + logs, live spot-check
                        (junk-pit dry-run refuses rc2 AND stub flash calls==0;
                        stub heimdall first in PATH, real heimdall never runs),
                        scratch must be absent at end.
<path>                  validate that audit file instead (flipped tmp copy FAILs rc1).
--seed                  write flipped-token tmp copy under tmp/phase-fuzz5/,
                        validate it must FAIL; exits 1 by design (run pre-cleanup,
                        then remove tmp/phase-fuzz5/ and rerun default for PASS).
Exit 0=PASS 1=FAIL.
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fuzz5"
NICE = shutil.which("nice") or "/usr/bin/nice"
BASH = shutil.which("bash") or "/bin/bash"
NEEDLES = [
    "flash_cases=100 capture_cases=100 total_cases=200",
    "stub_flash_calls_total=0 stub_printpit_calls_total=80",
    "violations_flash=0 violations_capture=6 violations_total=6",
    "VERDICT VIOLATIONS-FOUND",
    "case capture#037 kind=same_path_out_eq_img_missing_img rc=0 why=img_changed",
    "case capture#040 kind=same_path_out_eq_img rc=0 why=img_changed",
    "case capture#072 kind=same_path_out_eq_img rc=4 why=img_changed",
    "case capture#076 kind=same_path_symlink_out_to_img rc=0 why=img_changed",
    "case capture#080 kind=same_path_out_eq_img rc=4 why=img_changed",
    "case capture#085 kind=same_path_out_eq_img rc=2 why=img_changed",
    "scripts/capture-pit.sh:56",
    "fuzz_cases_wall_s=7.2",
    "total_wall_s=7.3",
    "guard_hits=1",
    "real_files_unchanged=1",
    "seed 20261216",
    "MINIMIZED capture#037 root=capture:img_changed",
]
LOG_NEEDLES = {
    "logs/phase-fuzz5-run.log": ["flash_cases=100 capture_cases=100 total_cases=200",
                                 "stub_flash_calls_total=0 stub_printpit_calls_total=80",
                                 "violations_flash=0 violations_capture=6 violations_total=6",
                                 "VERDICT VIOLATIONS-FOUND",
                                 "wall_s=7.2"],
    "logs/phase-fuzz5-minimize.log": ["MINIMIZED capture#037 root=capture:img_changed",
                                      "total_wall_s=7.3"],
}
SPOT_STUB = """#!/usr/bin/env bash
kind=other
case "${1:-}" in
  print-pit) kind=print-pit ;;
  flash) kind=flash ;;
esac
printf 'CALL kind=%s args=%s\\n' "$kind" "$*" >> "$STUB_LOG"
echo "stub-heimdall: $*"
exit 0
"""


def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]


def read_or_fail(path):
    try:
        return path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return None


def spot_check(fails):
    """Live: junk-pit dry-run must refuse rc2 with zero stub flash calls."""
    spot = SCRATCH / "spotcheck"
    try:
        bindir = spot / "bin"
        bindir.mkdir(parents=True, exist_ok=True)
        stub = bindir / "heimdall"
        stub.write_text(SPOT_STUB)
        stub.chmod(0o755)
        (spot / "small.img").write_bytes(b"\0" * 4096)
        (spot / "junk-pit.txt").write_bytes(
            b"Heimdall v2.2.2\nERROR: Protocol initialisation failed!\n" + b"x" * 300)
        env = dict(os.environ)
        env["PATH"] = f"{bindir}:/usr/bin:/bin"
        env["STUB_LOG"] = str(spot / "stub.log")
        env.pop("PITGO", None)
        r = subprocess.run(
            [NICE, "-n", "10", BASH, str(ROOT / "scripts/flash-a71-boot.sh"),
             str(spot / "small.img"), "--pit", str(spot / "junk-pit.txt")],
            cwd=str(ROOT), env=env, capture_output=True, text=True, timeout=10)
        out = r.stdout + r.stderr
        log = (spot / "stub.log").read_text(errors="replace") if (spot / "stub.log").exists() else ""
        flash_calls = log.count("kind=flash")
        print(f"spot: junk-pit dry-run rc={r.returncode} stub_calls={log.count('CALL')} stub_flash_calls={flash_calls}")
        if r.returncode != 2 or "REFUSE rc2" not in out:
            print(f"FAIL spot: junk-pit dry-run did not refuse rc2 (rc={r.returncode}, out_head={out[:200]!r})")
            fails.append("spot-refuse")
        if flash_calls != 0:
            print(f"FAIL spot: stub flash calls != 0: {log!r}")
            fails.append("spot-flash-calls")
        if not fails or "spot-refuse" not in fails and "spot-flash-calls" not in fails:
            print("ok   spot: junk-pit dry-run refuses rc2 AND stub flash calls==0")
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
        text = read_or_fail(ROOT / "FUZZ5-AUDIT.md")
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
    text = read_or_fail(ROOT / "FUZZ5-AUDIT.md")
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
