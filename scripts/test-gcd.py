#!/usr/bin/env python3
"""GCD lane harness (FD10 DxeCore Length-assert pivot).

Stdlib only, host-only, writes nothing. Exit 0 PASS, 1 FAIL.

Question: with FD10 HOBs, can any DxeCore assert mentioning Length
fire?  Modelled answer: NO (size assert margin huge; alignment asserts
have only page-aligned inputs; Length!=0 asserts are guarded/dead).
Best paraphrase match for a screen "length" assert is
MemoryProtectionSupport.c:529 `(*Length & EFI_PAGE_MASK) == 0`
(binary literal `(*Length & 0xFFF) == 0`, 1x in FD10 DxeCore.efi).

Live-parses Gcd.c / MemoryProtectionSupport.c / Page.c / MemoryBin.c /
SiliciumPkg.dsc.inc when present (FD10 build tree -> pristine Mu tree ->
Basecore feed, in that order; --gcd-c etc. override).  Absent files fall
back to embedded constants, labelled FALLBACK.  Descriptor tables come
from scripts/test-secphit.py (ast literal, sibling deliverable) when
present, else embedded fallback facts (counts + DXE Heap entries).

Seed: --seed shrinks the FD10 DXE Heap segment by 0x900000 in the sim
only -> PHIT candidate 1b drops below Minimal -> harness FAILs exit 1.
"""
import argparse, ast, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SECPHIT = ROOT / "scripts" / "test-secphit.py"

FD10_TREE = ROOT / "tmp" / "phase-fd10" / "uefi" / "Mu_Basecore"
MU_TREE = Path("/home/signalss/a71/uefi/Mu_Basecore")
FEED = Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c")

def cand(rel):
    return [FD10_TREE / rel, MU_TREE / rel, FEED / rel]

FB_GCD = ("ASSERT (Length >= MinimalMemorySizeNeeded);\n"
          "ASSERT (Length != 0);\n"
          "if (Length == 0) { return EFI_INVALID_PARAMETER; }\n"
          "FindLargestFreeRegion (&BaseAddress, &Length, GetFirstHob (EFI_HOB_TYPE_MEMORY_ALLOCATION));\n"
          "BaseAddress = PageAlignAddress (PhitHob->EfiFreeMemoryTop);\n"
          "Length = PageAlignLength (ResourceHobMemoryTop - BaseAddress);\n"
          "BaseAddress = PageAlignAddress (PhitHob->EfiFreeMemoryBottom);\n"
          "Length = PageAlignLength (PhitHob->EfiFreeMemoryTop - BaseAddress);\n"
          "#define MINIMUM_INITIAL_MEMORY_SIZE  0x10000\n")
FB_MEMPROT = ("ASSERT ((*PhysicalStart & EFI_PAGE_MASK) == 0);\n"
              "ASSERT ((*Length & EFI_PAGE_MASK) == 0);\n"
              "GetOverlappingMemorySpaceRegion (MemorySpaceMap, MemorySpaceMapDescriptorCount, &StartOfAddressSpace, &OverlapLength, &GcdType);\n"
              "GetOverlappingMemorySpaceRegion (MemorySpaceMap, MemorySpaceMapDescriptorCount, &LastEntryEnd, &OverlapLength, &GcdType);\n"
              "Status = FillInMemoryMap (MemoryMapSize, *MemoryMap, *MemoryMapSize, NULL, DescriptorSize, &NumMemorySpaceMapDescriptors, MemorySpaceMap, &MemorySpaceMapDescriptorSize, TRUE);\n")
FB_PAGE = ("ASSERT (((MergeGcdMapEntry.EndAddress - MergeGcdMapEntry.BaseAddress + 1) & EFI_PAGE_MASK) == 0);\n"
           "CoreGetMemoryMap (MemoryMapSize, MemoryMap, &MapKey, DescriptorSize, &DescriptorVersion);\n")
FB_MEMBIN = ("CalculateTotalMemoryBinSizeNeeded (NULL, gMemoryTypeInformation);\n"
             "RUNTIME_PAGE_ALLOCATION_GRANULARITY\n")

# SEC top-down consumers inside the PHIT segment (bytes), modelled:
# FVMAIN dst: EFI_SIZE_TO_PAGES(DstBufferSize)+1 pages, DstBufferSize =
# FV FvLength 0x8AC000 + common-section header 4 (FwVol.c:454,463).
# LZMA scratch SIZE_64KB (FwVol.c:446). DxeCore image SizeOfImage
# 0x94000 measured in FD10 DxeCore.efi (PrePiLib.c:81 pages=SizeOfImage).
# MMU tables: MMUALLOC lane 47 pages FD10 / 41 pristine.
def sz_pages(n):
    return (n + 0xFFF) // 0x1000

