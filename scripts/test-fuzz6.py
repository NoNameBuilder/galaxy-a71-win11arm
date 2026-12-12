#!/usr/bin/env python3
"""FUZZ6 harness. Stdlib only, text tokens only + live spot checks.

default                 validate FUZZ6-AUDIT.md + logs; live spot check
                        (live --dry-run rc0; scratch stub-tree --dry-run
                        rc0 with stub-not-invoked, self-cleaned).
                        Scratch tmp/phase-fuzz6 must be absent at start
                        (post-cleanup PASS; FAILs if cleanup pending).
<path>                  validate that audit file instead.
--seed                  write flipped-token tmp copy under
                        tmp/phase-fuzz6/, validate must FAIL rc1, then
                        remove the tmp copy/scratch it created.
Exit 0=PASS 1=FAIL.
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fuzz6"
NEEDLES = [
    "total_cases=144",
    "violations_total=11",
    "stub_build_invocations_total=0",
    "VERDICT VIOLATIONS-FOUND",
    "live_unchanged=True",
    "live_patches_hashed=58",
    "rc_dist rc0=68 rc1=5 rc127=2 rc2=69",
    "cases_by_family bogus=29 bogus-live=6 check=6 dry=14",
    "fuzz_cases_wall_s=3.5",
    "total_wall_s=3.8",
    "minimize_groups=5",
    "case#014",
    "case#027",
    "case#062",
    "case#126",
    "case#133",
    "cp: cannot stat",
    "integer expected",
    "command not found",
    "Only garbage was found in the patch input",
    "7441920000",
    "FD14_STACK_PATCH",
    "MU_SILICIUM_SRC",
    "CHECK_ONLY_PASS",
    "DRY_RUN_OK",
]
LOG_NEEDLES = {
    "logs/phase-fuzz6-run.log": ["total_cases=144", "violations_total=11",
                                  "stub_build_invocations_total=0",
                                  "VERDICT VIOLATIONS-FOUND",
                                  "live_unchanged=True", "fuzz_cases_wall_s=3.5"],
    "logs/phase-fuzz6-minimize.log": ["minimize_groups=5", "MINIMIZED_HEX case#014 ",
                                       "MINIMIZED_HEX case#126 ", "total_wall_s=3.8"],
}
PATCHES = ["fd14-stack.patch", "sec-dxe-trace.patch", "el3-cnt-enable.patch",
           "memmap-heap-fix.patch", "memmap-heap2-fix.patch", "merged8-fixes.patch"]


def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]


def read_or_fail(path):
    try:
        return path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return None


def run_spot(cmd, cwd, env=None):
    return subprocess.run(["nice", "-n", "10"] + cmd, cwd=cwd, env=env,
                          stdin=subprocess.DEVNULL, capture_output=True,
                          text=True, timeout=10)


def stub_spot(fails):
    """Scratch stub-tree dry-run; stub must not be invoked. Self-cleaning."""
    spot = SCRATCH / "spot"
    try:
        (spot / "scripts").mkdir(parents=True)
        shutil.copy2(ROOT / "scripts/build-fd14.sh", spot / "scripts/build-fd14.sh")
        stub_log = SCRATCH / "spot-stub.log"
        (spot / "scripts/fd-build-windows11.sh").write_text(
            "#!/usr/bin/env bash\n"
            f"printf 'STUB_INVOKED %s\\n' \"$*\" >> '{stub_log}'\n"
            "exit 9\n")
        shutil.copy2(ROOT / "scripts/pack-bootimg.py", spot / "scripts/pack-bootimg.py")
        for n in PATCHES:
            (spot / "patches").mkdir(exist_ok=True)
            shutil.copy2(ROOT / "patches" / n, spot / "patches" / n)
        (spot / "acpi/merged9").mkdir(parents=True)
        (spot / "acpi/merged8").mkdir(parents=True)
        shutil.copy2(ROOT / "acpi/merged9/a71-merged9.dsl", spot / "acpi/merged9/a71-merged9.dsl")
        shutil.copy2(ROOT / "acpi/merged9/a71-merged9.aml", spot / "acpi/merged9/a71-merged9.aml")
        shutil.copy2(ROOT / "acpi/merged8/a71-merged8.dsl", spot / "acpi/merged8/a71-merged8.dsl")
        (spot / "config").mkdir(exist_ok=True)
        shutil.copy2(ROOT / "config/a71.env", spot / "config/a71.env")
        src = SCRATCH / "spot-src"
        sec = src / "Silicon/Silicium/SiliciumPkg/Sec"
        sec.mkdir(parents=True)
        (sec / "Sec.c").write_text("placeholder\n")
        plat = src / "Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64"
        plat.mkdir(parents=True)
        (plat / "PlatformHelper.S").write_text("placeholder\n")
        env = dict(os.environ)
        env["MU_SILICIUM_SRC"] = str(src)
        env.pop("FD14_STACK_PATCH", None)
        r = run_spot(["bash", str(spot / "scripts/build-fd14.sh"), "--dry-run"],
                     cwd=ROOT, env=env)
        print(f"spot stub-tree dry-run rc={r.returncode}")
        if r.returncode != 0 or "DRY_RUN_OK" not in r.stdout:
            print(f"FAIL spot dry-run rc={r.returncode} err={r.stderr.strip()[:200]!r}")
            fails.append("spot-dry")
        if stub_log.exists() and "STUB_INVOKED" in stub_log.read_text(errors="replace"):
            print("FAIL spot stub-build invoked during --dry-run")
            fails.append("spot-stub-invoked")
        else:
            print("ok   spot stub-not-invoked")
    except Exception as e:
        print(f"FAIL spot check exception: {e}")
        fails.append("spot-exc")
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    if arg == "--seed":
        text = read_or_fail(ROOT / "FUZZ6-AUDIT.md")
        if text is None:
            return 1
        created = not SCRATCH.exists()
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        flipped = text.replace("total_cases=144", "total_cases=143")
        seed_path.write_text(flipped)
        fails = validate(seed_path.read_text(errors="replace"))
        print(f"seed: flipped total_cases=144->143 in {seed_path}: rejects={len(fails)}")
        for f in fails:
            print(f"  {f}")
        print("RESULT FAIL (seed, expected)" if fails else "RESULT FAIL (seed): flip NOT detected")
        if created:
            shutil.rmtree(SCRATCH, ignore_errors=True)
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
    scratch_at_start = SCRATCH.exists()
    text = read_or_fail(ROOT / "FUZZ6-AUDIT.md")
    if text is None:
        return 1
    fails += validate(text)
    flipped = text.replace("total_cases=144", "total_cases=143")
    if validate(flipped):
        print("ok   seed(internal): flipped total_cases=144->143 rejected")
    else:
        print("FAIL seed(internal): flipped case-count accepted")
        fails.append("seed-internal")
    flipped2 = text.replace("stub_build_invocations_total=0", "stub_build_invocations_total=1")
    if validate(flipped2):
        print("ok   seed(internal): flipped stub total 0->1 rejected")
    else:
        print("FAIL seed(internal): flipped stub total accepted")
        fails.append("seed-internal-stub")
    for rel, needles in LOG_NEEDLES.items():
        lt = read_or_fail(ROOT / rel)
        if lt is None:
            fails.append(f"log-missing:{rel}")
            continue
        for n in needles:
            if n not in lt:
                print(f"FAIL missing log token in {rel}: {n[:80]}")
                fails.append(f"log:{rel}:{n[:40]}")
    # live spot check: --dry-run only (writes nothing), expect rc0
    try:
        env = dict(os.environ)
        env.pop("FD14_STACK_PATCH", None); env.pop("MU_SILICIUM_SRC", None)
        r = run_spot(["bash", "scripts/build-fd14.sh", "--dry-run"], cwd=ROOT, env=env)
        print(f"live-spot dry-run rc={r.returncode}")
        if r.returncode != 0 or "DRY_RUN_OK" not in r.stdout:
            print(f"FAIL live spot dry-run rc={r.returncode} err={r.stderr.strip()[:200]!r}")
            fails.append("live-spot")
        else:
            print("ok   live spot --dry-run rc0 DRY_RUN_OK")
    except Exception as e:
        print(f"FAIL live spot exception: {e}")
        fails.append("live-spot-exc")
    if scratch_at_start:
        print(f"FAIL scratch still present: {SCRATCH} (cleanup pending)")
        fails.append("scratch-present")
    else:
        stub_spot(fails)
    if SCRATCH.exists():
        print(f"FAIL scratch present after spot: {SCRATCH}")
        fails.append("scratch-after-spot")
    else:
        print(f"ok   scratch absent: {SCRATCH}")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
