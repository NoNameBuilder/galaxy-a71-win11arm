#!/usr/bin/env python3
"""FUZZFIX6 harness. Stdlib only, text tokens only + live spot checks.

default                 validate FUZZFIX6-AUDIT.md + logs; live spot checks
                        (live --dry-run rc0; live stub-df-garbage --dry-run
                        rc3 gate STOP; scratch-tree check-only PASS).
                        Scratch tmp/phase-fuzzfix6 must be absent at start
                        (post-cleanup PASS; FAILs if cleanup pending).
                        Spot scratch is created and removed by this run.
<path>                  validate that audit file instead.
--seed                  write flipped-token tmp copy under
                        tmp/phase-fuzzfix6/, validate must FAIL rc1, then
                        remove the tmp copy/scratch it created.
Exit 0=PASS 1=FAIL.
"""
import hashlib
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fuzzfix6"
NEEDLES = [
    "total_cases=144",
    "violations_total=0",
    "stub_build_invocations_total=0",
    "VERDICT PASS",
    "seed=20261217",
    "rc_dist rc0=63 rc1=8 rc2=68 rc3=5",
    "live_unchanged=True",
    "live_patches_hashed=58",
    "fuzz_cases_wall_s=3.0",
    "total_wall_s=3.0",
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
    "47321391104",
    "STOP disk gate",
    "CHECK_ONLY_FAIL",
    "DRY_RUN_OK",
    "CHECK_ONLY_PASS",
    "REAL-TREE",
]
LOG_NEEDLES = {
    "logs/phase-fuzzfix6-rerun.log": ["total_cases=144", "violations_total=0",
                                     "stub_build_invocations_total=0",
                                     "VERDICT PASS", "live_unchanged=True",
                                     "seed=20261217"],
    "logs/phase-fuzzfix6-repro.log": ["cp: cannot stat", "integer expected",
                                     "command not found",
                                     "Only garbage was found in the patch input",
                                     "STOP disk gate",
                                     "CHECK_ONLY_FAIL SRC incomplete",
                                     "stack-patch empty",
                                     "required command missing: dirname"],
    "logs/phase-fuzzfix6-baseline.log": ["DRY_RUN_OK", "CHECK_ONLY_PASS",
                                         "DISK avail_B=47321391104 gate_B=7441920000"],
}
PATCHES = ["fd14-stack.patch", "sec-dxe-trace.patch", "el3-cnt-enable.patch",
           "memmap-heap-fix.patch", "memmap-heap2-fix.patch", "merged8-fixes.patch"]
SRC5 = [
    "Silicon/Silicium/SiliciumPkg/Sec/Sec.c",
    "Mu_Basecore/EmbeddedPkg/Library/PrePiLib/PrePiLib.c",
    "Mu_Basecore/MdeModulePkg/Core/Dxe/Gcd/Gcd.c",
    "Mu_Basecore/MdeModulePkg/Core/Dxe/DxeMain/DxeMain.c",
    "Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S",
]
FALLBACK_SRC = Path("/home/signalss/a71/uefi")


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
                          text=True, timeout=30)


def clean_env(extra=None):
    env = dict(os.environ)
    env.pop("FD14_STACK_PATCH", None)
    env.pop("MU_SILICIUM_SRC", None)
    if extra:
        env.update(extra)
    return env


def live_spots(fails):
    # live --dry-run rc0 (dry-run only, no build execution, no writes)
    try:
        env = clean_env()
        r = run_spot(["bash", "scripts/build-fd14.sh", "--dry-run"], cwd=ROOT, env=env)
        print(f"live-spot dry-run rc={r.returncode}")
        if r.returncode != 0 or "DRY_RUN_OK" not in r.stdout:
            print(f"FAIL live spot dry-run rc={r.returncode} err={r.stderr.strip()[:200]!r}")
            fails.append("live-spot-dry")
        else:
            print("ok   live spot --dry-run rc0 DRY_RUN_OK")
    except Exception as e:
        print(f"FAIL live spot exception: {e}")
        fails.append("live-spot-exc")