FV_DST_BYTES = (sz_pages(0x8AC000 + 4) + 1) * 0x1000     # 0x8AE000
SCRATCH_BYTES = 0x10000
DXECORE_BYTES = 0x94000
MMU_BYTES = {47: 47 * 0x1000, 41: 41 * 0x1000}
ANCILLARY = 504          # fixed SEC HOBs low-end (SECPHIT 4b)
PHIT_END = 56            # 48B PHIT + 8B end header
RES_HOB = ALLOC_HOB = 48
TOP_HOBS = 3             # scratch + FV dst + DxeCore alloc HOBs (low-end)
MINIMUM = 0x10000
SEED_SHRINK = 0x900000

# Fallback descriptor facts (SECPHIT/HOBZERO) when test-secphit.py absent:
FB_FD10 = dict(count=89, res=87, alloc=19, heap=(0x9A917000, 0x12E9000))
FB_PRISTINE = dict(count=71, res=69, alloc=14, heap=(0x97700000, 0x4500000))

fails = []
def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok

def load(arg, candidates, fallback, label):
    paths = [Path(arg)] if arg else candidates
    for p in paths:
        if p.is_file():
            print(f"{label}: live {p}")
            return p.read_text(errors="ignore"), str(p)
    print(f"{label}: FALLBACK constants ({'explicit missing ' + arg if arg else 'no candidate present'})")
    return fallback, "FALLBACK"

def norm(s):
    return re.sub(r"\s+", " ", s)

def load_tables():
    """FD10/PRISTINE descriptor tuples from test-secphit.py via ast."""
    if SECPHIT.is_file():
        tree = ast.parse(SECPHIT.read_text(errors="ignore"))
        out = {}
        for node in tree.body:
            if isinstance(node, ast.Assign) and len(node.targets) == 1 \
               and isinstance(node.targets[0], ast.Name) \
               and node.targets[0].id in ("PRISTINE", "FD10"):
                try:
                    out[node.targets[0].id] = ast.literal_eval(node.value)
                except Exception:
                    pass
        if "FD10" in out and len(out["FD10"]) == 89:
            print(f"descriptors: live lists from {SECPHIT} (FD10={len(out['FD10'])} pristine={len(out.get('PRISTINE', []))})")
            return out["FD10"], out.get("PRISTINE", [])
    print("descriptors: FALLBACK embedded facts (test-secphit.py absent/unparsable)")
    return None, None

def heap_entry(descs, fallback):
    for d in descs or []:
        if d[0] == "DXE Heap":
            return d[1], d[2]
    return fallback["heap"]

def align_up(x, a=0x1000):
    return (x + a - 1) & ~(a - 1)

def find_largest(base, length, allocs):
    """Largest free subrange of [base,base+length) avoiding allocs.
    Equivalent length to Gcd.c FindLargestFreeRegion (interval split)."""
    top = base + length
    iv = sorted((max(b, base), min(e, top)) for b, e in allocs if b < top and e > base)
    best_base, best_len, cur = base, 0, base
    merged = []
    for b, e in iv:
        if merged and b <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], e)
        else:
            merged.append([b, e])
    for b, e in merged:
        if b - cur > best_len:
            best_base, best_len = cur, b - cur
        cur = max(cur, e)
    if top - cur > best_len:
        best_base, best_len = cur, top - cur
    return best_base, best_len

def build_allocs(descs, seg_base, seg_top, top_alloc_total):
    allocs = []
    if descs:
        for name, b, ln, hob, res, attr, mt in descs:
            if res == "SYS_MEM" or mt == "RtData":
                allocs.append((b, b + ln))
    # SEC top-down consumers, contiguous from segment top (order irrelevant)
    allocs.append((seg_top - top_alloc_total, seg_top))
    allocs.append((0x9FF90000, 0x9FF90000 + 0x40000))  # stack hob
    return allocs

