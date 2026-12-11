#!/usr/bin/env python3
"""SECMAIN harness: SecMain failure-branch tokens (FD10, host-only).

Stdlib only, writes nothing except --seed tmp copy under
tmp/phase-secmain/seed/. Exit 0 PASS, 1 FAIL, 2 usage/missing explicit path.

Sources snapshot-first (tmp/phase-fd10/uefi/... in this repo), else live
/home/signalss/a71/uefi/..., else embedded FALLBACK excerpts (--fallback
forces the embedded path). Asserts every SecMain/post-heap failure-branch
token: Sec.c silent/printed returns, SecEntry vector ASSERT, entrypoint
`b .` spin, MemoryInitPei MMU/Validate branches, Hob.c CreateHob/align
ASSERTs, PlatformPei always-SUCCESS, PrePiLib LoadPeCoff/DxeCore-jump
branches, FwVol.c FV/FFS/LZMA branches. Print suppression (FD10 mask
ERROR+INFO) is cited from DXESEQ/DEBUGCAP audits, not re-derived here.
Seed: --seed copies ModuleEntryPoint.S to tmp/phase-secmain/seed/, flips
the deadloop token `b     .` -> `b     MainEntryPoint`, reruns the
entrypoint checks -> FAIL exit 1.
"""
import argparse, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SNAP = ROOT / "tmp/phase-fd10/uefi"
LIVE = Path("/home/signalss/a71/uefi")

RELS = {
    "sec": "Silicon/Silicium/SiliciumPkg/Sec/Sec.c",
    "entrypoint": "Silicon/Silicium/SiliciumPkg/Sec/AArch64/ModuleEntryPoint.S",
    "archsec": "Silicon/Silicium/SiliciumPkg/Sec/AArch64/ArchSec.c",
    "meminit": "Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c",
    "platformpei": "Silicon/Qualcomm/QcomPkg/Library/PlatformPeiLib/PlatformPei.c",
    "prepi": "Mu_Basecore/EmbeddedPkg/Library/PrePiLib/PrePiLib.c",
    "fwvol": "Mu_Basecore/EmbeddedPkg/Library/PrePiLib/FwVol.c",
    "hob": "Mu_Basecore/EmbeddedPkg/Library/PrePiHobLib/Hob.c",
}

