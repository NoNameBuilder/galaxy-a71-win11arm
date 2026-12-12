#!/usr/bin/env python3
"""FUZZFIX40 harness. Stdlib only, text tokens only.

default                 validate FUZZFIX40-AUDIT.md + FUZZ40-AUDIT.md + logs,
                        live spot-checks (underscore dump NOT PIT-GO rc2;
                        valid stub PIT-GO rc0; same-path --out==--img refuses
                        rc1 with img sha unchanged and stub never called;
                        stub heimdall first in PATH, flash calls 0),
                        scratch must be absent at end.
<path>                  validate that fix-audit file instead (flipped tmp copy FAILs rc1).
--seed                  write flipped-token tmp copy under tmp/phase-fuzzfix40/,
                        validate it must FAIL; exits 1 by design (run pre-cleanup,
                        then remove tmp/phase-fuzzfix40/ and rerun default for PASS).
Exit 0=PASS 1=FAIL.
"""
import hashlib
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fuzzfix40"
NICE = shutil.which("nice") or "/usr/bin/nice"
BASH = shutil.which("bash") or "/usr/bin/bash"
END_SHA = "51c38c40f1e14975dfb9a32edf28d6ae9301260afbedbd81ab0236315d8a0270"
PARSER_SHA = "b09d0adbac8338c331a41252283bfa41dc00b10e8fb355cbe99ba7489183a930"
NEEDLES = [
    "seed=20261252",
    "fuzz40_cases=167 classA=121 classB=32 classC=14",
    "violations_total=14 violation_cases=11",
    "VERDICT VIOLATIONS-FOUND",
    "violations_total=0 violation_cases=0 violations_by_kind={}",
    "VERDICT NONE-FOUND",
    "img_changed_cases=0",
    "stub_flash_calls_total=0 stub_printpit_calls_total=137",
    "max_dur=0.462",
    "wall_s=32.4",
    "wall_s=25.1",
    "9a3c57d92fee12897b2ebc256ec9156daeaa15feac136cafae7f67f5eacae376",
    END_SHA,
    PARSER_SHA,
    "RESULT PASS: 0 failure(s), 27 checks",
    "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82",
    "MIN u64max rc=0 BOOT_bytes=75557863725914323415040",
    "MIN underscore rc=2",
    "MIN_RESULT PASS",
    "VERIFY_RESULT PASS",
    "scripts/capture-pit.sh:202-207",
    "scripts/capture-pit.sh:219",
    "scripts/capture-pit.sh:130,143,181-198",
    "REFUSE rc1: --out and --img are the same file",
]
FUZZ_NEEDLES = [
    "VERDICT VIOLATIONS-FOUND",
    "violations_total=14 violation_cases=11",
    "fuzz40_cases=167 classA=121 classB=32 classC=14 seed=20261252",
    "underscore `16_384`",
    "No parser-side spec violation found",
    "VERDICT VIOLATIONS-FOUND` pre-fix: 14 entries / 11 cases",
]
LOG_NEEDLES = {
    "logs/phase-fuzzfix40-fuzz.log": [
        "stub_flash_calls_total=0 stub_printpit_calls_total=137",
        "violations_total=14 violation_cases=11",
        "VERDICT VIOLATIONS-FOUND",
        "wall_s=25.1",
        "img_changed_cases=0",
    ],
    "logs/phase-fuzzfix40-fuzz-rerun.log": [
        "violations_total=0 violation_cases=0 violations_by_kind={}",
        "VERDICT NONE-FOUND",
        "max_dur=0.462",
        "wall_s=32.4",
    ],
    "logs/phase-fuzzfix40-baselines.log": [
        "RESULT PASS: 0 failure(s), 27 checks",
        "IMG sentinel before: c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82",
        "IMG sentinel after: c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82",
    ],
    "logs/phase-fuzzfix40-minimize.log": [
        "MIN u64max rc=0 BOOT_bytes=75557863725914323415040",
        "MIN underscore rc=2",
        "MIN_RESULT PASS",
        "leftover_temps= []",
    ],
    "logs/phase-fuzzfix40-verify.log": [
        "PARSER underscore-16_384 rc=2 BOOT-SIZE-NOT-FOUND",
        "PARSER 20digit-u64max rc=0",
        "VERIFY_RESULT PASS",
    ],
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
UNDERSCORE_PIT = b"boot 16_384\n"
REFUSE = "REFUSE rc1: --out and --img are the same file"


def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]


def validate_fuzz(text):
    return [f"missing fuzz token: {n[:80]}" for n in FUZZ_NEEDLES if n not in text]


def read_or_fail(path):
    try:
        return path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return None


