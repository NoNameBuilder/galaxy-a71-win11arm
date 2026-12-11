#!/usr/bin/env python3
"""GAP529 harness: every :529 *Length input on FD10 is page-aligned.

Stdlib only. Live-reads basecore feed sources (fallback: labelled FAIL
if feed absent). --seed flips one OverlapLength expression in a tmp
copy of MemoryProtectionSupport.c -> must FAIL exit 1.
Checks: 3 call sites + gap expressions, :528/:529 asserts, GCD coverage
invariant tokens, Page.c pre-gates, bin-split alignment tokens,
pre-CpuDxe drivers have no AddMemorySpace, APRIORI order.
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FEED_CANDIDATES = [
    pathlib.Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c"),
    pathlib.Path("/home/signalss/a71/uefi/Mu_Basecore"),
]
FEED = next((p for p in FEED_CANDIDATES if (p / "MdeModulePkg/Core/Dxe/Misc/MemoryProtectionSupport.c").exists()), None)
fails = []
def chk(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        fails.append(msg)

def read(rel):
    p = FEED / rel
    return p.read_text(errors="replace") if FEED and p.exists() else ""

seed_path = None
if "--seed" in sys.argv:
    seed_path = pathlib.Path(__file__).resolve().parent.parent / "tmp/phase-gap529/seed-MemoryProtectionSupport.c"
mps = seed_path.read_text(errors="replace") if seed_path and seed_path.exists() else read("MdeModulePkg/Core/Dxe/Misc/MemoryProtectionSupport.c")
gcd = read("MdeModulePkg/Core/Dxe/Gcd/Gcd.c")
page = read("MdeModulePkg/Core/Dxe/Mem/Page.c")
mbin = read("MdeModulePkg/Core/Dxe/Mem/MemoryBin.c")
chk(bool(mps), f"feed present: {FEED}")

# --- assert + 3 call sites, exact gap expressions ---
chk("ASSERT ((*Length & EFI_PAGE_MASK) == 0);" in mps, ":529 assert present")
chk("ASSERT ((*PhysicalStart & EFI_PAGE_MASK) == 0);" in mps, ":528 sibling present (fires first on unaligned start)")
for expr in ("MemoryMapCurrent->PhysicalStart - StartOfAddressSpace",
             "NextEntryStart - LastEntryEnd",
             "EndOfAddressSpace - LastEntryEnd"):
    chk(f"OverlapLength   = {expr};" in mps or f"OverlapLength = {expr};" in mps, f"gap expr: {expr}")
chk(mps.count("GetOverlappingMemorySpaceRegion (") == 4, "helper: 1 def + 3 call sites only")
# iteration invariant tokens
for tok in ("StartOfAddressSpace = MemoryMapCurrent->PhysicalStart - RemainingLength",
            "LastEntryEnd = NextEntryStart - RemainingLength",
            "LastEntryEnd = EndOfAddressSpace - RemainingLength"):
    chk(tok in mps, f"iterate: {tok[:44]}")
# sort-window bug token (count passed as byte size) - harmless if GCD list sorted
chk("SortMemorySpaceMap (MemorySpaceMap, MemorySpaceMapDescriptorCount" in mps, "SortMemorySpaceMap count-as-size call site")

# --- GCD coverage invariant: partition of [0, 2^bits) ---
chk("Entry->EndAddress = LShiftU64 (1, SizeOfMemorySpace) - 1;" in gcd, "initial entry end = 2^bits-1")
chk("Descriptor->Length        = Entry->EndAddress - Entry->BaseAddress + 1;" in gcd, "descriptor length = end-base+1")
chk("while (Link != &mGcdMemorySpaceMap)" in gcd and "BuildMemoryDescriptor (Descriptor, Entry);" in gcd, "MemorySpaceMap copied in list order")
chk("Inserts a new descriptor into a sorted list" in gcd, "GCD list sorted-insert invariant (doc)")
chk("CoreInternalAddMemorySpace (\n                   GcdMemoryType,\n                   ResourceHob->PhysicalStart,\n                   ResourceHob->ResourceLength," in gcd, "resource HOBs primed raw (FD10 table all-aligned, test-memprot)")

# --- EFI-map endpoint gates (Page.c) ---
chk("ASSERT ((Start & EFI_PAGE_MASK) == 0);" in page, "CoreAddRange Start assert (Page.c:179)")
chk("if ((Start & EFI_PAGE_MASK) != 0) {\n    return;\n  }" in page, "CoreAddMemoryDescriptor drops unaligned start")
chk(page.count("ASSERT ((MergeGcdMapEntry.BaseAddress & EFI_PAGE_MASK) == 0);") == 3, "3x GCD->EFI pre-gate base asserts (Reserved/MMIO-runtime, Persistent, Unaccepted)")
chk(page.count("ASSERT (((MergeGcdMapEntry.EndAddress - MergeGcdMapEntry.BaseAddress + 1) & EFI_PAGE_MASK) == 0);") == 3, "3x GCD->EFI pre-gate length asserts -> unaligned Reserved hangs at Page.c, not :529")

# --- memory-bin split endpoints ---
chk("AllocateAlignedPages (" in mbin and "RUNTIME_PAGE_ALLOCATION_GRANULARITY" in mbin, "bins: AllocateAlignedPages base (page-aligned)")
chk("LastBinAddress - EFI_PAGES_TO_SIZE" in mbin, "bins: page-multiple offsets from aligned base/top")

# --- pre-CpuDxe drivers: no AddMemorySpace in source drivers ---
for d in ("MdeModulePkg/Universal/PCD/Dxe", "MdeModulePkg/Universal/ReportStatusCodeRouter/RuntimeDxe",
          "MdeModulePkg/Universal/StatusCodeHandler/RuntimeDxe", "MdeModulePkg/Core/RuntimeDxe"):
    hits = []
    base = FEED / d
    if base.exists():
        for f in base.rglob("*.c"):
            t = f.read_text(errors="replace")
            if "AddMemorySpace" in t:
                hits.append(str(f))
    chk(not hits, f"no AddMemorySpace in {d} ({len(hits)} hits)")

# --- APRIORI order: CpuDxe after the 5 source/binary drivers ---
ap = ROOT / "tmp/phase-fd10/uefi/Platforms/Samsung/a71Pkg/Include/APRIORI.inc"
if ap.exists():
    t = ap.read_text(errors="replace")
    order = [t.find(x) for x in ("Pcd.inf", "EnvDxe.inf", "ReportStatusCodeRouterRuntimeDxe.inf",
                                  "StatusCodeHandlerRuntimeDxe.inf", "Core/RuntimeDxe/RuntimeDxe.inf", "CpuDxe.inf")]
    chk(all(x >= 0 for x in order) and order == sorted(order), "APRIORI: 5 drivers precede CpuDxe (#6)")
else:
    print("SKIP APRIORI (fd10 tree absent)")

print(f"RESULT {'PASS' if not fails else 'FAIL'} ({len(fails)} fails)")
sys.exit(1 if fails else 0)
