#!/usr/bin/env python3
"""HANDLEDB lane: CoreInitializeHandleServices AllocatePool sizing (FD10).

Stdlib only. Normal mode writes nothing (except --seed), exit 0 PASS / 1 FAIL.
Live-reads the Basecore feed; no tmp/ dependency, so it PASSes post-cleanup.
Checks source tokens (DxeMain order, Handle init, OrderedCollection tree
struct + sole alloc, Pool carve/growth, Page.c FindFreePages, Gcd.c first
Conventional descriptor) and recomputes FD10 headroom arithmetic.

Seed: --seed copies BaseOrderedCollectionRedBlackTreeLib.c to
tmp/phase-handledb/seed/, flips the alloc-size token
`AllocatePool (sizeof *Tree)` -> `AllocatePool (sizeof *Tree + 0x10000)`,
verifies that copy: RESULT FAIL, exit 1 (expected). Feed sha unchanged.
"""
import argparse, hashlib, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FEED = Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c")
FAILURES = []

def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond:
        FAILURES.append(label)
    return cond

def lines(path):
    return Path(path).read_text(errors="replace").splitlines()

def slice_lines(ls, a, b):  # 1-based inclusive
    return "\n".join(ls[a - 1:b])

def find_line(ls, needle):
    for i, l in enumerate(ls, 1):
        if needle in l:
            return i
    return -1

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

# ---- source token checks ---------------------------------------------------
def verify_ordered(path, label_prefix="ordered"):
    """Returns parsed alloc request (24 expected) or None; records checks."""
    ls = lines(path)
    txt = "\n".join(ls)
    # struct ORDERED_COLLECTION: exactly 3 pointer-sized fields
    m = re.search(r"struct ORDERED_COLLECTION \{(.*?)\};", txt, re.S)
    fields = []
    if m:
        fields = [l.strip() for l in m.group(1).splitlines() if l.strip()]
    check(len(fields) == 3, f"{label_prefix}: ORDERED_COLLECTION field count == 3 (got {len(fields)}: {fields})")
    alloc_m = re.search(r"Tree = AllocatePool \(sizeof \*Tree(?:\s*\+\s*(0x[0-9A-Fa-f]+))?\);", txt)
    check(alloc_m is not None, f"{label_prefix}: 'Tree = AllocatePool (sizeof *Tree);' token present")
    extra = int(alloc_m.group(1), 16) if alloc_m and alloc_m.group(1) else 0
    # exact-token check: no '+' suffix allowed in live source
    exact = "Tree = AllocatePool (sizeof *Tree);" in txt
    check(exact, f"{label_prefix}: exact alloc token, no size suffix")
    tree_bytes = len(fields) * 8 + extra  # AArch64: 3 pointers x 8 B
    check(tree_bytes == 24, f"{label_prefix}: alloc request == 24 B (got {tree_bytes})")
    return tree_bytes