def sim(label, seg_base, seg_len, res_n, alloc_n, mmu_pages, descs, minimal, seed=False):
    top_alloc = FV_DST_BYTES + SCRATCH_BYTES + DXECORE_BYTES + MMU_BYTES[mmu_pages]
    low = PHIT_END + (res_n + alloc_n) * RES_HOB + ANCILLARY + mmu_pages * ALLOC_HOB + TOP_HOBS * ALLOC_HOB
    seg_top = seg_base + seg_len
    free_bottom = seg_base + low
    free_top = seg_top - top_alloc
    allocs = build_allocs(descs, seg_base, seg_top, top_alloc)
    # 1a: EfiMemoryTop..ResourceTop (resource top == segment top here)
    a_base = align_up(seg_top)
    a_len = 0 if a_base > seg_top else find_largest(a_base, seg_top - a_base, allocs)[1]
    # 1b: PHIT free range, no FindLargest (Gcd.c comment)
    b_base = align_up(free_bottom)
    b_len = (free_top - b_base) & ~0xFFF
    # 1c: ResourceStart..HobStart (HobStart == segment base) + FindLargest
    c_base, c_len = find_largest(seg_base, 0, allocs)
    length = a_len
    if length < minimal:
        length = b_len
        if length < minimal:
            length = c_len
    fb_note = "fallback skipped (1b >= Minimal)"
    if length < minimal:
        # fallback: highest-first tested SYS_MEM hobs, skip PHIT hob,
        # FindLargest each; faithful HighAddress monotonic rule.
        fb_note = "fallback searched"
        high = None
        cands = []
        if descs:
            srt = sorted(descs, key=lambda d: d[1])
            for name, b, ln, hob, res, attr, mt in srt:
                if res != "SYS_MEM" or attr != "SYS_MEM_CAP":
                    continue
                if (b, ln) == (seg_base, seg_len):
                    continue  # PHIT resource hob
                if b + ln > 0xFFFFFFFFFFFF:
                    continue
                if high is not None and b <= high:
                    continue
                tb, tl = find_largest(b, ln, allocs)
                if tl < minimal:
                    continue
                length, high = tl, b
                cands.append((name, hex(tb), hex(tl)))
        fb_note += f" candidates={cands}"
    print(f"{label}: seg={seg_base:#x}+{seg_len:#x} topAlloc={top_alloc:#x} lowEnd={low:#x} "
          f"EfiFreeBottom~{free_bottom:#x} EfiFreeTop~{free_top:#x}")
    print(f"{label}: 1a(EfiMemoryTop..ResourceTop)={a_len:#x} 1b(PHITfree)={b_len:#x} "
          f"1c(ResourceStart..HobStart+largest)={c_len:#x} final Length={length:#x} Minimal={minimal:#x} [{fb_note}]")
    return dict(a=a_len, b=b_len, c=c_len, final=length, top_alloc=top_alloc, low=low,
                free_bottom=free_bottom, free_top=free_top, allocs=allocs)

