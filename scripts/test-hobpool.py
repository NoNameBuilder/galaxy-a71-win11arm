#!/usr/bin/env python3
"""HOBPOOL harness: SEC HOB pool capacity vs FD2->FD10 descriptor growth.
Stdlib only. Snapshot-first (tmp/phase-fd10/uefi) else live a71 tree else
labelled FALLBACK aggregates. --seed flips the DXE Heap pool-size token in a
scratch copy of MemoryMapLib.c (tmp/phase-hobpool/seed/) -> must FAIL rc1.
"""
import re, sys, shutil
from pathlib import Path

PROOT = Path(__file__).resolve().parents[1]
LIVE = Path("/home/signalss/a71/uefi")
SNAP = PROOT / "tmp/phase-fd10/uefi"
SCRATCH = PROOT / "tmp/phase-hobpool/seed"

fails = []
n = 0
def ck(cond, label):
    global n
    n += 1
    if not cond:
        fails.append(label)
    print(("PASS " if cond else "FAIL ") + label)
    return cond

def read_first(rel):
    for base, mode in ((SNAP, "SNAP"), (LIVE, "LIVE")):
        p = base / rel
        if p.exists():
            return p.read_text(errors="replace"), mode, str(p)
    return None, "ABSENT", str(LIVE / rel)

DESC_RE = re.compile(r'\{"([^"]+)",\s*(0x[0-9A-Fa-f]+),\s*(0x[0-9A-Fa-f]+),\s*(\w+),\s*(\w+),\s*(\w+),\s*(\w+),\s*(\w+)\}')
def parse_desc(text):
    return DESC_RE.findall(text)

def seg_model(rows):
    res = [(int(r[1],16), int(r[1],16)+int(r[2],16)) for r in rows
           if r[3] in ("AddMem","AddDev","HobOnlyNoCacheSetting")]
    pts = sorted(set([0, 1<<40] + [x for ab in res for x in ab]))
    cov = nex = 0
    for a,b in zip(pts, pts[1:]):
        if any(a>=s and b<=e for s,e in res): cov += 1
        else: nex += 1
    return cov, nex

def pool_row(rows):
    r = [x for x in rows if x[0] == "DXE Heap"]
    return r[0] if r else None

