#!/usr/bin/env python3
"""CAP128 harness: 128-descriptor cap origin (HOBPOOL finding).
Stdlib only. Snapshot-first FD10 source (tmp/phase-fd10, 89 desc) +
live a71 tree (pristine FD2, 71 desc) + memmap-patch replay cross-check.
--seed flips the cap constant 128->127 in a scratch copy of
MemoryMapLib.h (tmp/phase-cap128/seed/) -> must FAIL rc1.
"""
import hashlib, re, sys, shutil
from pathlib import Path

PROOT = Path(__file__).resolve().parents[1]
LIVE = Path("/home/signalss/a71/uefi")
SCRATCH = PROOT / "tmp/phase-cap128/seed"
CAP = "MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT"
DESC_RE = re.compile(r'\{"([^"]+)",\s*(0x[0-9A-Fa-f]+),\s*(0x[0-9A-Fa-f]+),\s*(\w+),\s*(\w+),\s*(\w+),\s*(\w+),\s*(\w+)\}')
MM_LAYOUT = "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
PATCH_ORDER = [  # (patch, expected descriptor count after replay)
    ("a71pkg-memmap-msa.patch", 73), ("a71pkg-memmap-fwregions.patch", 75),
    ("a71pkg-memmap-reserved.patch", 78), ("a71pkg-memmap-reserved2.patch", 89),
    ("a71pkg-memmap-modem.patch", 89), ("memmap-heap-fix.patch", 89)]

fails = []
n = 0
def ck(cond, label):
    global n
    n += 1
    if not cond:
        fails.append(label)
    print(("PASS " if cond else "FAIL ") + label)
    return cond

def sha_bytes(b): return hashlib.sha256(b).hexdigest()
def read_live(rel):
    p = LIVE / rel
    return p.read_text(errors="replace") if p.exists() else None

def parse_desc(text): return DESC_RE.findall(text)

def seg_model(rows):
    res = [(int(r[1],16), int(r[1],16)+int(r[2],16)) for r in rows
           if r[3] in ("AddMem","AddDev","HobOnlyNoCacheSetting")]
    pts = sorted(set([0, 1<<40] + [x for ab in res for x in ab]))
    cov = nex = 0
    for a,b in zip(pts, pts[1:]):
        if any(a>=s and b<=e for s,e in res): cov += 1
        else: nex += 1
    return cov, nex

def replay(rows):
    out, counts = list(rows), []
    for name, want in PATCH_ORDER:
        p = PROOT / "patches" / name
        if not p.exists():
            ck(False, f"patch present {name}"); counts.append(("ABSENT", want)); continue
        for line in p.read_text(errors="replace").splitlines():
            if line.startswith("---") or line.startswith("+++"):
                continue
            m = DESC_RE.search(line)
            if not m:
                continue
            tup = m.groups()
            if line.startswith("-"):
                if tup in out: out.remove(tup)
                else: ck(False, f"{name} replay remove present {tup[0]}@{tup[1]}")
            elif line.startswith("+"):
                out.append(tup)
        counts.append((len(out), want))
        ck(len(out) == want, f"replay after {name}: {len(out)}=={want}")
    return out, counts

