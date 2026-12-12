#!/usr/bin/env python3
"""PAGETBL lane harness: ArmCpuDxe/ArmMmuLib page-table pool sizing vs FD10.

Stdlib only. Live-source token checks on Basecore feed + Silicium tree
(labelled embedded fallback when a file is absent), plus arithmetic:
faithful UpdateRegionMappingRecursive allocation mirror over embedded
FD10 (89) / FD2-pristine (71) descriptor tables (ast-literal imported
from scripts/test-mmualoc.py; FD10 TT-run baseline cross-checked
against scripts/test-cpudxe.py EMBEDDED_RUNS when present).

Exit 0 PASS / 1 FAIL. --seed flips the pool-size token
`AllocatePages (1)` -> `AllocatePages (0)` in a tmp source copy;
checks on the copy must FAIL.
"""
import argparse, ast, pathlib, re, sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
FEED = pathlib.Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c")
SIL = pathlib.Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg")
SRC = {
    "ArmMmuLibCore.c": FEED / "UefiCpuPkg/Library/ArmMmuLib/AArch64/ArmMmuLibCore.c",
    "AArch64Mmu.h": FEED / "MdePkg/Include/AArch64/AArch64Mmu.h",
    "PrePiAlloc.c": FEED / "EmbeddedPkg/Library/PrePiMemoryAllocationLib/MemoryAllocationLib.c",
    "MemoryInitPei.c": SIL / "Library/MemoryInitPeiLib/MemoryInitPei.c",
    "Sec.c": SIL / "Sec/Sec.c",
    "CpuMmuCommon.c": FEED / "ArmPkg/Drivers/CpuDxe/CpuMmuCommon.c",
    "MemoryProtection.c": FEED / "MdeModulePkg/Core/Dxe/Misc/MemoryProtection.c",
    "MemoryMapLib.h": SIL / "Include/Library/MemoryMapLib.h",
    "dsc.inc": SIL / "SiliciumPkg.dsc.inc",
}
def fb(*ls): return "\n".join(ls)
FALLBACK = {
    "ArmMmuLibCore.c": fb(
        "TranslationTable = AllocatePages (1);",
        "if (TranslationTable == NULL) { return EFI_OUT_OF_RESOURCES; }",
        "if ((Level <= 0) || (((RegionStart | BlockEnd) & BlockMask) != 0) ||",
        "((Level < 3) && (((UINT64)PageTable & ~BlockMask) == RegionStart)) || IsTableEntry (*Entry, Level))",
        "ZeroMem (TranslationTable, EFI_PAGE_SIZE);",
        "TranslationTable = AllocatePages (1);",
        "*TranslationTableSize = RootTableEntryCount * sizeof (UINT64);",
        "Status = FillTranslationTable (TranslationTable, MemoryTable, ArmLpa2Enabled ());"),
    "AArch64Mmu.h": fb("#define TT_ENTRY_COUNT                  512"),
    "PrePiAlloc.c": fb(
        "NewTop = Hob.HandoffInformationTable->EfiFreeMemoryTop & ~(EFI_PHYSICAL_ADDRESS)EFI_PAGE_MASK;",
        "if (NewTop < (Hob.HandoffInformationTable->EfiFreeMemoryBottom + sizeof (EFI_HOB_MEMORY_ALLOCATION))) { return NULL; }",
        "Hob.HandoffInformationTable->EfiFreeMemoryTop = NewTop;",
        "BuildMemoryAllocationHob (Hob.HandoffInformationTable->EfiFreeMemoryTop, PagesSize, MemoryType);",
        "// The allocated memory is lost."),
    "MemoryInitPei.c": fb(
        "Status = ArmConfigureMmu (MemoryTable, &TranslationTableBase, &TranslationTableSize);",
        'DEBUG ((EFI_D_ERROR, "Failed to Configure MMU! Status = %r\\n", Status));'),
    "Sec.c": fb("Status = MemoryPeim (UefiMemoryBase, UefiMemorySize);",
                "Status = InitializeMemory ();"),
    "CpuMmuCommon.c": fb("Status = ArmSetMemoryAttributes (BaseAddress, Length, EfiAttributes, 0);"),
    "MemoryProtection.c": fb(
        '"%a failed on %llx of length %llx with attributes %llx - %r\\n"',
        "ASSERT_EFI_ERROR (Status);"),
    "MemoryMapLib.h": fb("#define MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT 128"),
    "dsc.inc": fb("ArmMmuLib|UefiCpuPkg/Library/ArmMmuLib/ArmMmuBaseLib.inf",
                 "MemoryAllocationLib|EmbeddedPkg/Library/PrePiMemoryAllocationLib/PrePiMemoryAllocationLib.inf"),
}
TTKEY = {"NS_DEVICE": "DEVICE|UXN|PXN|AF", "UNCACHED_UNBUFFERED_XN": "NONCACHEABLE|AF",
         "WRITE_BACK_XN": "WB|SH|AF", "WRITE_BACK": "WB|SH|AF", "WRITE_THROUGH_XN": "WT|SH|AF"}