def scratch_spots(fails):
    """Stub-df-garbage live rc3 + scratch-tree check-only PASS. Self-cleaning."""
    spot = SCRATCH / "spot-tree"
    try:
        # --- stub df-garbage against the LIVE script (dry-run only) ---
        fakebin = SCRATCH / "fakebin/df-garbage"
        fakebin.mkdir(parents=True)
        df = fakebin / "df"
        df.write_text("#!/bin/sh\n"
                      "printf 'Filesystem 1B-blocks Used Available Use%% Mounted on\\n'\n"
                      "printf 'fake garbage garbage garbage 0%% /\\n'\n")
        df.chmod(0o755)
        env = clean_env({"PATH": f"{fakebin}:/usr/bin:/bin"})
        r = run_spot(["bash", str(ROOT / "scripts/build-fd14.sh"), "--dry-run"],
                     cwd=ROOT, env=env)
        print(f"live stub-df-garbage dry-run rc={r.returncode}")
        if (r.returncode != 3 or "STOP disk gate" not in (r.stdout + r.stderr)
                or "integer expected" in r.stderr):
            print(f"FAIL stub-df-garbage rc={r.returncode} err={r.stderr.strip()[:200]!r}")
            fails.append("stub-df-garbage")
        else:
            print("ok   stub-df-garbage rc3 STOP disk gate (closed)")
        # --- scratch-tree check-only PASS (treeB method: real inner copy) ---
        (spot / "scripts").mkdir(parents=True)
        shutil.copy2(ROOT / "scripts/build-fd14.sh", spot / "scripts/build-fd14.sh")
        shutil.copy2(ROOT / "scripts/fd-build-windows11.sh",
                     spot / "scripts/fd-build-windows11.sh")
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
        for rel in SRC5:
            dst = src / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(FALLBACK_SRC / rel, dst)
        env = clean_env({"MU_SILICIUM_SRC": str(src)})
        r = run_spot(["bash", str(spot / "scripts/build-fd14.sh"), "--check-only"],
                     cwd=ROOT, env=env)
        print(f"spot scratch-tree check-only rc={r.returncode}")
        if r.returncode != 0 or "CHECK_ONLY_PASS" not in r.stdout:
            print(f"FAIL spot check-only rc={r.returncode} err={r.stderr.strip()[:200]!r}")
            fails.append("spot-check")
        else:
            print("ok   spot scratch-tree check-only rc0 CHECK_ONLY_PASS")
    except Exception as e:
        print(f"FAIL spot check exception: {e}")
        fails.append("spot-exc")
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    if arg == "--seed":
        text = read_or_fail(ROOT / "FUZZFIX6-AUDIT.md")
        if text is None:
            return 1
        created = not SCRATCH.exists()
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        flipped = text.replace("violations_total=0", "violations_total=1")
        seed_path.write_text(flipped)
        fails = validate(seed_path.read_text(errors="replace"))
        print(f"seed: flipped violations_total=0->1 in {seed_path}: rejects={len(fails)}")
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
    text = read_or_fail(ROOT / "FUZZFIX6-AUDIT.md")
    if text is None:
        return 1
    fails += validate(text)
    # audit must carry the live script's actual sha256
    live_sha = hashlib.sha256((ROOT / "scripts/build-fd14.sh").read_bytes()).hexdigest()
    if live_sha in text:
        print(f"ok   audit carries live build-fd14.sh sha256 {live_sha[:16]}...")
    else:
        print(f"FAIL audit missing live script sha256 {live_sha}")
        fails.append("sha-mismatch")
    flipped = text.replace("violations_total=0", "violations_total=1")
    if validate(flipped):
        print("ok   seed(internal): flipped violations_total=0->1 rejected")
    else:
        print("FAIL seed(internal): flipped violations accepted")
        fails.append("seed-internal")
    flipped2 = text.replace("stub_build_invocations_total=0",
                            "stub_build_invocations_total=1")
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
    live_spots(fails)
    if scratch_at_start:
        print(f"FAIL scratch still present: {SCRATCH} (cleanup pending)")
        fails.append("scratch-present")
    else:
        scratch_spots(fails)
    if SCRATCH.exists():
        print(f"FAIL scratch present after spot: {SCRATCH}")
        fails.append("scratch-after-spot")
    else:
        print(f"ok   scratch absent: {SCRATCH}")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