FALLBACK = {
    "sec": (
        'PlatformInitialize ();\n'
        'Status = SerialPortInitialize ();\nif (EFI_ERROR (Status)) {\n  return;\n}\n'
        'PrintFirmwareVersion ();\n'
        'Status = InitializeMemory ();\nif (EFI_ERROR (Status)) {\n  return;\n}\n'
        'BuildCpuHob (ArmGetPhysicalAddressBits (), PcdGet8 (PcdPrePiCpuIoSize));\n'
        'Status = PlatformPeim ();\nif (EFI_ERROR (Status)) {\n  return;\n}\n'
        'ProcessLibraryConstructorList ();\n'
        'BuildGuidDataHob (&gSiliciumEntryArgHobGuid, &EntryArg, sizeof (EntryArg));\n'
        'Status = DecompressFirstFv ();\nif (EFI_ERROR (Status)) {\n'
        '  DEBUG ((EFI_D_ERROR, "Failed to Decompress FV! Status = %r\\n", Status));\n  return;\n}\n'
        'Status = LoadDxeCoreFromFv (NULL, 0);\nif (EFI_ERROR (Status)) {\n'
        '  DEBUG ((EFI_D_ERROR, "Failed to Load DXE Core! Status = %r\\n", Status));\n}\n'
        'ASSERT (((UINTN)SecVectorTable & ARM_VECTOR_TABLE_ALIGNMENT) == 0);\n'
        'SecMain (EntryArg);\n'
        'if (UefiMemoryBase == 0 && UefiMemorySize == 0) {\n'
        '  DEBUG ((EFI_D_ERROR, "Failed to Locate \\"DXE Heap\\" Memory Region!\\n"));\n'
        '  return EFI_NOT_FOUND;\n}\n'
        'HobList = HobConstructor ((VOID *)UefiMemoryBase, UefiMemorySize, (VOID *)UefiMemoryBase, (VOID *)(UefiMemoryBase + UefiMemorySize));\n'
        'PrePeiSetHobList (HobList);\n'
        'Status = MemoryPeim (UefiMemoryBase, UefiMemorySize);\n'
        'if (EFI_ERROR (Status)) {\n  return Status;\n}\n'
    ),
    "entrypoint": '  blr   x1\n\n  // Do Infinite Spin\n  b     .\n',
    "archsec": 'CharCount = AsciiSPrint (Buffer, sizeof (Buffer), "SError/Abort Exception at 0x%llx\\n", LR);\n  CpuDeadLoop ();\n',
    "meminit": (
        'DEBUG ((EFI_D_ERROR, "\\"%a\\" (0x%llx) and \\"%a\\" (0x%llx) Overlap!\\n", CurrentRegion->Name, CurrentRegion->Address, NextRegion->Name, NextRegion->Address));\n'
        'if (IsInvalid) {\n  CpuDeadLoop ();\n}\n'
        'GetMemoryMap (&MemoryDescriptor, &MemoryDescriptorCount);\n'
        'ValidateMemoryMap (MemoryDescriptor, MemoryDescriptorCount);\n'
        'AddHob (MemoryDescriptor[i]);\n'
        'Status = ArmConfigureMmu (MemoryTable, &TranslationTableBase, &TranslationTableSize);\n'
        'if (EFI_ERROR (Status)) {\n'
        '  DEBUG ((EFI_D_ERROR, "Failed to Configure MMU! Status = %r\\n", Status));\n  return Status;\n}\n'
    ),
    "platformpei": (
        'EFI_STATUS\nEFIAPI\nPlatformPeim ()\n{\n'
        '  BuildFvHob (PcdGet64 (PcdFvBaseAddress), PcdGet32 (PcdFvSize));\n'
        '  GetXblHobAddresses (&SchedulerInterfaceAddr, &DtbExtensionAddr);\n'
        '  BuildXblHobs (SchedulerInterfaceAddr, DtbExtensionAddr);\n'
        '  return EFI_SUCCESS;\n}\n'
    ),
    "prepi": (
        'Status = PeCoffLoaderGetImageInfo (&ImageContext);\n  ASSERT_EFI_ERROR (Status);\n'
        'ASSERT (Buffer != 0);\n'
        'Status = PeCoffLoaderLoadImage (&ImageContext);\n  ASSERT_EFI_ERROR (Status);\n'
        'Status = PeCoffLoaderRelocateImage (&ImageContext);\n  ASSERT_EFI_ERROR (Status);\n'
        'Status = FfsAnyFvFindFirstFile (EFI_FV_FILETYPE_DXE_CORE, &VolumeHandle, &FileHandle);\n'
        'Status = FfsAnyFvFindFirstFile (EFI_FV_FILETYPE_FIRMWARE_VOLUME_IMAGE, &VolumeHandle, &FileHandle);\n'
        'Status = FfsProcessFvFile (FileHandle, VolumeHandle);\n'
        'if (StackSize == 0) {\n'
        '    ((DXE_CORE_ENTRY_POINT)(UINTN)EntryPoint)(Hob);\n  }\n'
        'DEBUG ((DEBUG_ERROR, "DxeCore returned\\n"));\n  ASSERT (FALSE);\n'
        'Hob.Raw = GetNextHob (EFI_HOB_TYPE_MEMORY_ALLOCATION, GET_NEXT_HOB (Hob));\n'
        '  ASSERT (FALSE);\n'
        'Status = FfsFindSectionDataWithHook (EFI_SECTION_PE32, NULL, FileHandle, &PeCoffImage, NULL);\n'
        'if (EFI_ERROR (Status)) {\n    return Status;\n  }\n'
    ),
    "fwvol": (
        'if (CalculateHeaderChecksum (FfsFileHeader) != 0) {\n          ASSERT (FALSE);\n'
        'while (1) {\n    Status = FfsFindNextVolume (Instance++, VolumeHandle);\n'
        'if (FwVolHeader.Signature != EFI_FVH_SIGNATURE) {\n    return EFI_INVALID_PARAMETER;\n  }\n'
        'DEBUG ((DEBUG_ERROR, "Decompress GetInfo Failed - %r\\n", Status));\n'
        'DEBUG ((DEBUG_ERROR, "Decompress Failed - %r\\n", Status));\n'
        'ASSERT (SectionLength != 0);\n'
        'Status = FfsGetVolumeInfo (FvImageHandle, &FvImageInfo);\n  ASSERT_EFI_ERROR (Status);\n'
        'Status = FfsGetVolumeInfo (ParentVolumeHandle, &ParentVolumeInfo);\n  ASSERT_EFI_ERROR (Status);\n'
        'if (FvBuffer == NULL) {\n      return EFI_OUT_OF_RESOURCES;\n    }\n'
    ),
    "hob": (
        'if (FreeMemory < HobLength) {\n    return NULL;\n  }\n'
        'Hob = CreateHob (EFI_HOB_TYPE_RESOURCE_DESCRIPTOR, sizeof (EFI_HOB_RESOURCE_DESCRIPTOR));\n  ASSERT (Hob != NULL);\n'
        'ASSERT (\n    IS_ALIGNED (BaseAddress, EFI_PAGE_SIZE) &&\n    IS_ALIGNED (Length, EFI_PAGE_SIZE)\n    );\n'
        'Hob = CreateHob (EFI_HOB_TYPE_MEMORY_ALLOCATION, sizeof (EFI_HOB_MEMORY_ALLOCATION_MODULE));\n  ASSERT (Hob != NULL);\n'
        'Hob = CreateHob (EFI_HOB_TYPE_FV, sizeof (EFI_HOB_FIRMWARE_VOLUME));\n  ASSERT (Hob != NULL);\n'
        'Hob = CreateHob (EFI_HOB_TYPE_CPU, sizeof (EFI_HOB_CPU));\n  ASSERT (Hob != NULL);\n'
    ),
}

