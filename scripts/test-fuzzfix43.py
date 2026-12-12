#!/usr/bin/env python3
"""FUZZFIX43 harness. Stdlib only, text tokens + live spots.

default                 validate FUZZ43-AUDIT.md + FUZZFIX43-AUDIT.md + logs,
                        live spot-checks (orig img dry KNOWN rc0 + stub flash 0;
                        junk PIT rc2; flash-plan agreement spot on orig img;
                        stub heimdall first in PATH, real heimdall never runs),
                        scratch must be absent at end (self-cleaned).
<path>                  validate that audit file instead (flipped tmp copy FAILs rc1).
--seed                  write flipped-token tmp copy (orig sha flipped)
                        under tmp/phase-fuzzfix43/, validate it must FAIL;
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
SCRATCH = ROOT / "tmp/phase-fuzzfix43"
NICE = shutil.which("nice") or "/usr/bin/nice"
BASH = shutil.which("bash") or "/usr/bin/bash"
ORIG_SHA = "82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188"
START_SHA = "bbbe0cf70ac81f0c4703cc1a3fdfab504ef2b991c7702adb0f937e2b8c7be637"
END_SHA = "bbe231ae20bae3d592ef619dd46d707cb6ba97e12b570c921f7acf7c889d53d3"
FIX_LINE = 'IMG_SIZE="$(stat -L -c%s -- "$IMG")"'
NEEDLES = [
    "flash_cases=170",
    "stub_flash_calls_total=0 stub_printpit_calls_total=0 stub_detect_calls_total=0 stub_other_calls_total=0",
    "pre-fix violations_total=3 guard_hits=0",
    "VERDICT VIOLATIONS-FOUND",
    START_SHA,
    END_SHA,
    "1daed88121c271ef4ad2f075f63eab20e2754f4e1185fa82441267d462d31ef7",
    "b09d0adbac8338c331a41252283bfa41dc00b10e8fb355cbe99ba7489183a930",
    "table_bash_entries=16 table_plan_entries=16 table_dicts_equal=1",
    "agreement_probes=27 agreement_failures=0",
    "real_files_unchanged=1 wall_s=9.7",
    "seed 20261255",
    "rc_dist={0: 57, 1: 82, 2: 31}",
    "size_bypass img=104857600 trueBOOT=67108864",
    ORIG_SHA,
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
    'Mu-hakios-orig.img)        EXPECTED="82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188" ;;',
]
FIX_NEEDLES = [
    "flash_cases=170",
    "violations_total=0 guard_hits=0",
    "VERDICT NONE-FOUND",
    "rc_dist={0: 56, 1: 83, 2: 31}",
    "real_files_unchanged=1 wall_s=13.5",
    START_SHA,
    END_SHA,
    FIX_LINE,
    "stat -c%s",
    "FLASH-CLEAN-PROVEN",
]
LOG_NEEDLES = {
    "logs/phase-fuzzfix43-run.log": ["flash_cases=170", "violations_total=0 guard_hits=0",
                                     "VERDICT NONE-FOUND", "agreement_probes=27 agreement_failures=0",
                                     "wall_s=13.5", "rc_dist={0: 56, 1: 83, 2: 31}",
                                     "table_bash_entries=16 table_plan_entries=16 table_dicts_equal=1"],
    "logs/phase-fuzzfix43-run-prefix.log": ["violations_total=3 guard_hits=0", "VERDICT VIOLATIONS-FOUND",
                                            "size_bypass img=104857600 trueBOOT=67108864", "wall_s=9.7"],
    "logs/phase-fuzzfix43-probes.log": ["baseline_orig_known rc=0", "baseline_junkpit_rc2 rc=2",
                                        "symlink_samebase_orig_known rc=0", "(1488896 <=",
                                        "symlink_oversize_unknown_allow rc=1", "strict_21digit_rc2 rc=2"],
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


def validate_fix(text):
    return [f"missing fix token: {n[:80]}" for n in FIX_NEEDLES if n not in text]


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
        img = str(ROOT / "out/Mu-hakios-orig.img")

        def stublog():
            p = spot / "stub.log"
            return p.read_text(errors="replace") if p.exists() else ""

        live_sha = hashlib.sha256((ROOT / "out/Mu-hakios-orig.img").read_bytes()).hexdigest()
        live_script = hashlib.sha256((ROOT / "scripts/flash-a71-boot.sh").read_bytes()).hexdigest()
        print(f"spot: live orig sha match={live_sha == ORIG_SHA} script sha is_end={live_script == END_SHA}")
        if live_sha != ORIG_SHA or live_script != END_SHA:
            print("FAIL spot: live orig/script sha mismatch vs audit")
            fails.append("spot-sha")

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
        print(f"spot: orig dry rc={r.returncode} stub_flash_calls={log.count('kind=flash')}")
        if (r.returncode != 0 or f"KNOWN MATCH expected={ORIG_SHA}" not in r.stdout
                or "img_size=1488896" not in r.stdout or log.count("kind=flash") != 0
                or "dry-run: nothing executed" not in r.stdout):
            print(f"FAIL spot: orig dry-pass broken (rc={r.returncode}, out_head={r.stdout[:200]!r})")
            fails.append("spot-origdry")
        else:
            print("ok   spot: orig dry-pass KNOWN MATCH, stub flash calls==0")

        r = subprocess.run([NICE, "-n", "10", "python3", str(ROOT / "scripts/flash-plan.py"), img, "--json"],
                           cwd=str(ROOT), capture_output=True, text=True, timeout=10)
        ok = False
        try:
            ok = r.returncode == 0 and json.loads(r.stdout).get("table_match") is True
        except Exception:
            ok = False
        r2 = subprocess.run([NICE, "-n", "10", "python3", str(ROOT / "scripts/flash-plan.py"), img],
                            cwd=str(ROOT), capture_output=True, text=True, timeout=10)
        ok = ok and r2.returncode == 0 and "(16 entries parsed" in r2.stdout
        print(f"spot: flash-plan orig rc={r.returncode} table_match={ok} stub_flash_calls={stublog().count('kind=flash')}")
        if not ok:
            print("FAIL spot: flash-plan parser-agreement spot broken")
            fails.append("spot-plan-agree")
        else:
            print("ok   spot: flash-plan table_match=true (16 entries) agrees with flash KNOWN MATCH")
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
        text = read_or_fail(ROOT / "FUZZ43-AUDIT.md")
        if text is None:
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        flipped = text.replace(ORIG_SHA, "0" * 64)
        seed_path.write_text(flipped)
        fails = validate(seed_path.read_text(errors="replace"))
        print(f"seed: flipped orig sha token in {seed_path}: rejects={len(fails)}")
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
    text = read_or_fail(ROOT / "FUZZ43-AUDIT.md")
    if text is None:
        return 1
    fails += validate(text)
    fixtext = read_or_fail(ROOT / "FUZZFIX43-AUDIT.md")
    if fixtext is None:
        fails.append("fix-audit-missing")
    else:
        ff = validate_fix(fixtext)
        for f in ff:
            print(f"FAIL {f}")
        fails += ff
    for label, old, new in [
        ("orig-sha", ORIG_SHA, "0" * 64),
        ("flash_cases", "flash_cases=170", "flash_cases=169"),
        ("stub-flash-total", "stub_flash_calls_total=0", "stub_flash_calls_total=1"),
        ("verdict", "VERDICT VIOLATIONS-FOUND", "VERDICT NONE-FOUND"),
        ("end-sha", END_SHA, "0" * 64),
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