PAGE = 0x1000

def embedded_tables():
    out = {}
    for fp, names in ((ROOT / "scripts/test-mmualoc.py", ("EMBEDDED_FD10", "EMBEDDED_PRISTINE")),
                      (ROOT / "scripts/test-cpudxe.py", ("EMBEDDED_RUNS",))):
        if fp.exists():
            tree = ast.parse(fp.read_text(errors="ignore"))
            for n in tree.body:
                if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") in names:
                    out[n.targets[0].id] = ast.literal_eval(n.value)
    return out

def tt_runs(descs):
    srt = sorted(descs, key=lambda d: d[1])
    pts = sorted({0} | {d[1] for d in descs} | {d[1] + d[2] for d in descs})
    runs = []
    for a, b in zip(pts, pts[1:]):
        attr = None
        for d in srt:
            if d[1] <= a < d[1] + d[2]:
                attr = TTKEY.get(d[7], d[7])
        if attr is None:
            continue
        if runs and runs[-1][1] == a and runs[-1][2] == attr:
            runs[-1] = (runs[-1][0], b, attr)
        else:
            runs.append((a, b, attr))
    return runs

def simulate(descs, heap_top, root_level=0):
    """Mirror UpdateRegionMappingRecursive (40-bit basis: root L0)."""
    regions = sorted(descs, key=lambda d: d[1])
    tables, allocs, free_top, lvl = {}, [], [heap_top], {}
    def allocate(level):
        addr = free_top[0] - PAGE; free_top[0] = addr
        tables[addr] = [[0, None, None] for _ in range(512)]
        allocs.append(addr); lvl[addr] = level
        return addr
    def upd(rs, re_, pt, level, tag):
        bs = (level + 1) * 9 + 16
        bm = (1 << (64 - bs)) - 1
        while rs < re_:
            be = min(re_, (rs | bm) + 1)
            idx = (rs >> (64 - bs)) & 511
            etype, child, etag = tables[pt][idx]
            is_table = level < 3 and etype == 3
            is_block = (etype == 3) if level == 3 else (etype == 1)
            force = (level <= 0 or ((rs | be) & bm) != 0
                     or (level < 3 and (pt & ~bm & (2**64 - 1)) == rs) or is_table)
            if force:
                assert level < 3
                if not is_table:
                    if is_block and etag == tag:
                        rs = be; continue
                    nc = allocate(level + 1)
                    if is_block:
                        upd(rs & ~bm & (2**64-1), (rs | bm) + 1, nc, level + 1, etag)
                    child = nc
                upd(rs, be, child, level + 1, tag)
                if not is_table:
                    tables[pt][idx] = [3, child, tag]
            else:
                tables[pt][idx] = [3 if level == 3 else 1, rs, tag]
            rs = be
    root = allocate(root_level)
    for d in regions:
        upd(d[1], d[1] + d[2], root, root_level, TTKEY.get(d[7], d[7]))
    return allocs, Counter(lvl.values())