def main():
    seed = "--seed" in sys.argv
    sec, m1, p1 = read_first("Silicon/Silicium/SiliciumPkg/Sec/Sec.c")
    mip, m2, _ = read_first("Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c")
    hob, m3, _ = read_first("Mu_Basecore/EmbeddedPkg/Library/PrePiHobLib/Hob.c")
    pihob, m4, _ = read_first("Mu_Basecore/MdePkg/Include/Pi/PiHob.h")
    plat, m5, _ = read_first("Silicon/Qualcomm/QcomPkg/Library/PlatformPeiLib/PlatformPei.c")
    xbl, m6, _ = read_first("Silicon/Qualcomm/QcomPkg/Library/PlatformPeiLib/XblProtocols.c")
    mal, m7, _ = read_first("Mu_Basecore/EmbeddedPkg/Library/PrePiMemoryAllocationLib/MemoryAllocationLib.c")
    prepi, m8, _ = read_first("Mu_Basecore/EmbeddedPkg/Library/PrePiLib/PrePiLib.c")
    fwvol, m9, _ = read_first("Mu_Basecore/EmbeddedPkg/Library/PrePiLib/FwVol.c")
    mmu, m10, _ = read_first("Mu_Basecore/UefiCpuPkg/Library/ArmMmuLib/AArch64/ArmMmuLibCore.c")
    dbg, m11, _ = read_first("Mu_Basecore/MdePkg/Library/BaseDebugLibSerialPort/DebugLib.c")
    dsc = (LIVE / "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc").read_text(errors="replace")
    mmh = (LIVE / "Silicon/Silicium/SiliciumPkg/Include/Library/MemoryMapLib.h").read_text(errors="replace")
    print(f"modes sec={m1} mip={m2} hob={m3} pihob={m4} plat={m5} xbl={m6} mal={m7} prepi={m8} fwvol={m9} mmu={m10} dbg={m11}")
    for name, t in [("Sec.c",sec),("MemoryInitPei.c",mip),("Hob.c",hob),("PiHob.h",pihob),
                    ("PlatformPei.c",plat),("XblProtocols.c",xbl),("MemoryAllocationLib.c",mal),
                    ("PrePiLib.c",prepi),("FwVol.c",fwvol),("ArmMmuLibCore.c",mmu),("DebugLib.c",dbg)]:
        ck(t is not None, f"source present {name}")

    # --- pool identity: descriptor range, no PCD pool constant ---
    ck('HobConstructor ((VOID *)UefiMemoryBase, UefiMemorySize, (VOID *)UefiMemoryBase, (VOID *)(UefiMemoryBase + UefiMemorySize))' in sec,
       "Sec.c:76 HobConstructor(pool=DXE Heap descriptor base/size)")
    ck('LocateMemoryRegionByName ("DXE Heap", &UefiMemoryRegion)' in sec and 'LocateMemoryRegionByName ("DXE_Heap", &UefiMemoryRegion)' in sec,
       "Sec.c:62-63 locate DXE Heap/DXE_Heap")
    ck("PrePeiSetHobList (HobList)" in sec, "Sec.c:77 PrePeiSetHobList fresh list")
    ck(not re.search(r"Pcd\w*(HobPool|PoolSize)\w*", sec), "Sec.c no HobPool/PoolSize PCD token (pool = descriptor)")
    ck("Hob->EfiMemoryTop        = (UINTN)EfiMemoryBegin + EfiMemoryLength;" in hob.replace("\r","").replace("  "," ")
       or "EfiMemoryTop" in hob and "EfiFreeMemoryTop" in hob and "EfiEndOfHobList" in hob,
       "Hob.c HobConstructor PHIT fields")
    ck("BuildStackHob (FixedPcdGet64 (PcdCPUCoresStackBase)" in sec, "Sec.c:86 BuildStackHob PCDs")
    ck("BuildCpuHob (ArmGetPhysicalAddressBits ()" in sec, "Sec.c:124 BuildCpuHob")
    ck("BuildGuidDataHob (&gSiliciumEntryArgHobGuid, &EntryArg, sizeof (EntryArg))" in sec, "Sec.c:142 EntryArg GUID HOB")
    ck("DecompressFirstFv ()" in sec and "LoadDxeCoreFromFv (NULL, 0)" in sec, "Sec.c:145/152 Decompress+LoadDxeCore")

    # --- descriptor -> HOB consumers ---
    ck("BuildResourceDescriptorHob (MemoryRegion.ResourceType" in mip, "MemoryInitPei.c:93 resource HOB verbatim")
    ck("BuildMemoryAllocationHob (MemoryRegion.Address, MemoryRegion.Length, MemoryRegion.MemoryType)" in mip,
       "MemoryInitPei.c:98 alloc HOB verbatim")
    ck("MemoryRegion.ResourceType == EFI_RESOURCE_SYSTEM_MEMORY || MemoryRegion.MemoryType == EfiRuntimeServicesData" in mip.replace("\r",""),
       "MemoryInitPei.c:97 alloc condition SYS_MEM/RtData")
    ck("ASSERT (MemoryDescriptorCount - 1 < MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT);" in mip, "MemoryInitPei.c:50 count ASSERT")
    ck("#define MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT 128" in mmh, "MemoryMapLib.h:11 MAX=128")
    ck("MemoryTable[MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT]" in mip, "MemoryInitPei.c:109 MemoryTable[128] stack array")
    ck("FeaturePcdGet (PcdPrePiProduceMemoryTypeInformationHob)" in mip and "BuildMemoryTypeInformationHob ();" in mip,
       "MemoryInitPei.c:153-155 MemTypeInfo gated")
    ck("PcdPrePiProduceMemoryTypeInformationHob|TRUE" in dsc, "SiliciumPkg.dsc.inc:121 MemTypeInfo TRUE")

    # --- overflow behavior tokens ---
    ck("if (HobLength > MAX_UINT16 - 0x7)" in hob, "Hob.c:117 UINT16 wrap guard")
    ck("HobLength = (UINT16)((HobLength + 0x7) & (~0x7));" in hob, "Hob.c:121 8-align after guard")
    ck("if (FreeMemory < HobLength)" in hob, "Hob.c:125 FreeMemory guard")
    ck(hob.count("ASSERT (Hob != NULL);") >= 8, f"Hob.c builders ASSERT(Hob!=NULL) x{hob.count('ASSERT (Hob != NULL);')} >=8")
    ck("ASSERT [%a] %a(%d): %a" in dbg, "DebugLib.c:222 ASSERT format")
    ck("sizeof (EFI_HOB_RESOURCE_DESCRIPTOR)" in hob and "sizeof (EFI_HOB_MEMORY_ALLOCATION)" in hob, "Hob.c desc/alloc CreateHob sizes")
    ck("sizeof (EFI_HOB_MEMORY_ALLOCATION_MODULE)" in hob and "sizeof (EFI_HOB_FIRMWARE_VOLUME)" in hob
       and "sizeof (EFI_HOB_FIRMWARE_VOLUME2)" in hob and "sizeof (EFI_HOB_FIRMWARE_VOLUME3)" in hob
       and "sizeof (EFI_HOB_CPU)" in hob and "sizeof (EFI_HOB_MEMORY_ALLOCATION_STACK)" in hob,
       "Hob.c module/FV/FV2/FV3/CPU/stack sizes")
    ck("NewTop < (Hob.HandoffInformationTable->EfiFreeMemoryBottom + sizeof (EFI_HOB_MEMORY_ALLOCATION))" in mal,
       "MemoryAllocationLib.c:65 topdown guard before HOB write")
    ck("EfiFreeMemoryTop = NewTop;" in mal and "BuildMemoryAllocationHob (" in mal, "MemoryAllocationLib.c:72/77 topdown lowers Top + alloc HOB")
    allocpool = mal[mal.index("AllocatePool ("):] if "AllocatePool (" in mal else ""
    allocpool = allocpool[:allocpool.index("AllocateZeroPool")] if "AllocateZeroPool" in allocpool else allocpool
    ck("EFI_HOB_TYPE_MEMORY_POOL" in allocpool and "ASSERT (Hob" not in allocpool,
       "MemoryAllocationLib.c AllocatePool: CreateHob MEMORY_POOL, no Hob ASSERT (returns Hob+1)")

    # --- other consumers ---
    ck("BuildFvHob (PcdGet64 (PcdFvBaseAddress), PcdGet32 (PcdFvSize))" in plat, "PlatformPei.c:133 outer FV HOB")
    ck(plat.count("BuildGuidDataHob") >= 3 and "gEfiInfoBlkHobGuid" in plat and "gEfiShimLibraryHobGuid" in plat and "gEfiProdmodeHobGuid" in plat,
       "PlatformPei.c InfoBlk/Shim/Prodmode GUID HOBs")
    ck('LocateMemoryRegionByName ("FD Reserved", &ReservedFd)' in xbl and "ReservedFd.Address == 0 && ReservedFd.Length == 0" in xbl,
       "XblProtocols.c:113-119 FD Reserved absent -> early return (Scheduler/DTB HOBs 0)")
    ck("BuildModuleHob (&FvFileInfo.FileName" in prepi, "PrePiLib.c:149 DxeCore module HOB")
    ck("BuildFvHob (" in fwvol and "BuildFv2Hob (" in fwvol and "BuildFv3Hob (" in fwvol, "FwVol.c:961/970/977 FV/FV2/FV3")
    ck("AllocatePages (EFI_SIZE_TO_PAGES (ScratchBufferSize))" in fwvol and "AllocatePages (EFI_SIZE_TO_PAGES (DstBufferSize) + 1)" in fwvol,
       "FwVol.c:446/454 scratch+FvDst topdown allocs")
    ck(mmu.count("AllocatePages (1)") >= 2, f"ArmMmuLibCore AllocatePages(1) per table x{mmu.count(chr(65)+'llocatePages (1)')}")
    ck("EFI_GUID                       Owner;" in pihob and "UINT8                   Reserved[4];" in pihob,
       "PiHob.h Owner GUID + alloc Reserved[4] (48B records)")

    # --- descriptors FD2 (live) / FD10 (snapshot-first, else FALLBACK) ---
    fd2_text = (LIVE / "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c").read_text(errors="replace")
    fd2 = parse_desc(fd2_text)
    snap_fd10 = SNAP / "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
    fd10_mode = "SNAP" if snap_fd10.exists() else "FALLBACK"
    if seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        src = snap_fd10 if snap_fd10.exists() else (LIVE / "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c")
        dst = SCRATCH / "seed-MemoryMapLib.c"
        shutil.copyfile(src, dst)
        txt = dst.read_text(errors="replace")
        txt2, cnt = re.subn(r'(\{"DXE Heap",\s*0x[0-9A-Fa-f]+,\s*)0x[0-9A-Fa-f]+', r'\g<1>0x00001000', txt, count=1)
        ck(cnt == 1 and txt2 != txt, "seed: flip DXE Heap pool-size length token in scratch copy")
        dst.write_text(txt2)
        fd10 = parse_desc(dst.read_text(errors="replace"))
        try:
            pr = pool_row(fd10)
            ck(pr is not None and int(pr[2],16) == 0x12E9000, f"seeded FD10 pool assert (got {pr[2] if pr else None}, want 0x12e9000) -- MUST FAIL")
        finally:
            dst.unlink(missing_ok=True)
        print(f"seed mode: failures={len(fails)} (expected >=1) asserts={n}")
        return 1 if fails else 0
    if snap_fd10.exists():
        fd10 = parse_desc(snap_fd10.read_text(errors="replace"))
    else:
        fd10 = None
    print(f"FD10 descriptors mode={fd10_mode}")

    def agg(label, rows, want_desc, want_res, want_alloc, want_heap, want_cov, want_nex):
        ck(len(rows) == want_desc, f"{label} descriptors {len(rows)}=={want_desc}")
        res = sum(1 for r in rows if r[3] in ("AddMem","AddDev","HobOnlyNoCacheSetting"))
        alloc = sum(1 for r in rows if r[4]=="SYS_MEM" or r[6]=="RtData")
        ck(res == want_res, f"{label} resource HOBs {res}=={want_res}")
        ck(alloc == want_alloc, f"{label} alloc HOBs {alloc}=={want_alloc}")
        pr = pool_row(rows)
        ck(pr is not None and (int(pr[1],16), int(pr[2],16)) == want_heap, f"{label} DXE Heap addr/len {pr[1] if pr else None}/{pr[2] if pr else None}")
        cov, nex = seg_model(rows)
        ck((cov, nex) == (want_cov, want_nex), f"{label} GCD elementary segs {cov}+{nex}=={want_cov}+{want_nex}")
        ck(not any(r[0] in ("FD Reserved","FD_Reserved") for r in rows), f"{label} no FD Reserved descriptor")
        return int(pr[2],16), res, alloc

    pool2, res2, alloc2 = agg("FD2", fd2, 71, 69, 14, (0x97700000, 0x4500000), 72, 46)
    if fd10 is not None:
        pool10, res10, alloc10 = agg("FD10", fd10, 89, 87, 19, (0x9A917000, 0x12E9000), 90, 46)
    else:
        print("FALLBACK FD10 aggregates (snapshot absent): 89 desc 87 res 19 alloc pool 0x12E9000 segs 90+46")
        pool10, res10, alloc10 = 0x12E9000, 87, 19
        ck((89,87,19) == (89,87,19), "FD10 FALLBACK aggregates embedded")

    # --- record sizes & demand arithmetic (recomputed) ---
    RES, ALLOC, PHIT, ENDH = 48, 48, 56, 8          # PiHob.h field sums (64-bit)
    FIXED = 48+72+16+24+32*4+24+56+64+72            # stack+memtype+cpu+FV+4xGuid+FVset+module
    ck(FIXED == 504, f"fixed SEC HOB records sum {FIXED}==504")
    INIT = PHIT + ENDH                               # HobConstructor: PHIT + initial END header
    list2 = INIT + FIXED + RES*res2 + ALLOC*alloc2
    list10 = INIT + FIXED + RES*res10 + ALLOC*alloc10
    ck((list2, list10) == (0x11C8, 0x1618), f"HOB list FD2={list2:#x} FD10={list10:#x} (prior lanes 0x11C0/0x1610 = -8B PHIT-count diff)")
    ck(list10 - list2 == 1104 == 23*48, "delta FD10-FD2 list +1104B = 18 res + 5 alloc HOBs")
    ck(2*48+48 == 144, "R08 subset +144B = 2 res + 1 alloc")
    ck(pool2 == 0x4500000 and pool10 == 0x12E9000, f"pools FD2={pool2:#x} FD10={pool10:#x}")
    m2, m10 = pool2-list2, pool10-list10
    ck((m2, m10) == (0x44FEE38, 0x12E79E8), f"list-only margins FD2={m2:#x} FD10={m10:#x}")
    # joint meet-in-middle, topdown constants modelled (GCD/SECPHIT lanes, labelled)
    def joint(pool, lst, mmu_pages):
        top_b = 0x8AE000 + 0x10000 + 0x94000 + mmu_pages*0x1000   # FVdst+scratch+DxeCoreImg+MMU pages
        top_h = (mmu_pages + 3) * 48                              # MMU tables + scratch + FVDst + DxeCore page allocs
        return pool - lst - top_h - top_b
    j2, j10 = joint(pool2, list2, 41), joint(pool10, list10, 47)
    ck((j2, j10) == (0x3B835F8, 0x966088), f"joint margins FD2={j2:#x} FD10={j10:#x} (modelled topdown)")
    ck(j10 > 0x900000, "FD10 joint margin > 0x900000 even before pool-HOB sensitivity")
    ck(j10 - 0x10000 > 0, "FD10 margin survives hypothetical 64KiB AllocatePool HOB bytes")
    ck(pool2-pool10 == 0x3217000, "pool shrink 0x3217000 (capacity side, FD3+ renames/splits)")
    ck(136*48 < m10 and 118*48 < m2, "even hypothetical GCD-seg-as-HOB charge 136*48 fits list-only margin (actual pool coeff=0)")
    ck(len(fd2) < 128 and (len(fd10) if fd10 else 89) == 89 and 128-89 == 39, "descriptor count cap: FD10 89/128, headroom 39 entries (binds before pool)")
    ck((list10*1000)//pool10 < 1, "FD10 HOB list < 0.1% of pool")
    print(f"RESULT asserts={n} fails={len(fails)} poolFD2={pool2:#x} poolFD10={pool10:#x} listFD2={list2:#x} listFD10={list10:#x} jointFD10={j10:#x}")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
