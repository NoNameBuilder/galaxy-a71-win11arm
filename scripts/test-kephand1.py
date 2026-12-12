#!/usr/bin/env python3
"""KEPHAND1 harness (stdlib only, read-only on LIVE source trees).

Live re-reads KernelErrataPatcherLib.c handler table (:62/:112),
MemoryAttribute.c SetWinloadProtection impl (:28), and the lib INF
registration (LIBRARY_CLASS/CONSTRUCTOR, InstallProtocol x0).
--seed flips 'K' of KepAllocatePagesHook in a tmp copy
(tmp/phase-kephand1/seed-kep.c, removed by harness) -> pinned sha
FAIL rc1, production untouched. Exit 0/1/2.
"""
import argparse, hashlib, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-kephand1"
AUDIT = ROOT / "KEPHAND1-AUDIT.md"
LIVE = Path("/home/signalss/a71/uefi")
KEP_REL = "Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/KernelErrataPatcherLib.c"
MA_REL = "Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/MemoryAttribute.c"
INF_REL = "Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/KernelErrataPatcherLib.inf"
H_REL = "Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/KernelErrataPatcherLib.h"
LIB_REL = "Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib"
PINS = {
    KEP_REL: ("d493a1a32877220dd5d8832b7579e5ee4b330988b2826acd6c33b284c68ad841", 5243, 199),
    MA_REL: ("cef98e82440d6384ff18ab5e223c8308cee064f46c7f3994b626b1e8b98c82a2", 1445, 55),
    INF_REL: ("2573cad1b8a757778af18690d3e3d3b56a2c40f3967ca8f8b3b09ca1b443f26a", 916, 40),
    H_REL: ("542e4fec020fb0045982dcc0295094332db799850896bee4ee87898136400ad0", 686, 40),
}
fails = []
blocked = False


def sha(b):
    return hashlib.sha256(b).hexdigest()


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def block(label, detail=""):
    global blocked
    blocked = True
    print(f"BLOCKED  {label}  {detail}")


def lines_of(p):
    return p.read_text(errors="replace").splitlines() if p.exists() else []


def line_is(ls, n, token):
    return 1 <= n <= len(ls) and token in ls[n - 1]


