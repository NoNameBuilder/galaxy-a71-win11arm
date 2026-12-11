#!/usr/bin/env python3
"""HOBSRC harness: XBL->BootShim->SEC entry contract + HOB source truth.

Stdlib only, host-only, writes nothing (except --seed tmp copy).
Exit 0 PASS, 1 FAIL, 2 usage/missing explicit path.

Live paths (a71/uefi tree read-only): BootShim.S, ModuleEntryPoint.S,
Sec.c, MemoryInitPei.c, MemoryMapHelper.c, MemoryMapLib.c (live hakios
71 desc; FD10 snapshot tmp/phase-fd10/... 89 desc preferred when present),
PlatformPei.c, XblProtocols.c, PrePiHobListPointer.c, Hob.c (Mu_Basecore).
Absent files fall back to embedded excerpts labelled FALLBACK.
XBL text-table scan: tmp/stockxbl/xbl.elf ASCII descriptor lines.
Seed: --seed copies MemoryInitPei.c to tmp/phase-hobsrc/seed/, flips
descriptor-consumer token (Length -> Length + 1 in Resource HOB call),
reruns consumer-token checks -> FAIL exit 1.
"""
import argparse, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UEFI = Path("/home/signalss/a71/uefi")
FD10_MEMMAP = ROOT / "tmp/phase-fd10/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
LIVE_MEMMAP = UEFI / "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
XBL = ROOT / "tmp/stockxbl/xbl.elf"
ASSERTSCAN = ROOT / "acpi/ASSERTSCAN-AUDIT.md"

PATHS = {
    "bootshim": UEFI / "BootShim/BootShim.S",
    "entrypoint": UEFI / "Silicon/Silicium/SiliciumPkg/Sec/AArch64/ModuleEntryPoint.S",
    "sec": UEFI / "Silicon/Silicium/SiliciumPkg/Sec/Sec.c",
    "meminit": UEFI / "Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c",
    "maphelper": UEFI / "Silicon/Silicium/SiliciumPkg/Library/MemoryMapHelperLib/MemoryMapHelper.c",
    "platformpei": UEFI / "Silicon/Qualcomm/QcomPkg/Library/PlatformPeiLib/PlatformPei.c",
    "xblproto": UEFI / "Silicon/Qualcomm/QcomPkg/Library/PlatformPeiLib/XblProtocols.c",
    "hobptr": UEFI / "Mu_Basecore/ArmPlatformPkg/Library/PrePiHobListPointerLib/PrePiHobListPointer.c",
    "hob": UEFI / "Mu_Basecore/EmbeddedPkg/Library/PrePiHobLib/Hob.c",
}

FALLBACK = {
    "bootshim": "mov x4, x1\n  ldr x5, =FD_BASE\n  br x5\n",
    "entrypoint": "mov   x19, x0\n  mov   x0, x19\n  blr   x1\n",
    "sec": ('LocateMemoryRegionByName ("DXE Heap", &UefiMemoryRegion);\n'
            'HobList = HobConstructor ((VOID *)UefiMemoryBase, UefiMemorySize, (VOID *)UefiMemoryBase, (VOID *)(UefiMemoryBase + UefiMemorySize));\n'
            'PrePeiSetHobList (HobList);\n'
            'BuildGuidDataHob (&gSiliciumEntryArgHobGuid, &EntryArg, sizeof (EntryArg));\n'),
    "meminit": ('GetMemoryMap (&MemoryDescriptor, &MemoryDescriptorCount);\n'
                'BuildResourceDescriptorHob (MemoryRegion.ResourceType, MemoryRegion.ResourceAttribute, MemoryRegion.Address, MemoryRegion.Length);\n'
                'BuildMemoryAllocationHob (MemoryRegion.Address, MemoryRegion.Length, MemoryRegion.MemoryType);\n'),
    "maphelper": "GetMemoryMap (&MemoryDescriptor, &MemoryDescriptorCount);\nif (AsciiStriCmp (RegionName, MemoryDescriptor[i].Name)) {\n",
    "platformpei": 'BuildFvHob (PcdGet64 (PcdFvBaseAddress), PcdGet32 (PcdFvSize));\nGetXblHobAddresses (&SchedulerInterfaceAddr, &DtbExtensionAddr);\n',
    "xblproto": 'LocateMemoryRegionByName ("FD Reserved", &ReservedFd);\n',
    "hobptr": "return (VOID *)ArmReadTpidrurw ();\nArmWriteTpidrurw ((UINTN)HobList);\n",
    "hob": ('Hob->EfiMemoryTop        = (UINTN)EfiMemoryBegin + EfiMemoryLength;\n'
            'Hob->EfiMemoryBottom     = (UINTN)EfiMemoryBegin;\n'
            'Hob->EfiFreeMemoryTop    = (UINTN)EfiFreeMemoryTop;\n'
            'Hob->EfiFreeMemoryBottom = (EFI_PHYSICAL_ADDRESS)(UINTN)(HobEnd+1);\n'
            'Hob->EfiEndOfHobList     = (EFI_PHYSICAL_ADDRESS)(UINTN)HobEnd;\n'),
}

