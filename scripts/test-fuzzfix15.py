#!/usr/bin/env python3
"""FUZZFIX15 harness. Stdlib only, text tokens + live spots.

default                 validate FUZZ15-AUDIT.md + logs, live spot-checks
                        (junk-pit rc2 + stub flash 0; boot16 dry-pass KNOWN
                        MATCH; flash-plan.py parser-agreement spot; stub
                        heimdall first in PATH, real heimdall never runs),
                        scratch must be absent at end (self-cleaned).
<path>                  validate that audit file instead (flipped tmp copy FAILs rc1).
--seed                  write flipped-token tmp copy (boot16 sha flipped)
                        under tmp/phase-fuzzfix15/, validate it must FAIL;
                        exits 1 by design, recreates scratch (re-clean after).
Exit 0=PASS 1=FAIL.
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fuzzfix15"
NICE = shutil.which("nice") or "/usr/bin/nice"
BASH = shutil.which("bash") or "/usr/bin/bash"
BOOT16_SHA = "daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a"
NEEDLES = [
    "flash_cases=180",
    "stub_flash_calls_total=0 stub_printpit_calls_total=0 stub_detect_calls_total=0 stub_other_calls_total=0",
    "violations_total=0 guard_hits=0",
    "VERDICT NONE-FOUND",
    "12dcecb8f3e6b0d9deb1170167c913c7b658fa5cfc57a9668d0b3fbe565583a5",
    "0009fe0fd5af7351ead7ff1e3615581c4628a96b1ca0defc4234d7aa0bd4a034",
    "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572",
    "table_bash_entries=15 table_plan_entries=15 table_dicts_equal=1",
    "agreement_probes=18 agreement_failures=0",
    "real_files_unchanged=1 wall_s=12.7",
    "seed 20261227",
    "rc_dist={2: 18, 0: 50, 1: 112}",
    "RESULT PASS: 0 failure(s), 13 checks",
    "RESULT PASS: 0 failure(s), 16 checks",
    BOOT16_SHA,
    "FLASH-CLEAN-PROVEN",
    'Mu-a71-boot-bisect.img)    EXPECTED="c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82" ;;',
    'Mu-a71-boot-pristine.img)  EXPECTED="d6fb941a83ac7f2c514bee1e0ecab78f6ae880239723d9f3ad11494720923be7" ;;',
    'Mu-a71-boot-seclog.img)    EXPECTED="75bfa64ccfa38ca780d7d000f40a3a114162e1b4cef5cac44bc36ddb5dd979e3" ;;',
    'Mu-a71-boot10.img)         EXPECTED="ccc3478ce91fc487e284852c04f9644d55fd15ec1e891eeef306ece3a2abc032" ;;',
    'Mu-a71-boot11.img)         EXPECTED="592331d97f6d4a1786841ba22e7d51cbd58614f8b2250d2ad0594d2db8e94c17" ;;',
    'Mu-a71-boot12.img)         EXPECTED="81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5" ;;',
    'Mu-a71-boot12-fd12.img)    EXPECTED="5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15" ;;',
    'Mu-a71-boot13-fd13.img)    EXPECTED="704d003cf7feb28baba9137b7f0622a360a0791ba3faae7637764590a5b369be" ;;',
    'Mu-a71-boot14-fd14.img)    EXPECTED="f648208b3a8d3ebebef13dc915da9d1ec3399240dd5b4e46d5c7421ddeb0cd51" ;;',
    'Mu-a71-boot15-fd15.img)    EXPECTED="d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed" ;;',
    'Mu-a71-boot16-fd16.img)    EXPECTED="daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a" ;;',
    'Mu-a71-boot-memmaprev.img) EXPECTED="731d8033f04e418cb1a4f73328b027abd5a79d0d06ec2c8b8823d28077fe01d4" ;;',
    'Mu-a71-boot-r08rev.img)    EXPECTED="7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb" ;;',
    'Mu-a71-boot-r11rev.img)    EXPECTED="cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b" ;;',
    'Mu-a71-boot-r09rev.img)    EXPECTED="10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d" ;;',
]
LOG_NEEDLES = {
    "logs/phase-fuzzfix15-run.log": ["flash_cases=180", "violations_total=0 guard_hits=0",
                                     "VERDICT NONE-FOUND", "agreement_probes=18 agreement_failures=0",
                                     "wall_s=12.7", "table_bash_entries=15 table_plan_entries=15 table_dicts_equal=1"],
    "logs/phase-fuzzfix15-probes.log": ["locked_dry_allow rc=0", "wrap_pass_2_52pos rc=0",
                                        "junk_pit_rc2 rc=2", "boot16_dry_known rc=0"],
    "logs/phase-fuzzfix15-baselines.log": ["RESULT PASS: 0 failure(s), 13 checks",
                                           "RESULT PASS: 0 failure(s), 16 checks",
                                           "flashkit_rc=0", "rehearse_rc=0"],
}
SPOT_STUB = """#!/usr/bin/env bash
kind=other
case "${1:-}" in
  flash) kind=flash ;;
  print-pit) kind=print-pit ;;
  detect) kind=detect ;;