fails = []
def check(name, ok, detail=""):
    print(f"{'ok  ' if ok else 'FAIL'} {name}" + (f"  [{detail}]" if detail else ""))
    if not ok:
        fails.append(name)

def load(key, force_fallback=False, override=None):
    if override:
        p = Path(override)
        if p.exists():
            return p.read_text(errors="replace"), str(p)
        return None, f"MISSING explicit {p}"
    if force_fallback:
        return FALLBACK[key], f"FALLBACK embedded excerpt ({RELS[key]})"
    for base, tag in ((SNAP, "snapshot"), (LIVE, "live")):
        p = base / RELS[key]
        if p.exists():
            return p.read_text(errors="replace"), f"{tag} {p}"
    return FALLBACK[key], f"FALLBACK embedded excerpt ({RELS[key]})"

def win_after(text, anchor, n=400):
    i = text.find(anchor)
    return text[i:i + n] if i >= 0 else ""

def entrypoint_checks(ep, tag=""):
    check(f"{tag}entrypoint SecEntry call (blr x1) precedes spin",
          "blr   x1" in ep and ep.find("blr   x1") < ep.rfind("b     ."))
    # the deadloop token itself (seed flips exactly this)
    check(f"{tag}entrypoint deadloop token 'b     .' present",
          bool(re.search(r"^\s*b\s+\.\s*$", ep, re.M)))
    check(f"{tag}entrypoint spin labelled 'Do Infinite Spin'", "Do Infinite Spin" in ep)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    ap.add_argument("--fallback", action="store_true")
    ap.add_argument("--entrypoint-s", default=None)
    a = ap.parse_args()

    if a.seed:
        src, prov = load("entrypoint", a.fallback)
        if src is None:
            print(f"FAIL load entrypoint  [{prov}]"); return 2
        seed_dir = ROOT / "tmp/phase-secmain/seed"
        seed_dir.mkdir(parents=True, exist_ok=True)
        seed_path = seed_dir / "ModuleEntryPoint.S"
        mutated = re.sub(r"b\s+\.(?=\s*$)", "b     MainEntryPoint", src, count=1, flags=re.M)
        assert mutated != src, "seed deadloop token not found in source"
        seed_path.write_text(mutated)
        print(f"seed: {seed_path} (deadloop 'b .' -> 'b MainEntryPoint' flip)")
        entrypoint_checks(mutated, tag="seed ")
        print("RESULT " + ("FAIL (seed, expected)" if fails else "PASS (seed UNEXPECTED)"))
        return 1 if fails else 0

    texts = {}
    for k in RELS:
        ov = a.entrypoint_s if k == "entrypoint" else None
        t, prov = load(k, a.fallback, ov)
        if t is None:
            print(f"FAIL load {k}  [{prov}]"); return 2
        texts[k] = t
        if "FALLBACK" in prov:
            print(f"note {k}: {prov}")

    sec = texts["sec"]
    # --- Sec.c flow order (SecMain) ---
    order = ["PlatformInitialize ();", "SerialPortInitialize ();", "PrintFirmwareVersion ();",
             "InitializeMemory ();", "BuildCpuHob (", "PlatformPeim ();",
             "ProcessLibraryConstructorList ();", "gSiliciumEntryArgHobGuid",
             "DecompressFirstFv ();", "LoadDxeCoreFromFv (NULL, 0);"]
    pos = [sec.find(s) for s in order]
    check("SecMain call order Serial->Heap->Cpu->PlatformPei->Ctors->FV->DxeCore",
          all(p >= 0 for p in pos) and pos == sorted(pos), f"pos={pos}")

    # --- Sec.c branches: prints before spin ---
    check("heap-not-found: DEBUG Failed to Locate before EFI_NOT_FOUND return",
          'Failed to Locate \\"DXE Heap\\" Memory Region!' in win_after(sec, "UefiMemoryBase == 0 && UefiMemorySize == 0", 300)
          and "return EFI_NOT_FOUND;" in win_after(sec, "UefiMemoryBase == 0 && UefiMemorySize == 0", 300))
    check("SerialPortInitialize failure: silent return (no DEBUG in window)",
          "if (EFI_ERROR (Status))" in win_after(sec, "SerialPortInitialize ();", 120)
          and "DEBUG" not in win_after(sec, "SerialPortInitialize ();", 120)
          and "return;" in win_after(sec, "SerialPortInitialize ();", 120))
    check("InitializeMemory failure (SecMain): silent return, no DEBUG in window",
          "DEBUG" not in win_after(sec, "Status = InitializeMemory ();", 120)
          and "return;" in win_after(sec, "Status = InitializeMemory ();", 120))
    check("MemoryPeim failure (InitializeMemory): return Status no local DEBUG",
          "DEBUG" not in win_after(sec, "Status = MemoryPeim (UefiMemoryBase, UefiMemorySize);", 160)
          and "return Status;" in win_after(sec, "Status = MemoryPeim (UefiMemoryBase, UefiMemorySize);", 160))
    check("PlatformPeim failure (SecMain): silent return, no DEBUG in window",
          "DEBUG" not in win_after(sec, "Status = PlatformPeim ();", 120)
          and "return;" in win_after(sec, "Status = PlatformPeim ();", 120))
    check("DecompressFirstFv failure: DEBUG Failed to Decompress FV! before return",
          'DEBUG ((EFI_D_ERROR, "Failed to Decompress FV! Status = %r\\n", Status));' in win_after(sec, "DecompressFirstFv ();", 260)
          and "return;" in win_after(sec, "DecompressFirstFv ();", 260))
    loadwin = win_after(sec, "LoadDxeCoreFromFv (NULL, 0);", 260)
    check("LoadDxeCoreFromFv failure: DEBUG Failed to Load DXE Core! and NO return (fall-through to spin)",
          'DEBUG ((EFI_D_ERROR, "Failed to Load DXE Core! Status = %r\\n", Status));' in loadwin
          and "return" not in loadwin)
    check("SecEntry vector-table ASSERT token",
          "ASSERT (((UINTN)SecVectorTable & ARM_VECTOR_TABLE_ALIGNMENT) == 0);" in sec)
    check("HobConstructor+PrePeiSetHobList (heap success path, no failure branch)",
          "HobConstructor ((VOID *)UefiMemoryBase, UefiMemorySize, (VOID *)UefiMemoryBase, (VOID *)(UefiMemoryBase + UefiMemorySize))" in sec
          and "PrePeiSetHobList (HobList);" in sec)

    # --- entry asm + exception fault path ---
    entrypoint_checks(texts["entrypoint"])
    arch = texts["archsec"]
    check("SEC exception entry prints exception line then CpuDeadLoop (ArchSec)",
          "Exception at 0x%llx" in arch and "CpuDeadLoop ();" in arch)

    # --- MemoryInitPei call order vs branches ---
    mi = texts["meminit"]
    seq = [mi.find(s) for s in ("GetMemoryMap (&MemoryDescriptor", "ValidateMemoryMap (MemoryDescriptor",
                                "AddHob (MemoryDescriptor[i])", "ArmConfigureMmu (MemoryTable")]
    check("MemoryPeim order GetMemoryMap<Validate<AddHob loop<ArmConfigureMmu",
          all(p >= 0 for p in seq) and seq == sorted(seq), f"seq={seq}")
    check("Validate overlap: DEBUG Overlap! + CpuDeadLoop tokens (VALMEM: ruled out FD10)",
          "Overlap!" in mi and "CpuDeadLoop ();" in mi)
    check("ArmConfigureMmu failure: DEBUG Failed to Configure MMU! before return Status",
          'DEBUG ((EFI_D_ERROR, "Failed to Configure MMU! Status = %r\\n", Status));' in win_after(mi, "ArmConfigureMmu (MemoryTable", 300)
          and "return Status;" in win_after(mi, "ArmConfigureMmu (MemoryTable", 300))

    # --- PlatformPei: always SUCCESS (SecMain PlatformPeim branch dead) ---
    pp = texts["platformpei"]
    body = pp[pp.find("PlatformPeim ()"):]
    check("PlatformPeim returns only EFI_SUCCESS (no error return in body)",
          "return EFI_SUCCESS;" in body and "return EFI_" not in body.replace("return EFI_SUCCESS;", ""))

    # --- Hob.c overflow / alignment ASSERTs ---
    hob = texts["hob"]
    check("CreateHob overflow: FreeMemory < HobLength -> return NULL (silent, callers ASSERT)",
          "if (FreeMemory < HobLength)" in hob and "return NULL;" in win_after(hob, "if (FreeMemory < HobLength)", 120))
    check("BuildMemoryAllocationHob align ASSERT (IS_ALIGNED Base+Length, macro = &0xFFF form)",
          "IS_ALIGNED (Length, EFI_PAGE_SIZE)" in hob)
    check("Hob builders ASSERT Hob != NULL after CreateHob (>=4 sites)",
          hob.count("ASSERT (Hob != NULL);") >= 4, f"count={hob.count('ASSERT (Hob != NULL);')}")

    # --- PrePiLib: DxeCore load + jump ---
    pre = texts["prepi"]
    check("DecompressFirstFv seeks FIRMWARE_VOLUME_IMAGE then FfsProcessFvFile",
          "EFI_FV_FILETYPE_FIRMWARE_VOLUME_IMAGE" in pre and "FfsProcessFvFile (FileHandle, VolumeHandle);" in pre)
    check("LoadDxeCoreFromFv(NULL) seeks DXE_CORE via FfsAnyFvFindFirstFile",
          "FfsAnyFvFindFirstFile (EFI_FV_FILETYPE_DXE_CORE, &VolumeHandle, &FileHandle);" in pre)
    check("PE32 section find failure returns Status silently (no DEBUG in window)",
          "DEBUG" not in win_after(pre, "FfsFindSectionDataWithHook (EFI_SECTION_PE32", 220)
          and "return Status;" in win_after(pre, "FfsFindSectionDataWithHook (EFI_SECTION_PE32", 220))
    check("LoadPeCoffImage ASSERT_EFI_ERROR x>=3 + ASSERT Buffer!=0",
          pre.count("ASSERT_EFI_ERROR (Status);") >= 3 and "ASSERT (Buffer != 0);" in pre,
          f"count={pre.count('ASSERT_EFI_ERROR (Status);')}")
    check("DxeCore jump: StackSize==0 current-stack call to EntryPoint, never returns",
          "if (StackSize == 0)" in pre and "((DXE_CORE_ENTRY_POINT)(UINTN)EntryPoint)(Hob);" in pre)
    check("DxeCore-returned path: DEBUG DxeCore returned + ASSERT(FALSE)",
          'DEBUG ((DEBUG_ERROR, "DxeCore returned\\n"));' in pre
          and re.search(r"DxeCore returned\\n.*ASSERT \(FALSE\);", pre, re.S) is not None)
    check("AllocateCodePages ASSERT(FALSE) when alloc HOB not found",
          bool(re.search(r"Hob\.Raw = GetNextHob \(EFI_HOB_TYPE_MEMORY_ALLOCATION.*ASSERT \(FALSE\);", pre, re.S)))

    # --- FwVol.c: FV discovery / checksum / LZMA branches ---
    fw = texts["fwvol"]
    check("FindFileEx bad FFS header checksum: ASSERT(FALSE) before EFI_NOT_FOUND return",
          bool(re.search(r"CalculateHeaderChecksum \(FfsFileHeader\) != 0\) \{\s*ASSERT \(FALSE\);", fw)))
    check("FfsAnyFvFindFirstFile while(1) walk with break on volume error",
          "while (1) {" in fw and "FfsFindNextVolume (Instance++, VolumeHandle);" in fw)
    check("GetVolumeInfo bad FV signature -> EFI_INVALID_PARAMETER (caller ASSERT_EFI_ERROR)",
          "if (FwVolHeader.Signature != EFI_FVH_SIGNATURE)" in fw
          and "return EFI_INVALID_PARAMETER;" in win_after(fw, "EFI_FVH_SIGNATURE", 200))
    check("FfsProcessFvFile ASSERT_EFI_ERROR after both FfsGetVolumeInfo calls (>=2)",
          fw.count("ASSERT_EFI_ERROR (Status);") >= 2, f"count={fw.count('ASSERT_EFI_ERROR (Status);')}")
    check("aligned-copy alloc NULL -> silent EFI_OUT_OF_RESOURCES return",
          "if (FvBuffer == NULL)" in fw and "return EFI_OUT_OF_RESOURCES;" in win_after(fw, "if (FvBuffer == NULL)", 160)
          and "DEBUG" not in win_after(fw, "if (FvBuffer == NULL)", 160))
    check("LZMA GetInfo/Decode failures print DEBUG_ERROR lines before NOT_FOUND return",
          "Decompress GetInfo Failed" in fw and "Decompress Failed" in fw)
    check("FfsProcessSection zero-length section ASSERT (SectionLength != 0)",
          "ASSERT (SectionLength != 0);" in fw)

    # --- FD10 embedded facts (FD10FV/SECPHIT arithmetic, constants only) ---
    check("FD10 heap descriptor top = 0x9BC00000 (0x9A917000+0x12E9000)",
          0x9A917000 + 0x12E9000 == 0x9BC00000)
    check("FD10 FVMAIN_COMPACT free covers DWC3 pair worst case (1534496-139264=1395232)",
          1534496 - 139264 == 1395232)
    check("FVMAIN dst model fits heap headroom (SECPHIT GCD len 0x9F5000 > Minimal 0x1E0000)",
          0x9F5000 > 0x1E0000)

    print("RESULT " + ("PASS" if not fails else f"FAIL ({len(fails)} asserts)"))
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
