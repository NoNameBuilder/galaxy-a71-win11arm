#!/usr/bin/env python3
"""Preflight harness (stdlib only): canonical FD build preflight, no build run.

Live asserts: script sha (work == git HEAD blob == expected), applied
patches exist, config/a71.env names-only + named paths exist, dwc3-host
vendor 5/5, merged8 DSL compiles (iasl -vw 6035, scratch only) to AML
sha 76b4f20f..., disk free >= SECLOGFD-need, MU_SILICIUM_SRC sentinel
shas (post-build compare spec). --seed flips expected script sha prefix.
Env values from config/a71.env are never printed (names only).
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPECTED_SCRIPT_SHA = "f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e"
DSDT_DSL_SHA = "4109e684e25d4f231651739b20a1c625d8bd8737fc03b4eb548eb0c7f4aba4d4"
DSDT_DSL_SIZE = 161791
AML_SHA = "76b4f20fedc3b950a08fdddec544acc7397a7f6a841b3471f7a0dcd66dc9e68b"
AML_SIZE = 16357
BUILD_NEED = 941 * 1024 * 1024 + 3145728  # SECLOGFD tree 941M + FD output
SCRATCH = ROOT / "tmp" / "phase-preflight" / "harness"
REQUIRED_ENV = ["MU_EDK2_DIR", "A71_STOCK_XBL", "MU_SILICIUM_SRC", "A71_CLANG_BIN"]
VENDOR = [
    "a71/QcomPkg/Drivers/XhciDxe/XhciDxe.inf",
    "a71/QcomPkg/Drivers/XhciDxe/XhciDxe.efi",
    "a71/QcomPkg/Drivers/XhciPciEmulationDxe/XhciPciEmulationDxe.inf",
    "a71/QcomPkg/Drivers/XhciPciEmulationDxe/XhciPciEmulationDxe.efi",
    "a71/QcomPkg/Drivers/XhciPciEmulationDxe/XhciPciEmulationDxe.depex",
]
# SECLOGFD sentinel set (7) + patched targets DXE/APRIORI/dsc.inc, live-verified in preflight.
SENTINELS = {
    "Platforms/Samsung/a71Pkg/a71.dsc": "ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53",
    "Platforms/Samsung/a71Pkg/a71.fdf": "1d943f434b078f9ef73dc78ab02ba135d7cba278f75472c126061879d096687f",
    "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c": "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99",
    "BootShim/BootShim.bin": "3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd",
    "Resources/DTBs/a71.dtb": "451e5946f841fab9ad8b65b16e328e03560c64001c4d5600bcac3d016a023c14",
    "Resources/ramdisk": "b5a2c96250612366ea272ffac6d9744aaf4b45aacd96aa7cfcb931ee3b558259",
    "Resources/Scripts/mkbootimg.py": "55037fd1a6d6cd861add76c2083d5d4321373bf714acae3f6a40deb004c27d47",
    "Platforms/Samsung/a71Pkg/Include/DXE.inc": "80118fd8ebe510beb1e9b1685477fc74c4fc850d7062f240c56bbab2cb94dac3",
    "Platforms/Samsung/a71Pkg/Include/APRIORI.inc": "44be34747174be651f55b379a536f8af00121af72571d88e2417ed2fd56ba55a",
    "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc": "8938eec290b9e4c9e478c75f9ca948156b067a5e11e3b5bfb6dfeb2f2ee48132",
}

fails = 0


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def check(name, ok, detail=""):
    global fails
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
    if not ok:
        fails += 1
    return ok


def parse_env(p):
    env = {}
    for line in Path(p).read_text().splitlines():
        s = line.strip()
        if not s or s.startswith("#") or "=" not in s:
            continue
        k, v = s.split("=", 1)
        k = k.strip().removeprefix("export ").strip()
        env[k] = v.strip().strip('"').strip("'")
    return env


def resolve(env, k):
    v = os.path.expandvars(os.path.expanduser(env.get(k, "")))
    p = Path(v)
    return p if p.is_absolute() else ROOT / p


def main():
    seed = "--seed" in sys.argv
    expected = EXPECTED_SCRIPT_SHA
    if seed:
        expected = ("0" if expected[0] != "0" else "1") + expected[1:]
        print(f"SEED flip expected script sha prefix: {expected[:8]}... (real {EXPECTED_SCRIPT_SHA[:8]}...)")
    script = ROOT / "scripts/fd-build-windows11.sh"
    work_sha = sha256(script) if script.exists() else ""
    check("1a script sha == expected", work_sha == expected, work_sha)
    r = subprocess.run(["git", "show", "HEAD:scripts/fd-build-windows11.sh"],
                       cwd=ROOT, capture_output=True)
    head_sha = hashlib.sha256(r.stdout).hexdigest() if r.returncode == 0 else ""
    check("1b script sha == git HEAD blob sha", r.returncode == 0 and work_sha == head_sha, head_sha)

    text = script.read_text() if script.exists() else ""
    applied = [m.group(2) for m in re.finditer(r'^(PATCH\w*)="\$ROOT/(patches/[^"]+)"', text, re.M)]
    missing = [a for a in applied if not (ROOT / a).is_file()]
    check("2 applied patches exist", bool(applied) and not missing,
          f"{len(applied) - len(missing)}/{len(applied)} missing={missing}")

    env_path = ROOT / "config/a71.env"
    env = parse_env(env_path) if env_path.exists() else {}
    check("3a env names defined (names only)", all(k in env and env[k] for k in REQUIRED_ENV),
          f"names={sorted(env.keys())}")
    ms = resolve(env, "MU_SILICIUM_SRC")
    me = resolve(env, "MU_EDK2_DIR")
    xbl = resolve(env, "A71_STOCK_XBL")
    cx = resolve(env, "A71_CLANG_BIN")
    check("3b MU_SILICIUM_SRC dir + a71.dsc", ms.is_dir() and (ms / "Platforms/Samsung/a71Pkg/a71.dsc").is_file())
    check("3c MU_EDK2_DIR dir + MdeModulePkg + GenFw", me.is_dir() and (me / "MdeModulePkg").is_dir()
          and (me / "BaseTools/Source/C/bin/GenFw").is_file())
    check("3d A71_STOCK_XBL file", xbl.is_file())
    check("3e A71_CLANG_BIN dir + clang exec", cx.is_dir() and (cx / "clang").is_file()
          and os.access(cx / "clang", os.X_OK))

    vroot = ROOT / "vendor/dwc3-host/Binaries"
    vmiss = [v for v in VENDOR if not (vroot / v).is_file()]
    check("4 dwc3-host vendor 5/5", not vmiss, f"missing={vmiss}")

    dsl = ROOT / "acpi/merged8/a71-merged8.dsl"
    check("5a merged8 DSL exists sha/size", dsl.is_file() and dsl.stat().st_size == DSDT_DSL_SIZE
          and sha256(dsl) == DSDT_DSL_SHA, f"size={dsl.stat().st_size if dsl.exists() else '-'} sha={sha256(dsl) if dsl.exists() else '-'}")
    # Script itself compiles DSL (fd-build-windows11.sh: iasl -vw 6035 -p $SCRATCH/DSDT $MERGED6_DSL).
    try:
        if SCRATCH.exists():
            shutil.rmtree(SCRATCH)
        SCRATCH.mkdir(parents=True, exist_ok=True)
        r2 = subprocess.run(["iasl", "-vw", "6035", "-p", str(SCRATCH / "DSDT"), str(dsl)],
                            capture_output=True, text=True)
        aml = SCRATCH / "DSDT.aml"
        ok = r2.returncode == 0 and aml.is_file()
        check("5b iasl -vw 6035 rc0 (script-default path)", ok, f"rc={r2.returncode}")
        check("5c AML sha/size == recorded", ok and aml.stat().st_size == AML_SIZE and sha256(aml) == AML_SHA,
              f"size={aml.stat().st_size if ok else '-'} sha={sha256(aml) if ok else '-'}")
    except Exception as e:  # iasl missing etc.
        check("5b iasl -vw 6035 rc0 (script-default path)", False, type(e).__name__)
        check("5c AML sha/size == recorded", False)
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        try:
            SCRATCH.parent.rmdir()
        except OSError:
            pass

    free = shutil.disk_usage(ROOT).free
    check("6 disk free >= build need", free >= BUILD_NEED, f"free={free} need={BUILD_NEED}")

    smiss = []
    for rel, want in SENTINELS.items():
        p = ms / rel
        if not p.is_file() or sha256(p) != want:
            smiss.append(rel)
    check("7 MU_SILICIUM_SRC sentinel shas (10 files)", not smiss, f"mismatch={smiss}")

    print(f"{'FAIL' if fails else 'PASS'} total fails={fails} seed={seed}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