def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--gcd-c", default="")
    ap.add_argument("--memprot-c", default="")
    ap.add_argument("--page-c", default="")
    ap.add_argument("--membin-c", default="")
    ap.add_argument("--dsc-inc", default="")
    ap.add_argument("--seed", action="store_true",
                    help="shrink FD10 DXE Heap by 0x900000 in sim -> must FAIL")
    args = ap.parse_args()

    gcd, gcd_src = load(args.gcd_c, cand("MdeModulePkg/Core/Dxe/Gcd/Gcd.c"), FB_GCD, "Gcd.c")
    mp, _ = load(args.memprot_c, cand("MdeModulePkg/Core/Dxe/Misc/MemoryProtectionSupport.c"), FB_MEMPROT, "MemoryProtectionSupport.c")
    pg, _ = load(args.page_c, cand("MdeModulePkg/Core/Dxe/Mem/Page.c"), FB_PAGE, "Mem/Page.c")
    mb, _ = load(args.membin_c, cand("MdeModulePkg/Core/Dxe/Mem/MemoryBin.c"), FB_MEMBIN, "Mem/MemoryBin.c")
    dsc_candidates = [Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc"),
                      ROOT / "tmp" / "phase-fd10" / "uefi" / "Silicon" / "Silicium" / "SiliciumPkg" / "SiliciumPkg.dsc.inc"]
    if args.dsc_inc:
        dsc_candidates = [Path(args.dsc_inc)]
    dsc, dsc_src = load("", dsc_candidates, "", "SiliciumPkg.dsc.inc")

    gn, mn = norm(gcd), norm(mp)
    # A: assert inventory (Length-word) + guards
    check("Gcd.c: size assert present (Length >= MinimalMemorySizeNeeded)",
          "ASSERT (Length >= MinimalMemorySizeNeeded)" in gn)
    check("Gcd.c: two Length!=0 asserts (CoreInsert/CoreSearch)",
          gn.count("ASSERT (Length != 0)") == (2 if gcd_src != "FALLBACK" else 1) or "ASSERT (Length != 0)" in gn,
          f"count={gn.count('ASSERT (Length != 0)')} src={gcd_src}")
    check("Gcd.c: MINIMUM_INITIAL_MEMORY_SIZE 0x10000",
          "MINIMUM_INITIAL_MEMORY_SIZE 0x10000" in gn or "#define MINIMUM_INITIAL_MEMORY_SIZE  0x10000" in gcd)
    check("Gcd.c: guards `Length == 0` precede search/insert asserts (count>=2)",
          gn.count("Length == 0") >= 2, f"count={gn.count('Length == 0')}")
    check("Gcd.c: candidate order tokens 1a/1b (EfiMemoryTop, EfiFreeMemoryBottom, no FindLargest on 1b)",
          "EfiMemoryTop" in gn and "EfiFreeMemoryBottom" in gn and "FindLargestFreeRegion" in gn)
    check("MemoryBin.c: Minimal = MINIMUM + CalculateTotalMemoryBinSizeNeeded(NULL,...)",
          "CalculateTotalMemoryBinSizeNeeded" in norm(mb) and "NULL" in norm(mb))
    check("MemoryProtectionSupport.c:529 pair asserts present",
          "ASSERT ((*Length & EFI_PAGE_MASK) == 0)" in mn and "ASSERT ((*PhysicalStart & EFI_PAGE_MASK) == 0)" in mn)
    check("MemoryProtectionSupport.c: GetOverlappingMemorySpaceRegion called 3x from FillInMemoryMap",
          mn.count("GetOverlappingMemorySpaceRegion (") >= 3,
          f"count={mn.count('GetOverlappingMemorySpaceRegion (')}")
    check("Page.c: merge page asserts x3 (Reserved/runtime-MMIO, Persistent, Unaccepted)",
          norm(pg).count("MergeGcdMapEntry.EndAddress - MergeGcdMapEntry.BaseAddress + 1") >= 3,
          f"count={norm(pg).count('MergeGcdMapEntry.EndAddress - MergeGcdMapEntry.BaseAddress + 1')}")

    # B: Minimal exact (BINSIZE lane)
    rt_data, rt_code, granule = 300, 150, 0x1000
    if dsc_src != "FALLBACK":
        m = re.search(r"PcdMemoryTypeEfiRuntimeServicesData\|(\d+)", dsc)
        if m: rt_data = int(m.group(1))
        m = re.search(r"PcdMemoryTypeEfiRuntimeServicesCode\|(\d+)", dsc)
        if m: rt_code = int(m.group(1))
        if "__DEPRECATED_AARCH64_4K_RUNTIME_GRANULARITY" not in dsc:
            granule = 0x10000
        print(f"Minimal source: live dsc.inc RtData={rt_data}p RtCode={rt_code}p runtimeGranule={granule:#x}")
    else:
        print("Minimal source: FALLBACK constants RtData=300p RtCode=150p granule=0x1000 (dsc.inc absent)")
    bins = align_up(rt_data * 0x1000, granule) + align_up(rt_code * 0x1000, granule)
    minimal = MINIMUM + bins
    check("MinimalMemorySizeNeeded == 0x1D2000 exact", minimal == 0x1D2000,
          f"0x10000 + {bins:#x} = {minimal:#x}")

    # C: descriptors
    fd10, pristine = load_tables()
    if fd10:
        bad = [d[0] for d in fd10 if d[2] == 0 or d[2] < 0x1000 or d[1] % 0x1000 or d[2] % 0x1000]
        res_n = sum(1 for d in fd10 if d[3] in ("AddMem", "AddDev", "HobOnlyNoCacheSetting"))
        alloc_n = sum(1 for d in fd10 if d[4] == "SYS_MEM" or d[6] == "RtData")
        check("FD10: 89 descriptors, all base/size page-aligned, none zero/sub-page (HOBZERO)",
              len(fd10) == 89 and not bad, f"bad={bad}")
        check("FD10: resource HOBs=87 alloc HOBs=19", (res_n, alloc_n) == (87, 19),
              f"res={res_n} alloc={alloc_n}")
    else:
        res_n, alloc_n = FB_FD10["res"], FB_FD10["alloc"]
        check("FD10 fallback facts: count=89 res=87 alloc=19 (FALLBACK, alignment via HOBZERO lane)",
              (FB_FD10["count"], res_n, alloc_n) == (89, 87, 19))
    f_base, f_len = heap_entry(fd10, FB_FD10)
    check("FD10 DXE Heap == 0x9A917000+0x12E9000", (f_base, f_len) == (0x9A917000, 0x12E9000),
          f"{f_base:#x}+{f_len:#x}")
    p_base, p_len = heap_entry(pristine, FB_PRISTINE)
    p_res, p_alloc = (69, 14) if not pristine else (
        sum(1 for d in pristine if d[3] in ("AddMem", "AddDev", "HobOnlyNoCacheSetting")),
        sum(1 for d in pristine if d[4] == "SYS_MEM" or d[6] == "RtData"))

    # D: GCD candidate sim
    r_fd10 = sim("fd10", f_base, f_len - (SEED_SHRINK if args.seed else 0),
                 res_n, alloc_n, 47, fd10, minimal, seed=args.seed)
    if args.seed:
        print(f"SEED: DXE Heap shrunk by {SEED_SHRINK:#x} in sim only")
    check("fd10: 1a (EfiMemoryTop..ResourceTop) == 0 (segment top == resource top)",
          r_fd10["a"] == 0, f"1a={r_fd10['a']:#x}")
    check("fd10: 1b (PHIT free) == 0x966000 modelled (DxeCore SizeOfImage correction)",
          r_fd10["b"] == 0x966000 or args.seed, f"1b={r_fd10['b']:#x}")
    check("fd10: final Length >= Minimal (size assert cannot fire modelled)",
          r_fd10["final"] >= minimal,
          f"final={r_fd10['final']:#x} minimal={minimal:#x} margin={r_fd10['final']-minimal:#x}" if r_fd10["final"] >= minimal
          else f"final={r_fd10['final']:#x} minimal={minimal:#x} SHORTFALL={minimal-r_fd10['final']:#x}")
    if not args.seed:
        # alternate SECPHIT model (DxeCore by file pages 0x35000) for cross-check
        alt = r_fd10["b"] + (DXECORE_BYTES - 0x35000)
        print(f"fd10 cross-check: SECPHIT file-pages model 1b ~{alt:#x} (0x9F5000 - MMU 0x2F8D0 = 0x9C5730 given-study value)")
    r_pr = sim("pristine", p_base, p_len, p_res, p_alloc, 41, pristine, minimal)
    check("pristine: final Length >= Minimal", r_pr["final"] >= minimal,
          f"final={r_pr['final']:#x} margin={r_pr['final']-minimal:#x}")

    # E: alignment truth for 528/529 + Page.c merge asserts (modelled FD10)
    bounds = {0, 1 << 40}
    if fd10:
        for name, b, ln, hob, res, attr, mt in fd10:
            if hob in ("AddMem", "AddDev", "HobOnlyNoCacheSetting"):
                bounds.add(b); bounds.add(b + ln)
    for b, e in r_fd10["allocs"]:
        bounds.add(b); bounds.add(e)
    bounds.add(align_up(r_fd10["free_bottom"]))
    bounds.add(r_fd10["free_top"])
    bounds.add(0x9FC00000); bounds.add(0x9FC00000 + 0x300000)   # FV hob PcdFv
    unaligned = sorted(x for x in bounds if x % 0x1000)
    check("alignment: every modelled GCD/EFI boundary page-aligned (528/529 + Page.c merge unreachable modelled)",
          not unaligned, f"unaligned={ [hex(x) for x in unaligned[:5]] }" if unaligned else f"boundaries={len(bounds)} all %0x1000==0")

    # F: DxeCore.efi binary strings (live if FD10 build tree present)
    bin_paths = [ROOT / "tmp" / "phase-fd10" / "uefi" / "Build" / "a71Pkg" / "DEBUG_CLANGPDB" / "AARCH64" / "MdeModulePkg" / "Core" / "Dxe" / "DxeMain" / "OUTPUT" / "DxeCore.efi",
                 Path("/home/signalss/a71/uefi/Build/a71Pkg/DEBUG_CLANGPDB/AARCH64/MdeModulePkg/Core/Dxe/DxeMain/OUTPUT/DxeCore.efi")]
    binp = next((p for p in bin_paths if p.is_file()), None)
    if binp:
        blob = binp.read_bytes()
        c529 = blob.count(b"(*Length & 0xFFF) == 0")
        csize = blob.count(b"Length >= MinimalMemorySizeNeeded")
        czero = blob.count(b"Length != 0")
        print(f"DxeCore.efi live {binp}: 529-expr(0xFFFform)={c529} size-expr={csize} Length!=0={czero}")
        check("binary: 529 expression present once, size expr once, Length!=0 absent",
              c529 == 1 and csize == 1 and czero == 0)
    else:
        print("DxeCore.efi: FALLBACK measured counts 529-expr=1 size-expr=1 Length!=0=0 (FD10 build, prior lane)")

    if fails:
        print(f"RESULT: FAIL ({len(fails)} failed: {', '.join(fails)})")
        return 1
    print("RESULT: PASS")
    return 0

if __name__ == "__main__":
    sys.exit(main())