def count(ls, tok):
    return sum(l.count(tok) for l in ls)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    paths = {rel: LIVE / rel for rel in PINS}
    for rel, p in paths.items():
        if not p.exists():
            block(f"missing {rel}")
    if blocked:
        print("RESULT BLOCKED")
        return 2
    for rel, (exp_sha, exp_len, exp_lines) in PINS.items():
        b = paths[rel].read_bytes()
        check(f"pin {rel} sha+len+lines", sha(b) == exp_sha and len(b) == exp_len
              and len(b.decode(errors="replace").splitlines()) == exp_lines,
              f"{sha(b)[:12]} len={len(b)}")
    # Task 1: handler table
    kls = lines_of(paths[KEP_REL])
    check("KEP :60-66 KepAllocatePagesHook sig (EFI_STATUS/EFIAPI/name/Type/MemoryType/Pages/Memory) close :108",
          line_is(kls, 60, "EFI_STATUS") and line_is(kls, 61, "EFIAPI")
          and line_is(kls, 62, "KepAllocatePagesHook (")
          and line_is(kls, 63, "IN     EFI_ALLOCATE_TYPE     Type,")
          and line_is(kls, 64, "IN     EFI_MEMORY_TYPE       MemoryType,")
          and line_is(kls, 65, "IN     UINTN                 Pages,")
          and line_is(kls, 66, "IN OUT EFI_PHYSICAL_ADDRESS *Memory)")
          and kls[107].strip() == "}")
    check("KEP helper :32 KepParseAllocatedMemory :43 EfiLoaderCode :52 IsWinloadMemory",
          line_is(kls, 32, "KepParseAllocatedMemory (")
          and line_is(kls, 43, "if (MemoryType == EfiLoaderCode && LoaderCount < MAX_LOADER_RANGES)")
          and line_is(kls, 52, "IsWinloadMemory (LoaderBase[i], LoaderEnd[i])"))
    check("KEP :71-86 orig AllocatePages, error return, parse guard, restore, CRC32",
          line_is(kls, 71, "Status = mOrigAllocatePages (Type, MemoryType, Pages, Memory);")
          and line_is(kls, 72, "if (EFI_ERROR (Status))") and line_is(kls, 73, "return Status;")
          and line_is(kls, 77, "if (!KepParseAllocatedMemory")
          and line_is(kls, 78, "return EFI_SUCCESS;")
          and line_is(kls, 82, "gBS->AllocatePages = mOrigAllocatePages;")
          and line_is(kls, 85, "gBS->Hdr.CRC32 = 0;")
          and line_is(kls, 86, "CalculateCrc32 (gBS, sizeof (EFI_BOOT_SERVICES), &gBS->Hdr.CRC32)"))
    check("KEP :89-107 range DEBUG, Unprotect(FALSE)+DEBUG+returnSUCCESS, ApplyPlatformErrataPatches, Reprotect(TRUE)+DEBUG",
          line_is(kls, 89, '"[KEP] Winload .text Memory Range = 0x%p - 0x%p\\n", mWinloadBase, mWinloadEnd')
          and line_is(kls, 91, "// Unprotect Winload .text Section")
          and line_is(kls, 92, "Status = SetWinloadProtection (FALSE);")
          and line_is(kls, 94, '"[KEP] Failed to Unprotect Winload .text Section! Status = %r\\n", Status')
          and line_is(kls, 95, "return EFI_SUCCESS;")
          and line_is(kls, 99, "ApplyPlatformErrataPatches (mWinloadBase, mWinloadEnd);")
          and line_is(kls, 101, "// Reprotect Winload .text Section")
          and line_is(kls, 102, "Status = SetWinloadProtection (TRUE);")
          and line_is(kls, 104, '"[KEP] Failed to Reprotect Winload .text Section! Status = %r\\n", Status')
          and line_is(kls, 107, "return EFI_SUCCESS;"))
    check("KEP :110-114 KepExitBootServicesHook sig (ImageHandle/MapKey) close :157",
          line_is(kls, 110, "EFI_STATUS") and line_is(kls, 111, "EFIAPI")
          and line_is(kls, 112, "KepExitBootServicesHook (")
          and line_is(kls, 113, "IN EFI_HANDLE ImageHandle,")
          and line_is(kls, 114, "IN UINTN      MapKey)")
          and kls[156].strip() == "}")
    check("KEP :121-156 restore EBS, CRC32, zero-range goto exit, shellcode goto exit, patch, delegate orig",
          line_is(kls, 121, "gBS->ExitBootServices = mOrigExitBootServices;")
          and line_is(kls, 124, "gBS->Hdr.CRC32 = 0;")
          and line_is(kls, 128, "if (mWinloadBase == 0 || mWinloadEnd == 0)")
          and line_is(kls, 129, "goto exit;")
          and line_is(kls, 133, "GetPlatformShellCode (&ShellCode, &ShellCodeSize);")
          and line_is(kls, 134, "if (ShellCode == NULL || ShellCodeSize == 0)")
          and line_is(kls, 135, "goto exit;")
          and line_is(kls, 139, "Status = SetWinloadProtection (FALSE);")
          and line_is(kls, 142, "goto exit;")
          and line_is(kls, 146, "PatchWinloadTransferToKernel (ShellCode, ShellCodeSize);")
          and line_is(kls, 149, "Status = SetWinloadProtection (TRUE);")
          and line_is(kls, 154, "exit:")
          and line_is(kls, 156, "return gBS->ExitBootServices (ImageHandle, MapKey);"))
    # Task 2: counts + impl
    exp_kep = {"[KEP]": 5, "KEP": 5, "Unprotect": 4, "Reprotect": 4,
               "Unprotect Winload": 4, "Reprotect Winload": 4,
               "Winload": 27, "SetWinloadProtection": 4, "InstallProtocol": 0}
    for tok, exp in exp_kep.items():
        check(f"KEP.c count {tok!r}=={exp}", count(kls, tok) == exp, str(count(kls, tok)))
    check("KEP.c [KEP] lines == 89,94,104,141,151",
          [i + 1 for i, l in enumerate(kls) if "[KEP]" in l] == [89, 94, 104, 141, 151])
    mls = lines_of(paths[MA_REL])
    check("MemoryAttribute.c :27-28 SetWinloadProtection(IN BOOLEAN Enable)",
          line_is(mls, 27, "EFI_STATUS") and line_is(mls, 28, "SetWinloadProtection (IN BOOLEAN Enable)"))
    check("MemoryAttribute.c :31-38 NULL proto -> EFI_SUCCESS silent; zero range -> EFI_INVALID_PARAMETER",
          line_is(mls, 31, "if (mMemoryAttributeProtocol == NULL)")
          and line_is(mls, 32, "return EFI_SUCCESS;")
          and line_is(mls, 36, "if (mWinloadBase == 0 || mWinloadEnd == 0)")
          and line_is(mls, 37, "return EFI_INVALID_PARAMETER;"))
    check("MemoryAttribute.c :41 WinloadLength ALIGN_VALUE page; :44-45 Set/ClearMemoryAttributes EFI_MEMORY_RO ternary",
          line_is(mls, 41, "UINTN WinloadLength = ALIGN_VALUE ((mWinloadEnd - mWinloadBase), EFI_PAGE_SIZE);")
          and line_is(mls, 44, "Enable ? mMemoryAttributeProtocol->SetMemoryAttributes   (mMemoryAttributeProtocol, mWinloadBase, WinloadLength, EFI_MEMORY_RO)")
          and line_is(mls, 45, ": mMemoryAttributeProtocol->ClearMemoryAttributes (mMemoryAttributeProtocol, mWinloadBase, WinloadLength, EFI_MEMORY_RO);"))
    check("MemoryAttribute.c :49-52 LocateMemoryAttributeProtocol LocateProtocol gEfiMemoryAttributeProtocolGuid",
          line_is(mls, 49, "LocateMemoryAttributeProtocol (VOID)")
          and line_is(mls, 52, "gBS->LocateProtocol (&gEfiMemoryAttributeProtocolGuid, NULL, (VOID *)&mMemoryAttributeProtocol);"))
    exp_ma = {"[KEP]": 0, "KEP": 0, "Unprotect": 0, "Reprotect": 0,
              "Unprotect Winload": 0, "Reprotect Winload": 0,
              "Winload": 14, "SetWinloadProtection": 1, "InstallProtocol": 0}
    for tok, exp in exp_ma.items():
        check(f"MemoryAttribute.c count {tok!r}=={exp}", count(mls, tok) == exp, str(count(mls, tok)))
    # Task 3: registration
    ils = lines_of(paths[INF_REL])
    check("INF :10 BASE_NAME :14 LIBRARY_CLASS=KernelErrataPatcherLib|DXE_DRIVER :15 CONSTRUCTOR",
          line_is(ils, 10, "BASE_NAME") and "KernelErrataPatcherLib" in ils[9]
          and line_is(ils, 14, "LIBRARY_CLASS") and "KernelErrataPatcherLib|DXE_DRIVER" in ils[13]
          and line_is(ils, 15, "CONSTRUCTOR") and "KernelErrataPatcherLibConstructor" in ils[14])
    check("INF :18-20 sources KEP.c/MemoryAttribute.c/Winload.c :36 gEfiMemoryAttributeProtocolGuid",
          ils[17].strip() == "KernelErrataPatcherLib.c" and ils[18].strip() == "MemoryAttribute.c"
          and ils[19].strip() == "Winload.c" and line_is(ils, 36, "gEfiMemoryAttributeProtocolGuid"))
    check("KEP.c constructor :183 name :191 CreateEventEx ReadyToBootHandler gEfiEventReadyToBootGuid :194 err->SUCCESS :198 LocateMemoryAttributeProtocol",
          line_is(kls, 183, "KernelErrataPatcherLibConstructor (")
          and line_is(kls, 191, "gBS->CreateEventEx (EVT_NOTIFY_SIGNAL, TPL_CALLBACK, ReadyToBootHandler, NULL, &gEfiEventReadyToBootGuid, &ReadyToBootEvent)")
          and line_is(kls, 192, "if (EFI_ERROR (Status))") and line_is(kls, 194, "return EFI_SUCCESS;")
          and line_is(kls, 198, "return LocateMemoryAttributeProtocol ();"))
    check("KEP.c ReadyToBootHandler :161 saves origs :166-167 assigns hooks :170-171 CloseEvent :178",
          line_is(kls, 161, "ReadyToBootHandler (")
          and line_is(kls, 166, "mOrigExitBootServices = gBS->ExitBootServices;")
          and line_is(kls, 167, "mOrigAllocatePages    = gBS->AllocatePages;")
          and line_is(kls, 170, "gBS->AllocatePages    = KepAllocatePagesHook;")
          and line_is(kls, 171, "gBS->ExitBootServices = KepExitBootServicesHook;")
          and line_is(kls, 178, "gBS->CloseEvent (Event);"))
    libdir = LIVE / LIB_REL
    tot_install = 0
    tot_multi = 0
    for p in sorted(libdir.iterdir()):
        if p.is_file():
            t = p.read_text(errors="replace")
            tot_install += t.count("InstallProtocol")
            tot_multi += t.count("InstallMultipleProtocolInterfaces")
    check("lib-wide InstallProtocol x0 + InstallMultipleProtocolInterfaces x0 (6 files)",
          tot_install == 0 and tot_multi == 0, f"{tot_install}/{tot_multi}")
    check("header :32 SetWinloadProtection decl",
          line_is(lines_of(paths[H_REL]), 32, "SetWinloadProtection (IN BOOLEAN Enable);"))
    if AUDIT.exists():
        txt = AUDIT.read_text(errors="replace")
        check("audit tokens present", all(t in txt for t in
              ("KEPHAND-HANDLERS-NAMED", "KepAllocatePagesHook (", "KepExitBootServicesHook (",
               "SetWinloadProtection", "[KEP]",
               "0x56840", "0x56880", "KernelErrataPatcherLibConstructor",
               "LIBRARY_CLASS", "MemoryAttribute.c:28")))
    else:
        print("SKIP  audit tokens (KEPHAND1-AUDIT.md not written yet)")
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-kep.c"
        tampered = bytearray(paths[KEP_REL].read_bytes())
        j = bytes(tampered).find(b"KepAllocatePagesHook (")
        check("seed precondition: 'KepAllocatePagesHook (' present in tmp copy source", j > 0, hex(j))
        tampered[j] ^= 0xFF  # 'K' of KepAllocatePagesHook
        seed_path.write_bytes(bytes(tampered))
        raw = seed_path.read_bytes()
        check("KernelErrataPatcherLib.c sha pinned (seed copy)", sha(raw) == PINS[KEP_REL][0], sha(raw)[:12])
        check("seed copy 'KepAllocatePagesHook (' count 1->0 (def tampered)", raw.count(b"KepAllocatePagesHook (") == 0,
              str(raw.count(b"KepAllocatePagesHook (")))
        seed_path.unlink(missing_ok=True)
        try:
            SCRATCH.rmdir()
        except OSError:
            pass
        prod = paths[KEP_REL].read_bytes()
        check("production KernelErrataPatcherLib.c untouched by seed", sha(prod) == PINS[KEP_REL][0])
    if blocked:
        print("RESULT BLOCKED")
        return 2
    if fails:
        print(f"RESULT FAIL ({len(fails)}): {fails}")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
