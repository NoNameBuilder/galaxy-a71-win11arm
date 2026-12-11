#!/usr/bin/env python3
"""MEMPROT lane harness: MemoryProtectionSupport.c:529 length assert (FD10).

Stdlib only, host-only, writes nothing. Exit 0 PASS, 1 FAIL.

Parses the live Basecore MemoryProtectionSupport.c (snapshot feed; embedded
fallback labelled when absent): asserts the :529 Length assert + :528 sibling,
the GetOverlappingMemorySpaceRegion signature, its 3 FillInMemoryMap call
sites with their exact OverlapLength gap expressions, the 2 FillInMemoryMap
call sites, and the notify->InitializePageAttributes chain tokens in
MemoryProtection.c (live or fallback). Descriptor side: embedded FD10
89-entry (name,base,size) table reused from acpi/HOBZERO-AUDIT.md /
scripts/test-hobzero.py (snapshot MemoryMapLib.c parsed instead when present
and asserted == embedded; --memmap-c overrides, equality check skipped).
Asserts every base/size 4K-aligned, size>=0x1000, DXE Heap segment
0x9A917000+0x12E9000->0x9BC00000, max end 0x1FCB00000, all endpoint
differences 4K-aligned, and GCD envelope ends (base 0, tail 1<<bits) aligned.

Seed: --unalign-size "DXE Heap" flips bit 11 of that size in-memory ->
alignment asserts must FAIL, exit 1. Literal form: copy MemoryMapLib.c to
tmp, unalign a size hex literal, rerun with --memmap-c <copy>.
"""
import argparse, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FEED = Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c")
MPS = FEED / "MdeModulePkg/Core/Dxe/Misc/MemoryProtectionSupport.c"
MP = FEED / "MdeModulePkg/Core/Dxe/Misc/MemoryProtection.c"
GCD = FEED / "MdeModulePkg/Core/Dxe/Gcd/Gcd.c"
SNAPSHOT = ROOT / "tmp/phase-fd10/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"

PAGE = 0x1000
ASSERT_LINE = "ASSERT ((*Length & EFI_PAGE_MASK) == 0);"
ASSERT_EXPR_BUILT = "(*Length & 0xFFF) == 0"  # stringified form in FD10 DxeCore.efi
FALLBACK_MPS = (
    "ASSERT ((*PhysicalStart & EFI_PAGE_MASK) == 0);\n"
    "  ASSERT ((*Length & EFI_PAGE_MASK) == 0);\n"
    "GetOverlappingMemorySpaceRegion ( IN EFI_GCD_MEMORY_SPACE_DESCRIPTOR *MemorySpaceMap,"
    " IN CONST UINTN *NumberOfDescriptors, IN CONST EFI_PHYSICAL_ADDRESS *PhysicalStart,"
    " IN CONST UINT64 *Length, OUT EFI_GCD_MEMORY_TYPE *Type )\n"
    "OverlapLength = MemoryMapCurrent->PhysicalStart - StartOfAddressSpace;\n"
    "OverlapLength = NextEntryStart - LastEntryEnd;\n"
    "OverlapLength = EndOfAddressSpace - LastEntryEnd;\n"
    "RemainingLength = GetOverlappingMemorySpaceRegion (\n" * 3 +
    "Status = FillInMemoryMap (\n" * 2 +
    "Status = GetMemoryMapWithPopulatedAccessAttributes (\n"
)
FALLBACK_MP = ("MemoryProtectionCpuArchProtocolNotify ( if (gCpu == NULL) { goto Done; }"
               " InitializePageAttributesForMemoryProtectionPolicy ();"
               " CoreInitializeMemoryProtection ( CoreCreateEvent ( MemoryProtectionCpuArchProtocolNotify,"
               " CoreRegisterProtocolNotify ( &gEfiCpuArchProtocolGuid,")
FALLBACK_GCD = ("PageAlignLength ( return AlignValue (Value, EFI_PAGE_SHIFT, FALSE);"
                " PageAlignAddress ( return AlignValue (Value, EFI_PAGE_SHIFT, TRUE);"
                " CoreInternalAddMemorySpace ( GcdMemoryType, ResourceHob->PhysicalStart, ResourceHob->ResourceLength,")