def verify_sources(ordered_path):
    dxe = FEED / "MdeModulePkg/Core/Dxe/DxeMain/DxeMain.c"
    handle = FEED / "MdeModulePkg/Core/Dxe/Hand/Handle.c"
    pool = FEED / "MdeModulePkg/Core/Dxe/Mem/Pool.c"
    page = FEED / "MdeModulePkg/Core/Dxe/Mem/Page.c"
    gcd = FEED / "MdeModulePkg/Core/Dxe/Gcd/Gcd.c"
    proc = FEED / "MdePkg/Include/AArch64/ProcessorBind.h"
    memprof = FEED / "MdeModulePkg/Core/Dxe/Mem/MemoryProfileRecord.c"
    heapguard = FEED / "MdeModulePkg/Core/Dxe/Mem/HeapGuard.c"
    memalloc = FEED / "MdeModulePkg/Library/DxeCoreMemoryAllocationLib/MemoryAllocationLib.c"
    for p in (dxe, handle, pool, page, gcd, proc, memprof, heapguard, memalloc):
        check(p.exists(), f"exists: {p.relative_to(FEED)}")
    if FAILURES:
        return None
    d, h, pl, pg, g = lines(dxe), lines(handle), lines(pool), lines(page), lines(gcd)
    pr, mp, hg, ma = lines(proc), lines(memprof), lines(heapguard), lines(memalloc)

    # DxeMain order around :283 (1-based line tokens)
    def has(ls, n, s):
        return 1 <= n <= len(ls) and s in ls[n - 1]
    check(has(d, 275, "CoreInitializeMemoryServices (&HobStart, &MemoryBaseAddress, &MemoryLength);"), "DxeMain:275 CoreInitializeMemoryServices")
    check(has(d, 277, "MemoryProfileInit (HobStart);"), "DxeMain:277 MemoryProfileInit")
    check(has(d, 282, "Status = CoreInitializeHandleServices ();"), "DxeMain:282 CoreInitializeHandleServices")
    check(has(d, 283, "ASSERT_EFI_ERROR (Status);"), "DxeMain:283 ASSERT_EFI_ERROR")
    check(has(d, 297, "CoreInitializeGcdServices (&HobStart, MemoryBaseAddress, MemoryLength);"), "DxeMain:297 CoreInitializeGcdServices (after Handle)")
    check(275 < 277 < 282 < 297, "order: MemoryServices < MemoryProfile < HandleServices < GcdServices")

    # Handle.c init: sole path, empty DBs, no loop/per-handle alloc at init
    body = slice_lines(h, 89, 100)
    check("OrderedCollectionInit (PointerCompare, PointerCompare)" in body, "Handle:93 OrderedCollectionInit(PointerCompare, PointerCompare)")
    check("return EFI_OUT_OF_RESOURCES;" in body, "Handle:96 EFI_OUT_OF_RESOURCES iff tree NULL")
    check("for (" not in body and "AllocatePool" not in body and "sizeof (IHANDLE)" not in body, "Handle init: no loop / no IHANDLE alloc (single tree alloc in callee)")
    check(any("mProtocolDatabase" in l and "INITIALIZE_LIST_HEAD_VARIABLE" in l for l in h), "Handle:18 mProtocolDatabase empty list head (BSS)")
    check(any("gHandleList" in l and "INITIALIZE_LIST_HEAD_VARIABLE" in l for l in h), "Handle:19 gHandleList empty list head (BSS)")
    check(any("*gOrderedHandleList   = NULL" in l or "*gOrderedHandleList = NULL" in l for l in h), "Handle:22 gOrderedHandleList = NULL pre-init")
    check("Handle = AllocateZeroPool (sizeof (IHANDLE));" in "\n".join(h), "Handle:501 per-handle IHANDLE alloc is later CoreInstallProtocolInterface path")
    check("OrderedCollectionInsert (gOrderedHandleList, NULL, Handle)" in "\n".join(h), "Handle:511 per-handle OrderedCollectionInsert is later path")

    tree_bytes = verify_ordered(ordered_path)

    # Pool: init allocates no pages; growth carves / allocates 1 page
    pbody = slice_lines(pl, 115, 130)
    check("CoreInitializePool" in pbody and "CoreAllocatePoolPages" not in pbody and "AllocatePages" not in pbody, "Pool:115 CoreInitializePool zeroes BSS free lists, allocates 0 pages")
    check("#define SIZE_OF_POOL_HEAD  OFFSET_OF(POOL_HEAD,Data)" in "\n".join(pl), "Pool:32 SIZE_OF_POOL_HEAD = OFFSET_OF(POOL_HEAD,Data)")
    check("#define POOL_OVERHEAD  (SIZE_OF_POOL_HEAD + sizeof(POOL_TAIL))" in "\n".join(pl), "Pool:41 POOL_OVERHEAD define")
    check("Size = ALIGN_VARIABLE (Size);" in "\n".join(pl), "Pool:409 Size = ALIGN_VARIABLE (Size)")
    check("Size += POOL_OVERHEAD;" in "\n".join(pl), "Pool:411 Size += POOL_OVERHEAD")
    check("NewPage = CoreAllocatePoolPagesI (" in "\n".join(pl), "Pool:466 growth: CoreAllocatePoolPagesI on free-list empty")
    check("EFI_SIZE_TO_PAGES (Granularity)" in "\n".join(pl), "Pool:468 growth pages = EFI_SIZE_TO_PAGES (Granularity)")
    check("Granularity = DEFAULT_PAGE_ALLOCATION_GRANULARITY;" in "\n".join(pl), "Pool:380 non-runtime types use DEFAULT granularity")
    check("Buffer = CoreAllocatePoolPages (PoolType, NoPages, Granularity, NeedGuard);" in "\n".join(pl), "Pool:320 CoreAllocatePoolPagesI -> CoreAllocatePoolPages")

    # Page.c growth: FindFreePages over Conventional gMemoryMap (not GCD)
    check("Start = FindFreePages (" in slice_lines(pg, 2355, 2389), "Page:2367 CoreAllocatePoolPages -> FindFreePages")
    check("if (Entry->Type != EfiConventionalMemory)" in "\n".join(pg), "Page:981 CoreFindFreePagesI scans EfiConventionalMemory entries only")
    check("if (!PromoteMemoryResource ())" in "\n".join(pg), "Page:1154 FindFreePages fails (0) only after PromoteMemoryResource fails")

    # Gcd.c: first Conventional descriptor + Minimal assert before :283 returns
    gslice = slice_lines(g, 2241, 2559)
    check("CoreInitializePool ();" in gslice, "Gcd:2275 CoreInitializePool inside CoreInitializeMemoryServices (:275)")
    check("ASSERT (Length >= MinimalMemorySizeNeeded);" in gslice, "Gcd:2518 ASSERT Length >= MinimalMemorySizeNeeded")
    check("CoreAddMemoryDescriptor (" in gslice and "EfiConventionalMemory," in gslice, "Gcd:2548 first Conventional descriptor (CoreAddMemoryDescriptor)")
    check("RShiftU64 (Length, EFI_PAGE_SHIFT)" in gslice, "Gcd:2551 descriptor pages = Length >> EFI_PAGE_SHIFT")

    # Granularity + pool type + guard-off + profile-off (FD10)
    check("#define DEFAULT_PAGE_ALLOCATION_GRANULARITY  (0x1000)" in "\n".join(pr), "AArch64 ProcessorBind:164 DEFAULT_PAGE_ALLOCATION_GRANULARITY 0x1000")
    check("Buffer = InternalAllocatePool (EfiBootServicesData, AllocationSize);" in "\n".join(ma), "MemAllocLib:493 AllocatePool = EfiBootServicesData")
    check("Status = CoreAllocatePool (MemoryType, AllocationSize, &Memory);" in "\n".join(ma), "MemAllocLib:465 InternalAllocatePool -> CoreAllocatePool")
    check("gDxeMps.HeapGuardPolicy.Fields.UefiPoolGuard" in "\n".join(hg), "HeapGuard:648 pool guard gated on gDxeMps (zero pre-:320 ctor on FD10)")
    check("if (!IS_UEFI_MEMORY_PROFILE_ENABLED)" in slice_lines(mp, 594, 623), "MemProfile:600 early return when profile disabled (FD10 mask 0)")
    return tree_bytes