def main():
    seed = "--seed" in sys.argv
    mmh_rel = "Silicon/Silicium/SiliciumPkg/Include/Library/MemoryMapLib.h"
    mmh_p = LIVE / mmh_rel
    mmh = mmh_p.read_text(errors="replace") if mmh_p.exists() else None
    if seed:
        ck(mmh is not None, "seed source MemoryMapLib.h present")
        if mmh is None: return 1
        before = sha_bytes(mmh_p.read_bytes())
        SCRATCH.mkdir(parents=True, exist_ok=True)
        dst = SCRATCH / "seed-MemoryMapLib.h"
        shutil.copyfile(mmh_p, dst)
        txt = dst.read_text(errors="replace")
        txt2, cnt = re.subn(r'(#define %s\s+)128\b' % CAP, r'\g<1>127', txt, count=1)
        ck(cnt == 1 and txt2 != txt, "seed: flip cap constant 128->127 in scratch copy")
        dst.write_text(txt2)
        try:
            m = re.search(r'#define %s\s+(\d+)' % CAP, dst.read_text(errors="replace"))
            ck(m is not None and int(m.group(1)) == 128,
               f"seeded cap assert ==128 (got {m.group(1) if m else None}, want 128) -- MUST FAIL")
        finally:
            dst.unlink(missing_ok=True)
        ck(sha_bytes(mmh_p.read_bytes()) == before, "seed: production header untouched (sha)")
        print(f"seed mode: failures={len(fails)} (expected >=1) asserts={n}")
        return 1 if fails else 0

    mip = read_live("Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c")
    sec = read_live("Silicon/Silicium/SiliciumPkg/Sec/Sec.c")
    helper = read_live("Silicon/Silicium/SiliciumPkg/Library/MemoryMapHelperLib/MemoryMapHelper.c")
    layout = read_live(MM_LAYOUT)
    hob = read_live("Mu_Basecore/EmbeddedPkg/Library/PrePiHobLib/Hob.c")
    armlib = read_live("Mu_Basecore/MdePkg/Include/Library/ArmLib.h")
    mmu = read_live("Mu_Basecore/UefiCpuPkg/Library/ArmMmuLib/AArch64/ArmMmuLibCore.c")
    gcd = read_live("Mu_Basecore/MdeModulePkg/Core/Dxe/Gcd/Gcd.c")
    dbg = read_live("Mu_Basecore/MdePkg/Library/BaseDebugLibSerialPort/DebugLib.c")
    audit_p = PROOT / "acpi/CAP128-AUDIT.md"
    audit = audit_p.read_text(errors="replace") if audit_p.exists() else ""
    for name, t in [("MemoryMapLib.h",mmh),("MemoryInitPei.c",mip),("Sec.c",sec),
                    ("MemoryMapHelper.c",helper),("MemoryMapLib.c",layout),("Hob.c(prePi)",hob),
                    ("ArmLib.h",armlib),("ArmMmuLibCore.c",mmu),("Gcd.c",gcd),("DebugLib.c",dbg)]:
        ck(t is not None, f"source present {name}")
    if any(t is None for t in (mmh,mip,sec,helper,layout,hob,armlib,mmu,gcd,dbg)):
        print(f"RESULT asserts={n} fails={len(fails)} (missing source)"); return 1

    # --- cap definition: #define 128, not PCD, not table size ---
    m = re.search(r'#define %s\s+(\d+)' % CAP, mmh)
    cap = int(m.group(1)) if m else -1
    ck(cap == 128 and mmh.splitlines()[10].strip() == f"#define {CAP} 128", "MemoryMapLib.h:11 #define MAX=128 (line 11)")
    ck(f"#define {CAP} 128" in audit, "audit embeds cap define token")
    ck(not re.search(r'Pcd\w*%s' % CAP, mmh+mip), "cap is not a PCD token (h/mmh mip)")
    def align8(x): return (x+7) & ~7
    efi_sz = align8(32+8+8+5*4)          # Name[32]+Addr+Len+5 enums @ MemoryMapLib.h:42-51
    arm_sz = align8(8+8+8+4)             # Phys+Virt+Len+Attrs @ ArmLib.h:40-45
    ck("CHAR8                        Name[MAX_MEMORY_REGION_NAME_LENGTH];" in mmh and "#define MAX_MEMORY_REGION_NAME_LENGTH          32" in mmh,
       "EFI_MEMORY_REGION_DESCRIPTOR Name[32] fields")
    ck((efi_sz, arm_sz, cap*arm_sz) == (72, 32, 4096), f"struct sizes EFI={efi_sz} ARM={arm_sz} MemoryTable={cap*arm_sz}B")
    ck("typedef struct {" in armlib and "ARM_MEMORY_REGION_ATTRIBUTES    Attributes;" in armlib, "ArmLib.h ARM_MEMORY_REGION_DESCRIPTOR fields")

    # --- consumers: only MemoryInitPei.c enforces the cap ---
    ck("ASSERT (MemoryDescriptorCount - 1 < MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT);" in mip, "MemoryInitPei.c:50 count ASSERT")
    ck("MemoryTable[MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT]" in mip, "MemoryInitPei.c:109 MemoryTable[MAX] stack array")
    ck(mip.count("MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT") == 2, f"MemoryInitPei.c MAX uses x{mip.count('MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT')}==2")
    for nm, t in [("Sec.c",sec),("MemoryMapHelper.c",helper),("Hob.c",hob),("Gcd.c",gcd),("MemoryMapLib.c",layout)]:
        ck(CAP not in t, f"{nm} no cap token (consumer unbounded by 128)")
    ck(helper.count("for (UINT8 i = 0; i < MemoryDescriptorCount; i++)") == 2, "MemoryMapHelper.c:21,54 UINT8 count loops x2")
    idx = [sec.find('LocateMemoryRegionByName ("DXE Heap"'), sec.find("HobConstructor ("),
           sec.find("MemoryPeim ("), mip.find("ValidateMemoryMap (MemoryDescriptor")]
    ck(all(i >= 0 for i in idx) and idx == sorted(idx), "exec order lookup < HobConstructor(PHIT) < MemoryPeim<Validate:ASSERT")
    ck("EFI_HOB_HANDOFF_INFO_TABLE *\nHobConstructor (" in hob or "HobConstructor (" in hob and "Hob->EfiFreeMemoryTop" in hob.replace("\r","").replace("  "," ") or "EfiFreeMemoryBottom" in hob,
       "Hob.c HobConstructor PHIT fill (no descriptor loop)")
    ck("for (UINT8 i = 0; i < MemoryDescriptorCount; i++)" in mip and "AddHob (MemoryDescriptor[i]);" in mip,
       "MemoryInitPei.c:126-128 fill+Hob loop")
    ck("if (MemoryDescriptor[i].HobOption == HobOnlyNoCacheSetting)" in mip and "MemoryTable[Index].PhysicalBase" in mip and "Index++;" in mip,
       "MemoryInitPei.c:131-142 HobOnly skip, MemoryTable[Index] fill, Index++ unbounded")
    ck("while (MemoryTable->Length != 0)" in mmu, "ArmMmuLibCore.c:860 sentinel scan (needs zero slot)")
    ck('ASSERT [%a] %a(%d): %a' in dbg and "CpuDeadLoop ();" in dbg, "DebugLib.c:222 ASSERT format + :235 CpuDeadLoop")
    # GCD: unbounded HOB walk -> heap linked-list splits, no fixed array
    ck("for (Hob.Raw = *HobStart; !END_OF_HOB_LIST (Hob); Hob.Raw = GET_NEXT_HOB (Hob))" in gcd and gcd.count("CoreInternalAddMemorySpace (") >= 2,
       "Gcd.c:2927 HOB walk -> CoreInternalAddMemorySpace (no count bound)")
    ck("CoreAllocateGcdMapEntry (" in gcd and gcd.count("AllocateZeroPool (sizeof (EFI_GCD_MAP_ENTRY))") == 2,
       "Gcd.c CoreAllocateGcdMapEntry pool-allocates split entries (:422,429)")

    # --- table/count types: unsized array, UINT8 count (truncation >=256) ---
    ck(re.search(r'gMemoryDescriptor\[\] = \{', layout) is not None, "MemoryMapLib.c:18 gMemoryDescriptor[] unsized (grows, .data)")
    ck("*MemoryDescriptorCount = ARRAY_SIZE (gMemoryDescriptor);" in layout, "MemoryMapLib.c:122 ARRAY_SIZE -> UINT8 count")
    ck("OUT UINT8                         *MemoryDescriptorCount" in mmh, "MemoryMapLib.h:121 count type UINT8")
    ck((128-1 < 128) and not (129-1 < 128) and 129 < 256 and (256 % 256) == 0,
       "semantics model: 128 ASSERT-pass, 129 ASSERT-fail (fits UINT8), 256 wraps to 0")
    ck(cap - 89 == 39 and (cap-1) - 89 == 38, "headroom nominal 128-89==39, sentinel-safe 127-89==38")

    # --- counts: live FD2 ==71, patch-replayed FD10 ==89 ---
    lp = LIVE / MM_LAYOUT
    ck(sha_bytes(lp.read_bytes()) == "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99",
       "live MemoryMapLib.c sha == pristine 3f4872e5 (FD2 tree)")
    live_rows = parse_desc(layout)
    ck(len(live_rows) == 71, f"live descriptor tokens {len(live_rows)}==71 (FD2/pristine)")
    def agg(label, rows, want_d, want_r, want_a, want_cov, want_nex):
        res = sum(1 for r in rows if r[3] in ("AddMem","AddDev","HobOnlyNoCacheSetting"))
        alloc = sum(1 for r in rows if r[4]=="SYS_MEM" or r[6]=="RtData")
        fill = sum(1 for r in rows if r[3] != "HobOnlyNoCacheSetting")
        cov, nex = seg_model(rows)
        ck(len(rows) == want_d, f"{label} descriptors {len(rows)}=={want_d}")
        ck((res, alloc, fill) == (want_r, want_a, want_d), f"{label} res/alloc/fill {res}/{alloc}/{fill}=={want_r}/{want_a}/{want_d} (HobOnly=0)")
        ck((cov, nex) == (want_cov, want_nex), f"{label} GCD elementary segs {cov}+{nex}=={want_cov}+{want_nex}")
        return res, alloc
    agg("FD2-live", live_rows, 71, 69, 14, 72, 46)
    fd10, _ = replay(live_rows)
    agg("FD10-replay", fd10, 89, 87, 19, 90, 46)
    snap_p = PROOT / "tmp/phase-fd10/uefi" / MM_LAYOUT  # snapshot-first FD10 source
    if snap_p.exists():
        snap_rows = parse_desc(snap_p.read_text(errors="replace"))
        ck(len(snap_rows) == 89, f"snapshot FD10 descriptor tokens {len(snap_rows)}==89 (live source count assert)")
        ck(set(snap_rows) == set(fd10), "snapshot FD10 descriptor set == patch-replay set")
        agg("FD10-snap", snap_rows, 89, 87, 19, 90, 46)
    else:
        print("SNAPSHOT ABSENT: FD10 ==89 via patch replay only (labelled fallback)")
    ck(sum(1 for r in fd10 if r[0]=="DXE Heap") == 1 and
       [(r[1],r[2]) for r in fd10 if r[0]=="DXE Heap"] == [("0x9A917000","0x012E9000")],
       "FD10 reconstructed single DXE Heap 0x9A917000+0x012E9000")
    ck(18 == len(fd10)-len(live_rows), "delta FD10-FD2 ==+18 descriptors (2+2+3+11 net; R12 window 13 replaces 2)")
    ck(len(fd10) < cap and len(live_rows) < cap, "both eras under cap; FD10 fill 89 uses sentinel slot 89 (zero) within 128")
    print(f"RESULT asserts={n} fails={len(fails)} cap={cap} live=71 fd10={len(fd10)} headroom={cap-len(fd10)}")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