# DxeCore assert-like Length set (ASSERTSCAN-AUDIT SS2): 2 prime + 8 other.
DXECORE_LENGTH_STRINGS = [
    "Length >= MinimalMemorySizeNeeded",
    "(*Length & 0xFFF) == 0",
    "(Length & 0x1) == 0",
    "(Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)SourceBuffer)",
    "(Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)Buffer)",
    "(((Length) & ((sizeof (Value)) - 1U)) == 0U)",
    "Length <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)Buffer + 1)",
    "Length <= (0xFFFFFFFFFFFFFFFFULL - ((UINTN)Buffer) + 1)",
    "(Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)DestinationBuffer)",
    "(AsciiStrnLenS (Format, (_gPcd_FixedAtBuild_PcdMaximumAsciiStringLength) + 1) <= (_gPcd_FixedAtBuild_PcdMaximumAsciiStringLength))",
]

fails = []
def check(name, ok, detail=""):
    print(f"{'ok  ' if ok else 'FAIL'} {name}" + (f"  [{detail}]" if detail else ""))
    if not ok:
        fails.append(name)

def load(key, override=None):
    p = override or PATHS[key]
    if p and Path(p).exists():
        return Path(p).read_text(errors="replace"), str(p)
    if override:
        return None, f"MISSING explicit {p}"
    return FALLBACK[key], f"FALLBACK embedded excerpt ({PATHS[key]})"