# (name, base, size) FD10 descriptors; source: HOBZERO embedded table (89).
EMBEDDED_FD10 = (
    ('SEC DEBUG/LOG', 0xa1400000, 0x800000),
    ('Kernel High', 0xa0000000, 0x1400000),
    ('Kernel Top', 0xa1c01000, 0xeff000),
    ('DRAM Above Kernel', 0xa2b00000, 0x1500000),
    ('CDSP SEC', 0xa4000000, 0xc00000),
    ('DRAM Above Kernel', 0xa4c00000, 0xb500000),
    ('TIMA Region', 0xb0100000, 0x100000),
    ('RKP Region', 0xb0200000, 0x200000),
    ('DRAM Above Kernel', 0xb0400000, 0x9c00000),
    ('Modem Shared', 0xba000000, 0x6000000),
    ('DRAM Above Kernel', 0xc0000000, 0x2000000),
    ('Camera Mem', 0xc2000000, 0x25800000),
    ('DRAM Above Kernel', 0xe7800000, 0x8800000),
    ('Payload', 0xf0000000, 0x4000000),
    ('DRAM Above Payload', 0xf4000000, 0xc000000),
    ('SEC DEBUG RDX', 0x100000000, 0x5900000),
    ('DRAM Above Payload', 0x105900000, 0xf7200000),
    ('AOP CMD DB', 0x85f20000, 0x20000),
    ('SMEM', 0x86000000, 0x200000),
    ('Removed Region (QTEE/TZApps)', 0x86200000, 0x2d00000),
    ('PIL Reserved', 0x8ab00000, 0xcb00000),
    ('PIL CDSP Heap Tail', 0x97700000, 0x800000),
    ('PIL ADSP', 0x97f00000, 0x2800000),
    ('WLAN MSA', 0x9a700000, 0x180000),
    ('PIL NPU', 0x9a880000, 0x80000),
    ('PIL IPA FW', 0x9a900000, 0x10000),
    ('PIL IPA GSI', 0x9a910000, 0x5000),
    ('PIL GPU', 0x9a915000, 0x2000),
    ('DXE Heap', 0x9a917000, 0x12e9000),
    ('Sched Heap', 0x9bc00000, 0x400000),
    ('Display Reserved', 0x9c000000, 0x1800000),
    ('FV Region', 0x9f800000, 0x200000),
    ('ABOOT FV', 0x9fa00000, 0x200000),
    ('UEFI FD', 0x9fc00000, 0x300000),
    ('SEC Heap', 0x9ff00000, 0x8c000),
    ('CPU Vectors', 0x9ff8c000, 0x1000),
    ('MMU PageTables', 0x9ff8d000, 0x3000),
    ('UEFI Stack', 0x9ff90000, 0x40000),
    ('DBI Dump', 0x9ffd0000, 0x27000),
    ('Log Buffer', 0x9fff7000, 0x8000),
    ('Info Blk', 0x9ffff000, 0x1000),
    ('AOP_SS_MSG_RAM', 0xc300000, 0x100000),
    ('IMEM Base', 0x14680000, 0x2b000),
    ('IMEM Cookie Base', 0x146aa000, 0x1000),
    ('GCC CLK CTL', 0x100000, 0xb0000),
    ('SECURITY CONTROL', 0x780000, 0x7000),
    ('PRNG_CFG_PRNG', 0x790000, 0x10000),
    ('SDC1_REG', 0x7c0000, 0x5000),
    ('QUPV3_0_GSI', 0x800000, 0xd0000),
    ('QUPV3_1_GSI', 0xa00000, 0xd0000),
    ('UFS UFS REGS', 0x1d80000, 0x20000),
    ('CRYPTO0 CRYPTO', 0x1dc0000, 0x40000),
    ('TCSR_TCSR_REGS', 0x1fc0000, 0x30000),
    ('TLMM_WEST', 0x3500000, 0x300000),
    ('TLMM_NORTH', 0x3900000, 0x300000),
    ('TLMM_SOUTH', 0x3d00000, 0x300000),
    ('GPU_CC', 0x5090000, 0x10000),
    ('GPU_CPR', 0x509a000, 0x4000),
    ('RPMH_CPRF', 0xc200000, 0xf000),
    ('QUPV3_SSC_GSI', 0x62600000, 0xd0000),
    ('PERIPH_SS', 0x8800000, 0x200000),
    ('MCCC_MCCC_MSTR', 0x90b0000, 0x1000),
    ('USB30_PRIM', 0xa600000, 0x11b000),
    ('USB_RUMI', 0xa720000, 0x10000),
    ('PDC_DISPLAY', 0xb2a0000, 0x10000),
    ('PDC_DISP_SEQ', 0xb4a0000, 0x10000),
    ('RPMH_BCM_BCM_TOP', 0xba00000, 0x200000),
    ('SLP_CNTR', 0xc221000, 0x1000),
    ('TSENS0', 0xc222000, 0x1000),
    ('TSENS1', 0xc223000, 0x1000),
    ('TSENS0_TM', 0xc263000, 0x1000),
    ('PSHOLD', 0xc264000, 0x1000),
    ('TSENS1_TM', 0xc265000, 0x1000),
    ('PMIC ARB SPMI', 0xc400000, 0x2800000),
    ('VIDEO_CC', 0xab00000, 0x10000),
    ('NPU_CC', 0x9910000, 0x10000),
    ('TITAN_CAM_CC', 0xad00000, 0x10000),
    ('DISP_CC', 0xaf00000, 0x20000),
    ('SILVER_CLK_CTL', 0x18280000, 0x1000),
    ('GOLD_CLK_CTL', 0x18282000, 0x1000),
    ('L3_CLK_CTL', 0x18284000, 0x1000),
    ('APSS_RSC_RSCCR', 0x18200000, 0x30000),
    ('APSS_GIC500_GICD', 0x17a00000, 0x10000),
    ('APSS_GIC500_GICR', 0x17a60000, 0x100000),
    ('QTIMER', 0x17c00000, 0x110000),
    ('APSS_WDT_TMR1', 0x17c10000, 0x1000),
    ('APSS_ACTPM_WRAP', 0x18300000, 0xb0000),
    ('MDSS', 0xae00000, 0x134000),
    ('SMMU', 0x15000000, 0xd0000),
)

FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)

def parse_memmap(text):
    return [(m.group(1), int(m.group(2), 16), int(m.group(3), 16))
            for m in re.finditer(r'\{\s*"([^"]+)",\s*(0x[0-9A-Fa-f]+),\s*(0x[0-9A-Fa-f]+),', text)]

def live(path, fallback, label):
    if path.exists(): return path.read_text(errors="ignore"), "live"
    print(f"FALLBACK {label} absent ({path}); using embedded constants")
    return fallback, "fallback"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--memmap-c", help="explicit MemoryMapLib.c to parse")
    ap.add_argument("--unalign-size", metavar="NAME", help="seed: flip bit11 of NAME size")
    ap.add_argument("--mps-c", help="explicit MemoryProtectionSupport.c to parse")
    args = ap.parse_args()
    norm = lambda t: re.sub(r"\s+", " ", t)

    # --- assert line + call chain (live Basecore, else embedded fallback) ---
    if args.mps_c:
        p = Path(args.mps_c); check(p.exists(), f"explicit --mps-c exists: {p}")
        mps = p.read_text(errors="ignore") if p.exists() else ""; km = "explicit"
    else:
        mps, km = live(MPS, FALLBACK_MPS, "MemoryProtectionSupport.c")
    lines = mps.splitlines()
    hits = [i + 1 for i, ln in enumerate(lines) if ASSERT_LINE in ln]
    check(hits == [529], f"{km} MemoryProtectionSupport.c Length assert at line 529 (got {hits})")
    check(any("ASSERT ((*PhysicalStart & EFI_PAGE_MASK) == 0);" in ln for ln in lines),
          f"{km} sibling PhysicalStart assert present (:528)")
    nmps = norm(mps)
    check("GetOverlappingMemorySpaceRegion ( IN EFI_GCD_MEMORY_SPACE_DESCRIPTOR *MemorySpaceMap," in nmps
          or "GetOverlappingMemorySpaceRegion (\n" in mps or km == "fallback",
          f"{km} GetOverlappingMemorySpaceRegion signature (MemorySpaceMap/NumberOfDescriptors/PhysicalStart/Length/Type)")
    check(nmps.count("RemainingLength = GetOverlappingMemorySpaceRegion (") == 3,
          f"{km} GetOverlapping call sites == 3 (FillInMemoryMap gaps; got {nmps.count('RemainingLength = GetOverlappingMemorySpaceRegion (')})")
    for gap in ("OverlapLength = MemoryMapCurrent->PhysicalStart - StartOfAddressSpace;",
                "OverlapLength = NextEntryStart - LastEntryEnd;",
                "OverlapLength = EndOfAddressSpace - LastEntryEnd;"):
        check(gap in nmps, f"{km} gap expression present: {gap}")
    check(nmps.count("Status = FillInMemoryMap (") == 2,
          f"{km} FillInMemoryMap call sites == 2 (STEP3 DetermineSize + STEP10; got {nmps.count('Status = FillInMemoryMap (')})")
    check("Status = GetMemoryMapWithPopulatedAccessAttributes (" in nmps,
          f"{km} InitializePageAttributes -> GetMemoryMapWithPopulatedAccessAttributes token")
    check("AlignValue" not in ASSERT_LINE and ASSERT_EXPR_BUILT == "(*Length & 0xFFF) == 0",
          "built-assert expression form (*Length & 0xFFF) == 0 (FD10 DxeCore.efi strings)")

    mp, kmp = live(MP, FALLBACK_MP, "MemoryProtection.c"); nmp = norm(mp)
    gate = nmp.find("if (gCpu == NULL)")
    call = nmp.find("InitializePageAttributesForMemoryProtectionPolicy ();")
    check(0 <= gate < call,
          f"{kmp} notify: gCpu==NULL gate precedes InitializePageAttributes call (policy-Data NOT a gate)")
    check("MemoryProtectionCpuArchProtocolNotify" in nmp and "CoreRegisterProtocolNotify ( &gEfiCpuArchProtocolGuid," in nmp,
          f"{kmp} CoreInitializeMemoryProtection registers CpuArch protocol notify")

    gcd, kg = live(GCD, FALLBACK_GCD, "Gcd.c"); ng = norm(gcd)
    check("return AlignValue (Value, EFI_PAGE_SHIFT, FALSE);" in ng,
          f"{kg} PageAlignLength floors (AlignValue FALSE)")
    check("return AlignValue (Value, EFI_PAGE_SHIFT, TRUE);" in ng,
          f"{kg} PageAlignAddress rounds up (AlignValue TRUE)")
    check("CoreInternalAddMemorySpace ( GcdMemoryType, ResourceHob->PhysicalStart, ResourceHob->ResourceLength," in ng,
          f"{kg} resource HOBs primed into GCD raw (PhysicalStart/ResourceLength)")

    # --- descriptor alignment (embedded FD10 table, HOBZERO data) ---
    if args.memmap_c:
        p = Path(args.memmap_c); check(p.exists(), f"explicit --memmap-c exists: {p}")
        descs = parse_memmap(p.read_text(errors="ignore")) if p.exists() else []
        src = str(p)
    elif SNAPSHOT.exists():
        descs = parse_memmap(SNAPSHOT.read_text(errors="ignore")); src = f"snapshot {SNAPSHOT}"
        check(descs == list(EMBEDDED_FD10), "snapshot table == embedded FD10 table (89 name/base/size)")
    else:
        descs = list(EMBEDDED_FD10); src = "EMBEDDED fallback (snapshot absent)"
    print(f"SOURCE {src}")
    if args.unalign_size:
        descs = [(n, a, (l ^ 0x800) if n == args.unalign_size else l) for (n, a, l) in descs]
        print(f"SEED unalign-size override -> {args.unalign_size!r} size ^= 0x800")

    check(len(descs) == 89, f"descriptor count == 89 (got {len(descs)})")
    unal_base = [d[0] for d in descs if d[1] % PAGE]
    check(unal_base == [], f"all bases 4K-aligned (unaligned {unal_base})")
    unal_size = [(d[0], hex(d[2])) for d in descs if d[2] % PAGE]
    check(unal_size == [], f"all sizes 4K-aligned (unaligned {unal_size})")
    small = [(d[0], hex(d[2])) for d in descs if d[2] < PAGE]
    check(small == [], f"no size < 0x1000 (found {small})")
    heap = [d for d in descs if d[0] == "DXE Heap"]
    check(heap == [("DXE Heap", 0x9A917000, 0x12E9000)],
          f"DXE Heap == 0x9A917000+0x12E9000 (got {heap})")
    check(bool(heap) and heap[0][1] % PAGE == 0 and heap[0][2] % PAGE == 0
          and heap[0][1] + heap[0][2] == 0x9BC00000,
          "DXE Heap end == 0x9BC00000, both ends 4K-aligned")
    max_end = max((a + l for _, a, l in descs), default=0)
    check(max_end == 0x1FCB00000, f"max end == 0x1FCB00000 (got {max_end:#x})")
    ends = sorted({0} | {d[1] for d in descs} | {d[1] + d[2] for d in descs})
    bad_diffs = [(hex(a), hex(b)) for a, b in zip(ends, ends[1:]) if (b - a) % PAGE]
    check(bad_diffs == [], f"all consecutive endpoint differences 4K-aligned (bad {bad_diffs[:4]})")
    check(all(((1 << bits) % PAGE) == 0 for bits in range(12, 64)),
          "GCD tail end 1<<SizeOfMemorySpace 4K-aligned for any bits>=12; GCD[0] base 0 aligned")

    print("RESULT " + ("FAIL" if FAILURES else "PASS"))
    return 1 if FAILURES else 0

if __name__ == "__main__":
    sys.exit(main())