esac
printf 'CALL kind=%s args=%s\\n' "$kind" "$*" >> "$STUB_LOG"
if [ "$kind" = flash ]; then exit 99; fi
exit 0
"""
VALID_PIT = b"--- Entry #1 ---\nPartition Name: BOOT\nPartition Block Count: 16384\n"


def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]


def read_or_fail(path):
    try:
        return path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return None


def spot_check(fails):
    spot = SCRATCH / "spotcheck"
    try:
        bindir = spot / "bin"
        bindir.mkdir(parents=True, exist_ok=True)
        stub = bindir / "heimdall"
        stub.write_text(SPOT_STUB)
        stub.chmod(0o755)
        valid = spot / "valid.pit"
        valid.write_bytes(VALID_PIT)
        junk = spot / "junk.pit"
        realpit = ROOT / "tmp/phase-flash-pit.txt"
        junk.write_bytes(realpit.read_bytes() if realpit.exists() else b"junk no boot\n")
        env = dict(os.environ)
        env["PATH"] = f"{bindir}:/usr/bin:/bin"
        env["STUB_LOG"] = str(spot / "stub.log")
        env.pop("PITGO", None)
        script = str(ROOT / "scripts/flash-a71-boot.sh")
        img = str(ROOT / "out/Mu-a71-boot16-fd16.img")

        def stublog():
            p = spot / "stub.log"
            return p.read_text(errors="replace") if p.exists() else ""

        r = subprocess.run([NICE, "-n", "10", BASH, script, img, "--pit", str(junk)],
                           cwd=str(ROOT), env=env, capture_output=True, text=True, timeout=10)
        log = stublog()
        print(f"spot: junk-pit rc={r.returncode} stub_flash_calls={log.count('kind=flash')} stub_calls={log.count('CALL')}")
        if r.returncode != 2 or "REFUSE rc2" not in (r.stdout + r.stderr) or log.count("kind=flash") != 0:
            print(f"FAIL spot: junk-pit did not rc2 clean (rc={r.returncode}, out_head={(r.stdout + r.stderr)[:200]!r})")
            fails.append("spot-junkpit")
        else:
            print("ok   spot: junk-pit rc2, stub flash calls==0")

        r = subprocess.run([NICE, "-n", "10", BASH, script, img, "--pit", str(valid)],
                           cwd=str(ROOT), env=env, capture_output=True, text=True, timeout=10)
        log = stublog()
        print(f"spot: boot16 dry rc={r.returncode} stub_flash_calls={log.count('kind=flash')}")
        if r.returncode != 0 or f"KNOWN MATCH expected={BOOT16_SHA}" not in r.stdout or log.count("kind=flash") != 0 or "dry-run: nothing executed" not in r.stdout:
            print(f"FAIL spot: boot16 dry-pass broken (rc={r.returncode}, out_head={r.stdout[:200]!r})")
            fails.append("spot-boot16dry")
        else:
            print("ok   spot: boot16 dry-pass KNOWN MATCH, stub flash calls==0")

        r = subprocess.run([NICE, "-n", "10", "python3", str(ROOT / "scripts/flash-plan.py"), img, "--json"],
                           cwd=str(ROOT), capture_output=True, text=True, timeout=10)
        ok = False
        try:
            ok = r.returncode == 0 and json.loads(r.stdout).get("table_match") is True
        except Exception:
            ok = False
        print(f"spot: flash-plan boot16 rc={r.returncode} table_match={ok} stub_flash_calls={stublog().count('kind=flash')}")
        if not ok:
            print("FAIL spot: flash-plan parser-agreement spot broken")
            fails.append("spot-plan-agree")
        else:
            print("ok   spot: flash-plan table_match=true agrees with flash KNOWN MATCH")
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
        text = read_or_fail(ROOT / "FUZZ15-AUDIT.md")
        if text is None:
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        flipped = text.replace(BOOT16_SHA, "0" * 64)
        seed_path.write_text(flipped)
        fails = validate(seed_path.read_text(errors="replace"))
        print(f"seed: flipped boot16 sha token in {seed_path}: rejects={len(fails)}")
        for f in fails:
            print(f"  {f}")
        print("RESULT FAIL (seed, expected)" if fails else "RESULT FAIL (seed): flip NOT detected")
        return 1
    if arg:
        text = read_or_fail(Path(arg))
        if text is None:
            return 1
        fails = validate(text)
        for f in fails:
            print(f"FAIL {f}")
        print("PASS" if not fails else "FAIL")
        return 0 if not fails else 1

    fails = []
    text = read_or_fail(ROOT / "FUZZ15-AUDIT.md")
    if text is None:
        return 1
    fails += validate(text)
    for label, old, new in [
        ("boot16-sha", BOOT16_SHA, "0" * 64),
        ("flash_cases", "flash_cases=180", "flash_cases=179"),
        ("stub-flash-total", "stub_flash_calls_total=0", "stub_flash_calls_total=1"),
        ("verdict", "VERDICT NONE-FOUND", "VERDICT VIOLATIONS-FOUND"),
    ]:
        if validate(text.replace(old, new)):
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