def spot_check(fails):
    """Live: underscore dump NOT PIT-GO; valid PIT-GO rc0; same-path refuses
    rc1 (img sha unchanged, stub never called)."""
    spot = SCRATCH / "spotcheck"
    try:
        bindir = spot / "bin"
        bindir.mkdir(parents=True, exist_ok=True)
        stub = bindir / "heimdall"
        stub.write_text(SPOT_STUB)
        stub.chmod(0o755)
        payload = spot / "payload.txt"
        env = dict(os.environ)
        env["PATH"] = f"{bindir}:/usr/bin:/bin"
        env["STUB_LOG"] = str(spot / "stub.log")
        env["STUB_PAYLOAD"] = str(payload)
        env.pop("PITGO", None)
        script = str(ROOT / "scripts/capture-pit.sh")

        def run(out, img):
            r = subprocess.run([NICE, "-n", "10", BASH, script, "--out", str(out), "--img", str(img)],
                               cwd=str(ROOT), env=env, capture_output=True, text=True, timeout=10)
            log = (spot / "stub.log").read_text(errors="replace") if (spot / "stub.log").exists() else ""
            return r, log

        def reset_log():
            (spot / "stub.log").write_text("")

        img = spot / "img.bin"
        img.write_bytes(b"\0" * 4096)
        before = hashlib.sha256(img.read_bytes()).hexdigest()

        payload.write_bytes(UNDERSCORE_PIT)
        reset_log()
        r, log = run(spot / "out-u.txt", img)
        after = hashlib.sha256(img.read_bytes()).hexdigest()
        print(f"spot: underscore rc={r.returncode} pitgo={'PIT-GO' in r.stdout} "
              f"img_sha_unchanged={int(before == after)} stub_flash_calls={log.count('kind=flash')}")
        if r.returncode != 2 or "PIT-GO" in r.stdout or before != after or log.count("kind=flash") != 0:
            print(f"FAIL spot: underscore dump not clean rc2 (rc={r.returncode}, out_head={r.stdout[:200]!r})")
            fails.append("spot-underscore")
        else:
            print("ok   spot: underscore dump NOT PIT-GO rc2, img sha unchanged")

        payload.write_bytes(VALID_PIT)
        reset_log()
        r, log = run(spot / "out-v.txt", img)
        after = hashlib.sha256(img.read_bytes()).hexdigest()
        print(f"spot: valid rc={r.returncode} img_sha_unchanged={int(before == after)} "
              f"stub_printpit_calls={log.count('kind=print-pit')} stub_flash_calls={log.count('kind=flash')}")
        if r.returncode != 0 or "PIT-GO" not in r.stdout or before != after or log.count("kind=flash") != 0:
            print(f"FAIL spot: valid PIT-GO broken (rc={r.returncode}, out_head={r.stdout[:200]!r})")
            fails.append("spot-pitgo")
        else:
            print("ok   spot: valid stub PIT-GO rc0 AND img sha unchanged AND stub flash calls==0")

        img2 = spot / "same.bin"
        img2.write_bytes(b"SENTINEL-IMG-" + b"Z" * 4000)
        before2 = hashlib.sha256(img2.read_bytes()).hexdigest()
        reset_log()
        r, log = run(img2, img2)
        after2 = hashlib.sha256(img2.read_bytes()).hexdigest()
        print(f"spot: collision rc={r.returncode} img_sha_unchanged={int(before2 == after2)} "
              f"stub_calls={log.count('CALL')} stub_flash_calls={log.count('kind=flash')}")
        if r.returncode != 1 or REFUSE not in (r.stdout + r.stderr) or before2 != after2 or log.count("CALL") != 0:
            print(f"FAIL spot: collision did not clean-refuse rc1 (rc={r.returncode}, out_head={(r.stdout + r.stderr)[:200]!r})")
            fails.append("spot-collision")
        else:
            print("ok   spot: collision refuses rc1, img sha unchanged, stub never called")
    except Exception as e:
        print(f"FAIL spot-check error: {e}")
        fails.append("spot-error")
    finally:
        shutil.rmtree(spot, ignore_errors=True)
        try:
            SCRATCH.rmdir()
        except OSError:
            pass


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    if arg == "--seed":
        text = read_or_fail(ROOT / "FUZZFIX40-AUDIT.md")
        if text is None:
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        flipped = text.replace("violations_total=0 violation_cases=0",
                               "violations_total=9 violation_cases=9")
        seed_path.write_text(flipped)
        fails = validate(seed_path.read_text(errors="replace"))
        print(f"seed: flipped violations_total=0->9 in {seed_path}: rejects={len(fails)}")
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
    text = read_or_fail(ROOT / "FUZZFIX40-AUDIT.md")
    fuzz_text = read_or_fail(ROOT / "FUZZ40-AUDIT.md")
    if text is None or fuzz_text is None:
        return 1
    fails += validate(text)
    fails += validate_fuzz(fuzz_text)
    live_sha = subprocess.run(["sha256sum", str(ROOT / "scripts/capture-pit.sh")],
                              capture_output=True, text=True).stdout.split()[0]
    if live_sha != END_SHA:
        print(f"FAIL live capture sha {live_sha} != audit end sha {END_SHA}")
        fails.append("live-sha")
    else:
        print("ok   live capture sha == audit end sha")
    flips = [
        ("violations_total=0", "violations_total=1", "violations"),
        ("VERDICT NONE-FOUND", "VERDICT VIOLATIONS-FOUND", "verdict"),
        (END_SHA, "0" * 64, "capture sha"),
        ("stub_flash_calls_total=0 stub_printpit_calls_total=137",
         "stub_flash_calls_total=0 stub_printpit_calls_total=138", "stub print-pit total"),
    ]
    for old, new, label in flips:
        if old not in text:
            print(f"FAIL seed(internal): {label} token absent, cannot flip")
            fails.append(f"seed-internal-{label}")
        elif validate(text.replace(old, new)):
            print(f"ok   seed(internal): flipped {label} rejected")
        else:
            print(f"FAIL seed(internal): flipped {label} accepted")
            fails.append(f"seed-internal-{label}")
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
