#!/usr/bin/env python3
"""EXCHANDLER harness: binary string asserts on FD10 DxeCore + ArmCpuDxe blobs.
Stdlib only. Normal run writes nothing (except --seed, scratch tmp/phase-exchandler/).
Exit 0 PASS, 1 FAIL."""
import argparse, pathlib, sys

ROOT = pathlib.Path("/home/signalss/galaxy-a71-win11arm")

def find_blobs():
    cands_dx = [
        ROOT/"tmp/phase-fd10/uefi/Build/a71Pkg/DEBUG_CLANGPDB/AARCH64/MdeModulePkg/Core/Dxe/DxeMain/DEBUG/DxeCore.efi",
        pathlib.Path("/home/signalss/a71/uefi/Build/a71Pkg/DEBUG_CLANGPDB/AARCH64/MdeModulePkg/Core/Dxe/DxeMain/DEBUG/DxeCore.efi"),
    ]
    cands_cpu = [
        ROOT/"tmp/phase-fd10/uefi/Build/a71Pkg/DEBUG_CLANGPDB/AARCH64/ArmPkg/Drivers/CpuDxe/CpuDxe/DEBUG/ArmCpuDxe.efi",
        pathlib.Path("/home/signalss/a71/uefi/Build/a71Pkg/DEBUG_CLANGPDB/AARCH64/ArmPkg/Drivers/CpuDxe/CpuDxe/DEBUG/ArmCpuDxe.efi"),
    ]
    dx = next((p for p in cands_dx if p.exists()), None)
    cpu = next((p for p in cands_cpu if p.exists()), None)
    # glob fallback under known roots
    if dx is None:
        hits = list((ROOT/"tmp").glob("**/DxeMain/DEBUG/DxeCore.efi")) if (ROOT/"tmp").exists() else []
        dx = hits[0] if hits else None
    if cpu is None:
        hits = list((ROOT/"tmp").glob("**/CpuDxe/DEBUG/ArmCpuDxe.efi")) if (ROOT/"tmp").exists() else []
        cpu = hits[0] if hits else None
    return dx, cpu

# Handler format fragments: exact substrings (binary splits at \n, so fragments)
HANDLER_STRINGS = [
    b"%a Exception at 0x%016lx",                       # header (CpuExceptionHandlerLib.c:307)
    b"Synchronous", b"SError",                          # type strings (:38-43)
    b"Recursive exception occurred while dumping the CPU state",  # :300
    b"PC 0x%012lx (0x%012lx+0x%08x) [ 0] %a",           # :326
    b"PC 0x%012lx",                                     # :333/:364
    b"  X0 0x%016lx   X1 0x%016lx   X2 0x%016lx   X3 0x%016lx",  # :385
    b" X28 0x%016lx   FP 0x%016lx   LR 0x%016lx",       # :392
    b"  V0 0x%016lx %016lx   V1 0x%016lx %016lx",       # :396
    b"  SP 0x%016lx  ELR 0x%016lx  SPSR 0x%08lx  FPSR 0x%08lx",   # :413 (pre-\n part)
    b" ESR 0x%08lx          FAR 0x%016lx",              # :413 (post-\n part)
    b" ESR : EC 0x%02x  IL 0x%x  ISS 0x%08x",           # :415
    b"Data abort", b"Instruction abort",                # :167/:174 via Describe
    b"Translation fault, zeroth level",                 # :76
    b"Permission fault, first level",                   # :90
    b"Synchronous external abort on translation table walk, zeroth level",  # :104
    b"Stack dump:",                                     # :419
    b"Unknown exception type %d",                       # :267
    b"CpuExceptionHandlerLib.c",                        # assert __FILE_NAME__
]

def check_blob(path, label, failures):
    data = path.read_bytes()
    for s in HANDLER_STRINGS:
        if s not in data:
            failures.append(f"{label}: MISSING {s!r}")
        else:
            print(f"  ok {label}: {s[:48]!r}")
    # No handler dump format contains 'Length' (source-checked; binary fragments above all Length-free)
    for s in HANDLER_STRINGS:
        assert b"Length" not in s, f"handler format carries Length: {s!r}"
    # Sanity: DxeCore blob DOES carry the Length assert strings (discriminator, not handler)
    return data

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dxecore")
    ap.add_argument("--armcpudxe")
    ap.add_argument("--seed", action="store_true", help="flip header byte in tmp copy, expect FAIL")
    args = ap.parse_args()
    failures = []
    if args.seed:
        dx, _ = find_blobs()
        if dx is None:
            print("FAIL seed: source DxeCore.efi not found"); return 1
        seeddir = ROOT/"tmp/phase-exchandler/seed"; seeddir.mkdir(parents=True, exist_ok=True)
        seedpath = seeddir/"DxeCore.efi"
        data = bytearray(dx.read_bytes())
        idx = data.find(b"%a Exception at 0x%016lx")
        assert idx > 0
        data[idx] ^= 0xFF  # flip '%' byte
        seedpath.write_bytes(bytes(data))
        print(f"seed: flipped byte at offset {idx} in {seedpath}")
        dx_path = seedpath
        cpu_path = None
    else:
        dx_path = pathlib.Path(args.dxecore) if args.dxecore else find_blobs()[0]
        cpu_path = pathlib.Path(args.armcpudxe) if args.armcpudxe else find_blobs()[1]
    if dx_path is None or not pathlib.Path(dx_path).exists():
        print("FAIL: DxeCore.efi not found"); return 1
    print(f"DxeCore blob: {dx_path} ({pathlib.Path(dx_path).stat().st_size} B)")
    dxdata = check_blob(pathlib.Path(dx_path), "DxeCore", failures)
    # Discriminator strings present in DxeCore (assert/info, NOT handler dump)
    for s in [b"Length >= MinimalMemorySizeNeeded", b"(*Length & 0xFFF) == 0",
              b"  BaseAddress - 0x%lx Length - 0x%lx MinimalMemorySizeNeeded - 0x%lx"]:
        if s not in dxdata:
            failures.append(f"DxeCore: MISSING discriminator {s!r}")
        else:
            print(f"  ok DxeCore discriminator: {s[:48]!r}")
    if cpu_path and pathlib.Path(cpu_path).exists():
        print(f"ArmCpuDxe blob: {cpu_path} ({pathlib.Path(cpu_path).stat().st_size} B)")
        check_blob(pathlib.Path(cpu_path), "ArmCpuDxe", failures)
    elif not args.seed:
        failures.append("ArmCpuDxe.efi not found")
    # Source check (optional, if feed present): handler src carries no 'Length'
    src = pathlib.Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/UefiCpuPkg/Library/CpuExceptionHandlerLib/AArch64/CpuExceptionHandlerLib.c")
    fdtree_src = ROOT/"tmp/phase-fd10/uefi/Mu_Basecore/UefiCpuPkg/Library/CpuExceptionHandlerLib/AArch64/CpuExceptionHandlerLib.c"
    for cand in (fdtree_src, src):
        if cand.exists():
            txt = cand.read_text(errors="ignore")
            if "Length" in txt:
                failures.append(f"handler source {cand} contains 'Length'")
            else:
                print(f"  ok source Length-free: {cand}")
            break
    if failures:
        print(f"FAIL ({len(failures)}):")
        for f in failures: print(" ", f)
        return 1
    print("PASS")
    return 0

if __name__ == "__main__":
    sys.exit(main())