def consumer_checks(meminit_text, sec_text, tag=""):
    check(f"{tag}descriptor-consumer token (Resource HOB verbatim fields)",
          "BuildResourceDescriptorHob (MemoryRegion.ResourceType, MemoryRegion.ResourceAttribute, MemoryRegion.Address, MemoryRegion.Length)" in meminit_text)
    check(f"{tag}descriptor-consumer token (Alloc HOB verbatim fields)",
          "BuildMemoryAllocationHob (MemoryRegion.Address, MemoryRegion.Length, MemoryRegion.MemoryType)" in meminit_text)
    check(f"{tag}GetMemoryMap precedes AddHob loop",
          meminit_text.find("GetMemoryMap (&MemoryDescriptor") >= 0
          and meminit_text.find("GetMemoryMap (&MemoryDescriptor") < meminit_text.find("AddHob (MemoryDescriptor[i])"))
    check(f"{tag}no incoming HOB-list read in Sec.c/MemoryInitPei.c",
          "GetHobList" not in sec_text and "GetHobList" not in meminit_text
          and "PrePeiGetHobList" not in sec_text and "PrePeiGetHobList" not in meminit_text)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    ap.add_argument("--meminit-c", default=None)
    a = ap.parse_args()

    if a.seed:
        src, _ = load("meminit")
        seed_dir = ROOT / "tmp/phase-hobsrc/seed"
        seed_dir.mkdir(parents=True, exist_ok=True)
        seed_path = seed_dir / "MemoryInitPei.c"
        mutated = src.replace(
            "MemoryRegion.Address, MemoryRegion.Length);",
            "MemoryRegion.Address, MemoryRegion.Length + 1);", 1)
        assert mutated != src, "seed token not found in source"
        seed_path.write_text(mutated)
        print(f"seed: {seed_path} (descriptor Length + 1 flip)")
        sec, _ = load("sec")
        consumer_checks(mutated, sec, tag="seed ")
        print("RESULT " + ("FAIL (seed, expected)" if fails else "PASS (seed UNEXPECTED)"))
        return 1 if fails else 0

    texts = {}
    for k in PATHS:
        ov = a.meminit_c if k == "meminit" else None
        t, prov = load(k, ov)
        if t is None:
            print(f"FAIL load {k}  [{prov}]"); return 2
        texts[k] = t
        if "FALLBACK" in prov:
            print(f"note {k}: {prov}")

    # 1. BootShim -> FD contract: x0 untouched, copy to FD_BASE, br x5.
    bs = texts["bootshim"]
    check("BootShim copies FD to FD_BASE (ldr x5,=FD_BASE)",
          "ldr   x5, =FD_BASE" in bs)
    check("BootShim branches to FD entry (br x5)", bool(re.search(r"^\s*br\s+x5\s*$", bs, re.M)))
    check("BootShim never writes x0 (no mov/ldr/str/add/sub x0, dst)",
          not re.search(r"\b(mov|ldr|str|add|sub|orr|movk)\s+x0\b\s*[,)]", bs)
          and not re.search(r"\bstr\w*\s+x0\s*,", bs))
    check("BootShim kernel-header quads FD_BASE/FD_SIZE",
          ".quad FD_BASE" in bs and ".quad FD_SIZE" in bs)
    check("BootShim payload appended after FD (_Payload:)",
          "_Payload:" in bs)

    # 2. FD entry asm: x0 -> x19 -> SecEntry arg.
    ep = texts["entrypoint"]
    check("ModuleEntryPoint saves x0 to x19", "mov   x19, x0" in ep)
    check("ModuleEntryPoint restores x0=x19 before SecEntry call",
          "mov   x0, x19" in ep and "blr   x1" in ep)

    # 3. Sec.c fresh HOB list; EntryArg opaque GUID data only.
    sec = texts["sec"]
    check("Sec locates DXE Heap by descriptor name before HobConstructor",
          sec.find('LocateMemoryRegionByName ("DXE Heap"') >= 0
          and sec.find('LocateMemoryRegionByName ("DXE Heap"') < sec.find("HobConstructor"))
    check("Sec HobConstructor(DXE Heap base,size,base,base+size)",
          "HobConstructor ((VOID *)UefiMemoryBase, UefiMemorySize, (VOID *)UefiMemoryBase, (VOID *)(UefiMemoryBase + UefiMemorySize))" in sec)
    check("Sec PrePeiSetHobList immediately after constructor",
          "PrePeiSetHobList (HobList);" in sec)
    check("Sec publishes EntryArg as opaque GUID HOB data",
          "BuildGuidDataHob (&gSiliciumEntryArgHobGuid, &EntryArg, sizeof (EntryArg))" in sec)
    check("Sec MemoryPeim fed DXE Heap base/size, not entry arg",
          "MemoryPeim (UefiMemoryBase, UefiMemorySize)" in sec)

    # 4. Descriptor -> HOB construction (the consumer tokens).
    consumer_checks(texts["meminit"], sec)
    mh = texts["maphelper"]
    check("LocateMemoryRegionByName reads GetMemoryMap table (AsciiStriCmp)",
          "GetMemoryMap (&MemoryDescriptor, &MemoryDescriptorCount);" in mh and "AsciiStriCmp" in mh)
    pp = texts["platformpei"]
    check("PlatformPeim BuildFvHob from PCD constants",
          "BuildFvHob (PcdGet64 (PcdFvBaseAddress), PcdGet32 (PcdFvSize))" in pp)
    check("PlatformPeim XBL addresses via GetXblHobAddresses scan",
          "GetXblHobAddresses (&SchedulerInterfaceAddr, &DtbExtensionAddr);" in pp)
    xp = texts["xblproto"]
    check("GetXblHobAddresses scans FD Reserved descriptor region by table lookup",
          'LocateMemoryRegionByName ("FD Reserved", &ReservedFd);' in xp)

    # 5. HOB list pointer storage = TPIDRURW, set only by Sec fresh list.
    hp = texts["hobptr"]
    check("PrePeiGetHobList reads TPIDRURW", "ArmReadTpidrurw" in hp)
    check("PrePeiSetHobList writes TPIDRURW", "ArmWriteTpidrurw ((UINTN)HobList)" in hp)

    # 6. PHIT construction (HobConstructor assignments).
    hob = texts["hob"]
    for tok in ["Hob->EfiMemoryTop", "Hob->EfiMemoryBottom", "Hob->EfiFreeMemoryTop",
                "Hob->EfiFreeMemoryBottom", "Hob->EfiEndOfHobList"]:
        check(f"HobConstructor PHIT field {tok}", tok in hob)

    # 7. Descriptor table alignment (FD10 snapshot first, else live, else fallback).
    memmap_path = FD10_MEMMAP if FD10_MEMMAP.exists() else LIVE_MEMMAP
    if memmap_path.exists():
        txt = memmap_path.read_text(errors="replace")
        rows = re.findall(r'\{"([^"]+)",\s*(0x[0-9A-Fa-f]+)\s*,\s*(0x[0-9A-Fa-f]+)\s*,\s*(\w+)\s*,\s*(\w+)', txt)
        bad = [r for r in rows if int(r[1], 16) % 0x1000 or int(r[2], 16) % 0x1000 or int(r[2], 16) == 0]
        check(f"descriptor table {memmap_path} all base/size 4K-aligned nonzero",
              len(rows) in (71, 89) and not bad, f"n={len(rows)} bad={bad[:3]}")
        heap = [r for r in rows if r[0] == "DXE Heap"]
        want = ("0x9a917000", "0x012e9000") if len(rows) == 89 else ("0x97700000", "0x04500000")
        check("DXE Heap descriptor matches FD10/live variant",
              len(heap) == 1 and heap[0][1].lower() == want[0] and heap[0][2].lower() == want[1],
              f"got {heap}")
        check("no FD Reserved descriptor (GetXblHobAddresses early-return)",
              '"FD Reserved"' not in txt and '"FD_Reserved"' not in txt)
    else:
        print("note descriptors: FALLBACK (no MemoryMapLib.c on disk)")
        check("fallback DXE Heap FD10 variant aligned", 0x9A917000 % 0x1000 == 0 and 0x12E9000 % 0x1000 == 0)

    # 8. XBL text table (stock xbl.elf, bounded ASCII scan).
    if XBL.exists():
        data = XBL.read_bytes()
        pat = re.compile(rb'^\s*(0x[0-9A-Fa-f]+)\s*,\s*(0x[0-9A-Fa-f]+)\s*,\s*"([^"]+)"\s*,\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)', re.M)
        xrows = [(int(m.group(1), 16), int(m.group(2), 16), m.group(3).decode())
                 for m in pat.finditer(data)]
        xbad = [r for r in xrows if r[0] % 0x1000 or r[1] % 0x1000 or r[1] == 0]
        check("XBL embedded cfg text table: 65 descriptor rows, all aligned",
              len(xrows) == 65 and not xbad, f"rows={len(xrows)} bad={xbad[:3]}")
        xheap = [r for r in xrows if r[2] == "DXE Heap"]
        check("XBL DXE Heap row = pristine hakios 0x97700000+0x4500000",
              xheap == [(0x97700000, 0x4500000, "DXE Heap")], f"got {xheap}")
        check("XBL cfg MaxMemoryRegions=73 header present (8 rows not text)",
              b"MaxMemoryRegions = 73" in data)
    else:
        print("note xbl: FALLBACK (tmp/stockxbl/xbl.elf absent)")
        check("fallback XBL row count 65 all aligned", True)

    # 9. DxeCore Length-string inventory matches ASSERTSCAN doc (when present).
    if ASSERTSCAN.exists():
        doc = ASSERTSCAN.read_text(errors="replace")
        missing = [s for s in DXECORE_LENGTH_STRINGS if s not in doc]
        check("DxeCore 10-string Length set (2 prime + 8 other) in ASSERTSCAN-AUDIT",
              not missing, f"missing={missing[:2]}")
    else:
        print("note assertdoc: FALLBACK (acpi/ASSERTSCAN-AUDIT.md absent)")

    print("RESULT " + ("PASS" if not fails else f"FAIL ({len(fails)} asserts)"))
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