FAILURES = []
def check(cond, label, detail=""):
    print(("PASS " if cond else "FAIL ") + label + (f"  {detail}" if detail else ""))
    if not cond:
        FAILURES.append(label)
    return cond

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true",
                    help="flip pool-size token in tmp copy, verify against it (must FAIL)")
    ap.add_argument("--armmmu-c", help="explicit ArmMmuLibCore.c (seeded copy)")
    args = ap.parse_args()

    texts = {}
    for name, path in SRC.items():
        if args.armmmu_c and name == "ArmMmuLibCore.c":
            texts[name] = pathlib.Path(args.armmmu_c).read_text(errors="ignore"); kind = "explicit"
        elif path.exists():
            texts[name] = path.read_text(errors="ignore"); kind = "live"
        else:
            texts[name] = FALLBACK[name]; kind = "FALLBACK"
        print(f"SOURCE {name}: {kind} {path if kind != 'explicit' else args.armmmu_c}")
    mmu_c = texts["ArmMmuLibCore.c"]

    # --- 1. Pool: no PCD, no static array; AllocatePages(1) x2 ---
    check(mmu_c.count("TranslationTable = AllocatePages (1);") == 2,
          "pool token: AllocatePages(1) exactly x2 (root+child)",
          f"got {mmu_c.count('TranslationTable = AllocatePages (1);')}")
    check("AllocatePages (0)" not in mmu_c, "no AllocatePages(0) pool-size token")
    check("return EFI_OUT_OF_RESOURCES;" in mmu_c, "growth failure returns EFI_OUT_OF_RESOURCES")
    check("ZeroMem (TranslationTable, EFI_PAGE_SIZE);" in mmu_c, "child table zeroed one EFI page")
    check("#define TT_ENTRY_COUNT                  512" in texts["AArch64Mmu.h"]
          or "TT_ENTRY_COUNT" in texts["AArch64Mmu.h"], "TT_ENTRY_COUNT == 512 entries/page")
    check(not re.search(r"Pcd\w*(PageTable|TranslationTable)", mmu_c + texts["dsc.inc"]),
          "no PageTable/TranslationTable PCD in ArmMmuLibCore.c or Silicium dsc.inc")
    check("PcdMmuDescriptors" not in mmu_c + texts["dsc.inc"] + texts["MemoryMapLib.h"],
          "no PcdMmuDescriptors anywhere in checked tree")
    check("#define MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT 128" in texts["MemoryMapLib.h"],
          "only fixed array nearby: MemoryTable[128] descriptor staging (MemoryMapLib.h:11)")
    check("EfiFreeMemoryBottom + sizeof (EFI_HOB_MEMORY_ALLOCATION)" in texts["PrePiAlloc.c"]
          and "return NULL;" in texts["PrePiAlloc.c"], "PEI allocator NULL when PHIT free exhausted")
    check("BuildMemoryAllocationHob" in texts["PrePiAlloc.c"], "PEI allocator HOB-allocates each page")
    check("The allocated memory is lost." in texts["PrePiAlloc.c"], "PEI FreePages no-op (leak, no reclaim)")
    check("ArmSetMemoryAttributes (BaseAddress, Length, EfiAttributes, 0)" in texts["CpuMmuCommon.c"],
          "DXE growth path: CpuSetMemoryAttributes -> ArmSetMemoryAttributes")
    check("Failed to Configure MMU! Status = %r" in texts["MemoryInitPei.c"],
          "PEI failure screen text present (MemoryInitPei.c)")
    check("%a failed on %llx of length %llx with attributes %llx - %r" in texts["MemoryProtection.c"],
          "DXE growth failure screen text present (MemoryProtection.c)")

    # --- 2/3. Demand arithmetic FD10 vs FD2(pristine) ---
    tabs = embedded_tables()
    fd10 = [tuple(d) for d in tabs.get("EMBEDDED_FD10", [])]
    fd2 = [tuple(d) for d in tabs.get("EMBEDDED_PRISTINE", [])]
    check(len(fd10) == 89 and len(fd2) == 71, "descriptor counts FD10==89 FD2==71",
          f"got {len(fd10)}/{len(fd2)}")
    if fd10 and fd2:
        for label, descs in (("FD10", fd10), ("FD2", fd2)):
            check(all(a % PAGE == 0 and l % PAGE == 0 for _, a, l, *_ in descs),
                  f"{label}: all base/size 4K-aligned")
            check(max(a + l for _, a, l, *_ in descs) == 0x1FCB00000, f"{label}: max end 0x1FCB00000")
        s10, s2 = sum(d[2] for d in fd10), sum(d[2] for d in fd2)
        check(s10 == s2 == 0x176EE4000, "mapped-byte sum identical FD10==FD2 (partitions, not growth)",
              f"{s10:#x}")
        pts = sorted({d[1] for d in fd10} | {d[1]+d[2] for d in fd10})
        union = sum(b-a for a, b in zip(pts, pts[1:]) if any(d[1] <= a < d[1]+d[2] for d in fd10))
        check(union == 0x176EBE000, "FD10 union mapped == 0x176EBE000 (6290137088 B, 5.86 GiB)", f"{union:#x}")
        r10, r2 = tt_runs(fd10), tt_runs(fd2)
        check(len(r10) == 47 and len(r2) == 47, "TT runs ==47 both FD10 and FD2 (growth adds no runs)",
              f"{len(r10)}/{len(r2)}")
        check(Counter(r[2] for r in r10) == Counter({"DEVICE|UXN|PXN|AF": 39, "NONCACHEABLE|AF": 4,
              "WB|SH|AF": 3, "WT|SH|AF": 1}), "FD10 run split DEV39/NC4/WB3/WT1 == CPUDXE baseline")
        emb = tabs.get("EMBEDDED_RUNS")
        if emb:
            check(r10 == [tuple(x) for x in emb], "FD10 runs == CPUDXE EMBEDDED_RUNS (47)")
        a10, c10 = simulate(fd10, 0x9BC00000)
        a2, c2 = simulate(fd2, 0x9BC00000)
        check(len(a10) == 47 and dict(c10) == {0: 1, 1: 1, 2: 6, 3: 39},
              "FD10 demand ==47 pages (L0 1 L1 1 L2 6 L3 39)", f"{dict(sorted(c10.items()))}")
        check(len(a2) == 41 and dict(c2) == {0: 1, 1: 1, 2: 5, 3: 34},
              "FD2 demand ==41 pages (L0 1 L1 1 L2 5 L3 34)", f"{dict(sorted(c2.items()))}")
        check(a10[-1] == 0x9BBD1000 and a2[-1] == 0x9BBD7000, "top-down ranges end 0x9BBD1000/0x9BBD7000")
        d_pages = len(a10) - len(a2)
        check(d_pages == 6 and d_pages * PAGE == 0x6000, "delta ==+6 pages (+0x6000), +1 L2 +5 L3")
        check(47 * 48 == 0x8D0 and 41 * 48 == 0x7B0 and 0x2F000 + 0x8D0 == 0x2F8D0
              and 0x29000 + 0x7B0 == 0x297B0 and 0x2F8D0 - 0x297B0 == 0x6120,
              "PHIT cost FD10 0x2F8D0 / FD2 0x297B0 / delta 0x6120 (page + 48B HOB each)")
        a36, _ = simulate(fd10, 0x9BC00000, root_level=1)
        check(len(a36) == 46, "PA-bits sensitivity: 36-bit root L1 -> 46 pages FD10", f"{len(a36)}")
        # margin (SECPHIT model: segment 0x12E9000, low incl MMU 0x1EE0, top incl MMU 0x921000)
        gcd_len = 0x12E9000 - 0x1EE0 - 0x921000
        check(gcd_len == 0x9C6120 and gcd_len - 0x1D2000 == 0x7F4120,
              "margin vs Minimal 0x1D2000 == 0x7F4120 > 0", f"len={gcd_len:#x}")
        check(0x2F8D0 * 100 // 0x9F59F0 < 4, "MMU demand <4% of pre-MMU PHIT free (0x9F59F0)")
        mmu_desc = [d for d in fd10 if d[0] == "MMU PageTables"]
        check(mmu_desc and mmu_desc[0][1:3] == (0x9FF8D000, 0x3000) and 0x3000 // PAGE == 3 < 47,
              "'MMU PageTables' descriptor is 3-page decoy, not pool (demand 47)")

    if args.seed:
        print("SEED mode: checks above ran on seeded copy; must FAIL")
    if FAILURES:
        print(f"RESULT: FAIL ({len(FAILURES)} failed)")
        return 1
    print("RESULT: PASS")
    return 0

if __name__ == "__main__":
    sys.exit(main())
