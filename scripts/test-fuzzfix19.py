#!/usr/bin/env python3
"""FUZZFIX19 harness. Stdlib only, text tokens only.

default                 validate FUZZFIX19-AUDIT.md + logs, live spot-checks
                        (same-path --out==--img refuses rc1 with img sha
                        unchanged and stub never called; valid stub PIT-GO
                        rc0 with img sha unchanged; stub heimdall first in
                        PATH, real heimdall never runs, stub flash calls 0),
                        scratch must be absent at end.
<path>                  validate that audit file instead (flipped tmp copy FAILs rc1).
--seed                  write flipped-token tmp copy under tmp/phase-fuzzfix19/,
                        validate it must FAIL; exits 1 by design (run pre-cleanup,
                        then remove tmp/phase-fuzzfix19/ and rerun default for PASS).
Exit 0=PASS 1=FAIL.
"""
import hashlib
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fuzzfix19"
NICE = shutil.which("nice") or "/usr/bin/nice"
BASH = shutil.which("bash") or "/usr/bin/bash"
NEEDLES = [
    "seed 20261231",
    "fuzz19_cases=150",
    "stub_flash_calls_total=0 stub_printpit_calls_total=72",
    "violations_total=21 violation_cases=19",
    "VERDICT VIOLATIONS-FOUND",
    "549380df3cf77c5909463a4841ac230f739e6c3db5f7d40aba5730f4375d454b",
    "9a3c57d92fee12897b2ebc256ec9156daeaa15feac136cafae7f67f5eacae376",
    "stub_flash_calls_total=0 stub_printpit_calls_total=69",
    "violations_total=0 violation_cases=0",
    "VERDICT NONE-FOUND",
    "img_changed_cases=0",
    "rc1_out_changed=0",
    "poison_parseable=0",
    "max_dur=0.686",
    "wall_s=39.7",
    "REFUSE rc1: --out and --img are the same file",
    "failed capture parses as PIT; not installed",
    "capture exceeds 1048576-byte cap; not installed",
    "RESULT PASS: 0 failure(s), 27 checks",
    "VERIFY_RESULT PASS",
    "rc1valid-poison-fixed",
    "huge50-rc0-cap",
    "leftover_temps= []",
    "scripts/capture-pit.sh:52-55",
    "scripts/capture-pit.sh:78-112",
    "scripts/capture-pit.sh:57-76",
]
LOG_NEEDLES = {
    "logs/phase-fuzzfix19-fuzz.log": [
        "stub_flash_calls_total=0 stub_printpit_calls_total=72 stub_other_total=0",
        "violations_total=21 violation_cases=19",
        "VERDICT VIOLATIONS-FOUND",
        "wall_s=37.5",
        "img_changed_cases=0",
    ],
    "logs/phase-fuzzfix19-minimize.log": [
        "MIN rc1valid-junkpre rc=4",
        "installed-file parser rc=0",
        "MIN out-is-dir rc=4",
        "line 77:",
        "MIN huge50-rc0 rc=-99",
    ],
    "logs/phase-fuzzfix19-baselines.log": [
        "RESULT PASS: 0 failure(s), 27 checks",
        "PASS test (a): dump == junk bytes (fresh overwrite), old/new sizes",
        "PASS test (d): dump file still written (empty)",
    ],
    "logs/phase-fuzzfix19-fuzz-rerun.log": [
        "stub_flash_calls_total=0 stub_printpit_calls_total=69 stub_other_total=0",
        "violations_total=0 violation_cases=0 violations_by_kind={}",
        "VERDICT NONE-FOUND",
        "max_dur=0.686",
        "wall_s=39.7",
        "poison_parseable=0",
    ],
    "logs/phase-fuzzfix19-verify.log": [
        "VERIFY_RESULT PASS",
        "VERIFY rc1valid-poison-fixed rc=4",
        "out_after= b'junk-previous-content'",
        "VERIFY huge50-rc0-cap rc=4",
        "leftover_temps= []",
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
              f"stub_printpit_calls={log.count('kind=print-pit')} stub_flash_calls={log.count('kind=flash')}")
        if (r.returncode != 0 or "PIT-GO" not in r.stdout or before2 != after2
                or log.count("kind=print-pit") != 1 or log.count("kind=flash") != 0):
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
        text = read_or_fail(ROOT / "FUZZFIX19-AUDIT.md")
        if text is None:
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        flipped = text.replace("stub_flash_calls_total=0 stub_printpit_calls_total=69",
                               "stub_flash_calls_total=0 stub_printpit_calls_total=70")
        seed_path.write_text(flipped)
        fails = validate(seed_path.read_text(errors="replace"))
        print(f"seed: flipped stub_printpit_calls_total=69->70 in {seed_path}: rejects={len(fails)}")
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
    text = read_or_fail(ROOT / "FUZZFIX19-AUDIT.md")
    if text is None:
        return 1
    fails += validate(text)
    flips = [
        ("violations_total=0", "violations_total=1", "violations"),
        ("VERDICT NONE-FOUND", "VERDICT VIOLATIONS-FOUND", "verdict"),
        ("9a3c57d92fee12897b2ebc256ec9156daeaa15feac136cafae7f67f5eacae376",
         "0000000000000000000000000000000000000000000000000000000000000000", "capture sha"),
        ("stub_flash_calls_total=0 stub_printpit_calls_total=69",
         "stub_flash_calls_total=0 stub_printpit_calls_total=70", "stub print-pit total"),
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