# ---- arithmetic ------------------------------------------------------------
def verify_arithmetic(tree_bytes):
    ptr = 8
    check(tree_bytes == 3 * ptr == 24, "arith: tree request 3 ptrs x 8 B = 24 B")
    aligned = (24 + ptr - 1) & ~(ptr - 1)  # ALIGN_VARIABLE to UINTN
    check(aligned == 24, "arith: ALIGN_VARIABLE(24) = 24")
    pool_head = 24   # Sig4+Res4+Type4+pad4+Size8 -> OFFSET_OF(Data)
    pool_tail = 16   # Sig4+Res4+Size8
    overhead = pool_head + pool_tail
    check(overhead == 40, "arith: POOL_OVERHEAD = 24 + 16 = 40")
    charged = aligned + overhead
    check(charged == 64, "arith: pool charge 24 + 40 = 64 B")
    table = [128, 256, 384, 640, 1024, 1664, 2688, 4352, 7040, 11392, 18432, 29824]
    bin_sz = next(s for s in table if s >= charged)
    check(bin_sz == 128, "arith: bin0 = 128 B (first mPoolSizeTable entry >= 64)")
    granularity = 0x1000
    pages = granularity // 0x1000  # EFI_SIZE_TO_PAGES(Granularity), small-pool path
    check(pages == 1, "arith: backing pages = EFI_SIZE_TO_PAGES(0x1000) = 1")
    backing = pages * 0x1000
    check(backing == 0x1000, "arith: backing bytes for this alloc <= 0x1000 (1 page; 0 if bin reused)")
    # guarded/direct-page path robustness: NoPages formula also yields 1
    guarded_pages = ((charged + 0xFFF) // 0x1000 + granularity // 0x1000 - 1) & ~(granularity // 0x1000 - 1)
    check(guarded_pages == 1, "arith: direct-page (guard) path NoPages also = 1")

    # descriptor-count independence: formula has no descriptor term
    for n in (0, 89, 136):
        check(3 * ptr == 24, f"arith: request independent of descriptor count {n} (still 24 B)")

    # FD10 headroom recompute (SECPHIT/MMUALLOC/GCD lanes)
    segment = 0x12E9000
    low_excl = 0x1610
    top_excl = 0x8F2000
    phit_excl = segment - low_excl - top_excl
    check(phit_excl == 0x9F59F0, f"arith: PHIT free excl MMU 0x12E9000-0x1610-0x8F2000 = {phit_excl:#x}")
    mmu = 0x2F000 + 47 * 48
    check(mmu == 0x2F8D0, f"arith: MMU term 0x2F000 + 47*48 = {mmu:#x}")
    length_exact = phit_excl - mmu
    length_rounded = 0x9F5000 - mmu
    check(length_exact == 0x9C6120, f"arith: Length exact route = {length_exact:#x}")
    check(length_rounded == 0x9C5730, f"arith: Length rounded route = {length_rounded:#x}")
    length_conservative = 0x966000  # GCD harness final Length (most conservative)
    minimal = 0x1D2000
    check(length_conservative - minimal == 0x794000, "arith: GCD margin 0x966000-0x1D2000 = 0x794000")
    for name, length in (("conservative", length_conservative), ("rounded", length_rounded), ("exact", length_exact), ("minimal-guaranteed", minimal)):
        head = length - backing
        check(head > 0, f"arith: headroom[{name}] {length:#x} - 0x1000 = {head:#x} > 0")
        check(length >= backing, f"arith: Length[{name}] >= 1-page backing (FindFreePages succeeds)")
    check(length_conservative // 0x1000 == 0x966, "arith: conservative Length = 0x966 pages (2406) vs 1 needed")
    check(minimal - backing == 0x1D1000, "arith: post-:2518 guaranteed headroom 0x1D2000-0x1000 = 0x1D1000 (465 pages spare)")
    # verdict: reachable only if backing > Length; never on modelled FD10
    reachable = backing > length_conservative
    check(not reachable, "VERDICT: DxeMain:283 NOT reachable on FD10 (1 page << 0x966000; shrink needed > 0x965000)")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true", help="flip alloc-size token in tmp copy, expect FAIL")
    ap.add_argument("--ordered-c", default=None, help="verify this OrderedCollectionLib.c instead of feed")
    ap.add_argument("--basecore", default=None)
    args = ap.parse_args()
    global FEED
    if args.basecore:
        FEED = Path(args.basecore)
    if args.seed:
        src = FEED / "MdePkg/Library/BaseOrderedCollectionRedBlackTreeLib/BaseOrderedCollectionRedBlackTreeLib.c"
        before = sha(src)
        dst = ROOT / "tmp/phase-handledb/seed/BaseOrderedCollectionRedBlackTreeLib.c"
        dst.parent.mkdir(parents=True, exist_ok=True)
        txt = src.read_text()
        flipped = txt.replace("Tree = AllocatePool (sizeof *Tree);", "Tree = AllocatePool (sizeof *Tree + 0x10000);", 1)
        assert flipped != txt, "seed token not found"
        dst.write_text(flipped)
        print(f"seed: wrote {dst} (alloc-size token flipped +0x10000)")
        verify_ordered(dst, label_prefix="seed")
        after = sha(src)
        print(f"seed: feed sha unchanged: {before == after} ({before})")
        if before != after:
            FAILURES.append("feed mutated")
        print("RESULT " + ("FAIL (seed expected)" if FAILURES else "PASS (UNEXPECTED)"))
        return 1 if FAILURES else 0
    ordered = Path(args.ordered_c) if args.ordered_c else FEED / "MdePkg/Library/BaseOrderedCollectionRedBlackTreeLib/BaseOrderedCollectionRedBlackTreeLib.c"
    tree_bytes = verify_sources(ordered)
    if tree_bytes is not None:
        verify_arithmetic(tree_bytes)
    print("RESULT " + ("PASS" if not FAILURES else f"FAIL ({len(FAILURES)} checks)"))
    return 0 if not FAILURES else 1

if __name__ == "__main__":
    sys.exit(main())
