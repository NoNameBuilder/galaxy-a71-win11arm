#!/usr/bin/env python3
"""WINLOADPROT1 harness (stdlib only, read-only on LIVE trees).

Live re-reads SetWinloadProtection (MemoryAttribute.c:28, span :27-46),
region globals (Winload.c:22-23/:42-43), hook callers
(KernelErrataPatcherLib.c:62/:112), protocol decl + ArmPkg CpuDxe
producer defs/install. --seed flips 'S' of SetWinloadProtection in a
tmp copy (tmp/phase-winloadprot1/seed-ma.c, removed by harness) ->
pinned sha FAIL rc1, production untouched. Exit 0/1/2.
"""
import argparse, hashlib, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-winloadprot1"
AUDIT = ROOT / "WINLOADPROT1-AUDIT.md"
LIVE = Path("/home/signalss/a71/uefi")
MA = "Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/MemoryAttribute.c"
KEP = "Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/KernelErrataPatcherLib.c"
KH = "Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/KernelErrataPatcherLib.h"
WL = "Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/Winload.c"
PH = "Mu_Basecore/MdePkg/Include/Protocol/MemoryAttribute.h"
PM = "Mu_Basecore/ArmPkg/Drivers/CpuDxe/MemoryAttribute.c"
PC = "Mu_Basecore/ArmPkg/Drivers/CpuDxe/CpuDxe.c"
PINS = {
    MA: ("cef98e82440d6384ff18ab5e223c8308cee064f46c7f3994b626b1e8b98c82a2", 1445, 55),
    KEP: ("d493a1a32877220dd5d8832b7579e5ee4b330988b2826acd6c33b284c68ad841", 5243, 199),
    KH: ("542e4fec020fb0045982dcc0295094332db799850896bee4ee87898136400ad0", 686, 40),
    WL: ("ced29f86a0022181c6eedcaa712fee972e575edb6f78208aa2faf734585d95d4", 6219, 223),
    PH: ("191579a90a616c6eca677b112f91ac8273a3f4e422967952b4fed018b0a72936", 6151, 139),
    PM: ("89e3e6c1248783b1ef7b40685fcda25fe580eef981907205f9bf6bb7d5ed499e", 9045, 272),
    PC: ("d593aa745d68c9bca584ddeaf7e7d1c421fca581948e19c1c182a5bc28af58bb", 14533, 497),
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


def block(label):
    global blocked
    blocked = True
    print(f"BLOCKED  {label}")


def lines_of(p):
    return p.read_text(errors="replace").splitlines() if p.exists() else []


def line_is(ls, n, token):
    return 1 <= n <= len(ls) and token in ls[n - 1]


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
    mls = lines_of(paths[MA])
    check("MA :19 proto ptr :24-25 extern mWinloadBase/End :27-29 sig span-open :46 close",
          line_is(mls, 19, "STATIC EFI_MEMORY_ATTRIBUTE_PROTOCOL *mMemoryAttributeProtocol;")
          and line_is(mls, 24, "extern EFI_PHYSICAL_ADDRESS mWinloadBase;")
          and line_is(mls, 25, "extern EFI_PHYSICAL_ADDRESS mWinloadEnd;")
          and line_is(mls, 27, "EFI_STATUS")
          and line_is(mls, 28, "SetWinloadProtection (IN BOOLEAN Enable)")
          and mls[28].strip() == "{" and mls[45].strip() == "}")
    check("MA :31-38 NULL proto->EFI_SUCCESS; zero range->EFI_INVALID_PARAMETER",
          line_is(mls, 31, "if (mMemoryAttributeProtocol == NULL)")
          and line_is(mls, 32, "return EFI_SUCCESS;")
          and line_is(mls, 36, "if (mWinloadBase == 0 || mWinloadEnd == 0)")
          and line_is(mls, 37, "return EFI_INVALID_PARAMETER;"))
    check("MA :41 WinloadLength ALIGN_VALUE((End-Base),EFI_PAGE_SIZE) :44-45 Enable?SetRO:ClearRO ternary",
          line_is(mls, 41, "UINTN WinloadLength = ALIGN_VALUE ((mWinloadEnd - mWinloadBase), EFI_PAGE_SIZE);")
          and line_is(mls, 44, "Enable ? mMemoryAttributeProtocol->SetMemoryAttributes   (mMemoryAttributeProtocol, mWinloadBase, WinloadLength, EFI_MEMORY_RO)")
          and line_is(mls, 45, ": mMemoryAttributeProtocol->ClearMemoryAttributes (mMemoryAttributeProtocol, mWinloadBase, WinloadLength, EFI_MEMORY_RO);"))
    check("MA :52 LocateProtocol gEfiMemoryAttributeProtocolGuid (proto only, not region)",
          line_is(mls, 52, "gBS->LocateProtocol (&gEfiMemoryAttributeProtocolGuid, NULL, (VOID *)&mMemoryAttributeProtocol);"))
    check("KEPLIB no Set/Clear def: MA.c hits==2 both :44-45 call-only",
          [i + 1 for i, l in enumerate(mls) if "SetMemoryAttributes" in l or "ClearMemoryAttributes" in l] == [44, 45])
    check("KH :32 SetWinloadProtection decl",
          line_is(lines_of(paths[KH]), 32, "SetWinloadProtection (IN BOOLEAN Enable);"))
    wls = lines_of(paths[WL])
    check("Winload.c :22-23 globals=0 :37 .text match :42-43 Base+VA / +SizeOfRawData :163-165 winload.sys->GetTextMemory",
          line_is(wls, 22, "EFI_PHYSICAL_ADDRESS mWinloadBase = 0;")
          and line_is(wls, 23, "EFI_PHYSICAL_ADDRESS mWinloadEnd  = 0;")
          and line_is(wls, 37, 'AsciiStrnCmp ((CHAR8 *)SectionHeader[i].Name, ".text"')
          and line_is(wls, 42, "mWinloadBase = Base + SectionHeader[i].VirtualAddress;")
          and line_is(wls, 43, "mWinloadEnd  = mWinloadBase + SectionHeader[i].SizeOfRawData;")
          and line_is(wls, 163, 'AsciiStriCmp (EntryExportName, "winload.sys") == 0')
          and line_is(wls, 165, "GetTextMemory (Base, NtHeader) == EFI_SUCCESS ? TRUE : FALSE"))
    kls = lines_of(paths[KEP])
    check("KEP :60-62 KepAllocatePagesHook sig :108 close; :92 FALSE :99 ApplyPlatform :102 TRUE",
          line_is(kls, 60, "EFI_STATUS") and line_is(kls, 62, "KepAllocatePagesHook (")
          and kls[107].strip() == "}"
          and line_is(kls, 92, "Status = SetWinloadProtection (FALSE);")
          and line_is(kls, 99, "ApplyPlatformErrataPatches (mWinloadBase, mWinloadEnd);")
          and line_is(kls, 102, "Status = SetWinloadProtection (TRUE);"))
    check("KEP :110-112 KepExitBootServicesHook sig :157 close; :139 FALSE :146 PatchTransfer :149 TRUE :156 delegate",
          line_is(kls, 110, "EFI_STATUS") and line_is(kls, 112, "KepExitBootServicesHook (")
          and kls[156].strip() == "}"
          and line_is(kls, 139, "Status = SetWinloadProtection (FALSE);")
          and line_is(kls, 146, "PatchWinloadTransferToKernel (ShellCode, ShellCodeSize);")
          and line_is(kls, 149, "Status = SetWinloadProtection (TRUE);")
          and line_is(kls, 156, "return gBS->ExitBootServices (ImageHandle, MapKey);"))
    check("KEP SetWinloadProtection sites==[92,102,139,149] FALSE/TRUE/FALSE/TRUE",
          [(i + 1, "FALSE" in l) for i, l in enumerate(kls) if "SetWinloadProtection (" in l]
          == [(92, True), (102, False), (139, True), (149, False)])
    phs = lines_of(paths[PH])
    check("PH :53 EFI_SET typedef :92 EFI_CLEAR typedef :135-136 struct fields",
          line_is(phs, 53, "(EFIAPI *EFI_SET_MEMORY_ATTRIBUTES)(")
          and line_is(phs, 92, "(EFIAPI *EFI_CLEAR_MEMORY_ATTRIBUTES)(")
          and line_is(phs, 135, "EFI_SET_MEMORY_ATTRIBUTES      SetMemoryAttributes;")
          and line_is(phs, 136, "EFI_CLEAR_MEMORY_ATTRIBUTES    ClearMemoryAttributes;"))
    pms = lines_of(paths[PM])
    check("PM producer :146 Set def :162-163 RO|RP|XP validate :175 ArmSet(Attrs,Attrs)",
          line_is(pms, 146, "SetMemoryAttributes (")
          and line_is(pms, 162, "if ((Length == 0) ||")
          and line_is(pms, 163, "(Attributes & ~(EFI_MEMORY_RO | EFI_MEMORY_RP | EFI_MEMORY_XP)) != 0")
          and line_is(pms, 175, "return ArmSetMemoryAttributes (BaseAddress, Length, Attributes, Attributes);"))
    check("PM producer :210 Clear def :231-232 validate :265 ArmSet(0,Attrs) :268-272 mMemoryAttribute struct",
          line_is(pms, 210, "ClearMemoryAttributes (")
          and line_is(pms, 231, "if ((Length == 0) ||")
          and line_is(pms, 232, "(Attributes & ~(EFI_MEMORY_RO | EFI_MEMORY_RP | EFI_MEMORY_XP)) != 0")
          and line_is(pms, 265, "return ArmSetMemoryAttributes (BaseAddress, Length, 0, Attributes);")
          and line_is(pms, 268, "EFI_MEMORY_ATTRIBUTE_PROTOCOL  mMemoryAttribute = {")
          and line_is(pms, 270, "SetMemoryAttributes,")
          and line_is(pms, 271, "ClearMemoryAttributes"))
    pcs = lines_of(paths[PC])
    check("PC :437 unconditional install commented; :447 policy gate :450-451 GUID/mMemoryAttribute install",
          line_is(pcs, 437, "// &gEfiMemoryAttributeProtocolGuid, // MU_CHANGE - Only install Memory Attributes on policy")
          and line_is(pcs, 447, "if (gDxeMps.InstallMemoryAttributeProtocol) {")
          and line_is(pcs, 450, "&gEfiMemoryAttributeProtocolGuid,")
          and line_is(pcs, 451, "&mMemoryAttribute,"))
    if AUDIT.exists():
        txt = AUDIT.read_text(errors="replace")
        check("audit tokens present", all(t in txt for t in
              ("WINLOADPROT-REGION-NAMED", "SetWinloadProtection (IN BOOLEAN Enable)",
               "mWinloadBase", "WinloadLength", "EFI_MEMORY_RO",
               "KepAllocatePagesHook", "KepExitBootServicesHook",
               "NO-DEF-IN-KEPLIB", "ArmSetMemoryAttributes",
               "InstallMemoryAttributeProtocol", "MemoryAttribute.c:146")))
    else:
        print("SKIP  audit tokens (WINLOADPROT1-AUDIT.md not written yet)")
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-ma.c"
        tampered = bytearray(paths[MA].read_bytes())
        j = bytes(tampered).find(b"SetWinloadProtection (IN BOOLEAN Enable)")
        check("seed precondition: 'SetWinloadProtection (IN BOOLEAN Enable)' present", j > 0, hex(j))
        tampered[j] ^= 0xFF  # 'S' of SetWinloadProtection
        seed_path.write_bytes(bytes(tampered))
        raw = seed_path.read_bytes()
        check("MemoryAttribute.c sha pinned (seed copy)", sha(raw) == PINS[MA][0], sha(raw)[:12])
        check("seed copy sig count 1->0 (def tampered)",
              raw.count(b"SetWinloadProtection (IN BOOLEAN Enable)") == 0,
              str(raw.count(b"SetWinloadProtection (IN BOOLEAN Enable)")))
        seed_path.unlink(missing_ok=True)
        try:
            SCRATCH.rmdir()
        except OSError:
            pass
        prod = paths[MA].read_bytes()
        check("production MemoryAttribute.c untouched by seed", sha(prod) == PINS[MA][0])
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
