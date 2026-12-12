#!/usr/bin/env python3
"""MODENTRY1 harness (stdlib only, read-only trees, nice -n 10, <=30s).

Live re-read of SiliciumPkg Sec ModuleEntryPoint.S: asserts size/lines/sha,
_ModuleEntryPoint :15, call/branch lines in order, PlatformAssemblyInitialize
:23 < SecEntry load :63 < blr x1 :70, pre-call slice :15-:22 + EL/stack
token x0s before first bl. --seed: scratch copy in tmp/phase-modentry1/,
PlatformAssemblyInitialize->PlatformAssemblyInitializ9 flip, checks against
seed copy must FAIL rc1. Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-modentry1"
CALLER = Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/AArch64/ModuleEntryPoint.S")
EXPECTED_SHA = "1cb5a13059605947d4b8998279d054a68d788824407f2a19f6a8178509139e39"
TOKEN = "PlatformAssemblyInitialize"
CALLS = [
    (23, "bl    ASM_PFX (PlatformAssemblyInitialize)"),
    (33, "bl    ASM_PFX (ArmEnableVFP)"),
    (37, "1:bl    ASM_PFX (SetupExceptionLevel1)"),
    (38, "b     ASM_PFX (MainEntryPoint)"),
    (39, "2:bl    ASM_PFX (SetupExceptionLevel2)"),
    (40, "b     ASM_PFX (MainEntryPoint)"),
    (57, "b.lt  0b"),
    (70, "blr   x1"),
    (73, "b     ."),
]
PRE = [
    "ASM_FUNC (_ModuleEntryPoint)",
    "  // Keep the previous stage's x0 (the device tree the bootloader passes) in a",
    "  // callee-saved register; PlatformAssemblyInitialize and ArmEnableVFP may",
    "  // clobber x0. SecEntry receives it as its first argument and publishes it as",
    "  // gSiliciumEntryArgHobGuid for UniXNURamDiskDxe.",
    "  mov   x19, x0",
    "",
    "  // Do Platform Specific Initialization",
]
fails = []


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def lines_of(p):
    return Path(p).read_text(errors="ignore").splitlines()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    if not CALLER.exists():
        print(f"BLOCKED  absent {CALLER}")
        return 2

    target = CALLER
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        target = SCRATCH / "seed-ModuleEntryPoint.S"
        target.write_text(CALLER.read_text(errors="ignore").replace(
            TOKEN, "PlatformAssemblyInitializ9"))
        print(f"SEED  scratch copy {target} {TOKEN}->PlatformAssemblyInitializ9")

    lines = lines_of(target)
    print(f"FILE {CALLER} size={CALLER.stat().st_size} lines={len(lines_of(CALLER))} sha256={sha(CALLER)}")
    for i, l in enumerate(lines, 1):
        if i <= 80:
            print(f"  L{i}: {l!r}")
    check(".S size==1885 lines==73 sha256 MATCH",
          (target.stat().st_size, len(lines), sha(target)) == (1885, 73, EXPECTED_SHA),
          f"{target.stat().st_size}/{len(lines)}/{sha(target)}")
    check(":15 ASM_FUNC (_ModuleEntryPoint)",
          len(lines) > 14 and lines[14] == "ASM_FUNC (_ModuleEntryPoint)",
          lines[14] if len(lines) > 14 else "<short>")

    pat = re.compile(r"^(?:\d+:)?(?:blr|bl|b\.lt|b)\s")
    calls = [(i + 1, l.strip()) for i, l in enumerate(lines) if pat.match(l.strip())]
    print(f"CALLS {calls}")
    check("call/branch lines ==9 verbatim in order", calls == CALLS, str(calls))
    check("first bl :23 PlatformAssemblyInitialize",
          len(lines) >= 23 and lines[22] == "  bl    ASM_PFX (PlatformAssemblyInitialize)",
          lines[22].strip() if len(lines) >= 23 else "<short>")
    check("SecEntry load :63 ldr x1 + blr :70 x1",
          len(lines) >= 70 and lines[62].strip() == "ldr   x1, =ASM_PFX (SecEntry)"
          and lines[69].strip() == "blr   x1",
          f"{lines[62].strip()!r}/{lines[69].strip()!r}" if len(lines) >= 70 else "<short>")
    check("order :23 PlatformAssemblyInitialize < :63 SecEntry < :70 blr x1",
          len(calls) >= 1 and calls[0][0] == 23 and 63 < 70
          and len(lines) >= 70 and TOKEN in lines[22] and "SecEntry" in lines[62],
          f"{calls[0] if calls else ''} / L63={lines[62].strip() if len(lines)>62 else ''!r}")

    pre = lines[14:22]
    check("pre-call slice :15-:22 verbatim (only mov x19,x0 :20)", pre == PRE, str(pre))
    for tok in ("CurrentEL", "mrs", "msr", "EL1_OR_EL2", "mov   sp"):
        hits_pre = [i + 15 for i, l in enumerate(pre) if tok in l]
        hits_all = [i + 1 for i, l in enumerate(lines) if tok in l]
        print(f"TOKEN {tok!r} pre={hits_pre} whole={hits_all}")
        check(f"token {tok!r} x0 before first bl", hits_pre == [], str(hits_pre))
    check("whole CurrentEL x0, mrs x1@27, EL1_OR_EL2 x2@26,36, mov sp x1@51",
          [i + 1 for i, l in enumerate(lines) if "CurrentEL" in l] == []
          and [i + 1 for i, l in enumerate(lines) if "mrs" in l] == [27]
          and [i + 1 for i, l in enumerate(lines) if "EL1_OR_EL2" in l] == [26, 36]
          and [i + 1 for i, l in enumerate(lines) if "mov   sp" in l] == [51])

    plat = (ROOT / "PLATASM1-AUDIT.md").read_text(errors="ignore")
    el3 = (ROOT / "EL3TARGET1-AUDIT.md").read_text(errors="ignore")
    check("PLATASM1-AUDIT quotes caller :23 + prototype :13",
          "bl    ASM_PFX (PlatformAssemblyInitialize)" in plat
          and "PlatformAssemblyInitialize ();" in plat)
    check("EL3TARGET1-AUDIT quotes live order :23/:63/:70 + FD17 :17/:54/:60",
          ":23" in el3 and "ldr   x1, =ASM_PFX (SecEntry)" in el3 and "blr   x1" in el3
          and ":17" in el3 and "blr   x0" in el3)
    audit = ROOT / "MODENTRY1-AUDIT.md"
    check("MODENTRY1-AUDIT verdict token MODENTRY-ORDER-NAMED",
          audit.exists() and "MODENTRY-ORDER-NAMED" in audit.read_text(errors="ignore"))
    check("hash stable in-run (live .S)", sha(CALLER) == EXPECTED_SHA, sha(CALLER))
    print(f"RESULT {'PASS' if not fails else 'FAIL'} fails={len(fails)} seed={args.seed}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
