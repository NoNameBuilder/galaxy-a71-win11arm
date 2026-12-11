# VALMEM-AUDIT — ValidateMemoryMap overlap/deadloop trace (FD10)

Host-only static. No device ops, no git. Sources snapshot-first
(`tmp/phase-fd10/uefi/...`, 89 descriptors); pristine
`/home/signalss/a71/uefi` copies of `MemoryInitPei.c`/`Sec.c`/
`ModuleEntryPoint.S` are byte-identical to the snapshot (harness
labels live source used); `a71.dsc` differs elsewhere but
`PcdSystemMemoryBase|0x80000000` is the same. Prior lanes:
HOBSRC §4 rank-2 hypothesis, HOBZERO §1, DXESEQ §1a/§2 (cited).

## Verdict

**Ruled out.** `ValidateMemoryMap` deadloops only on an *adjacent*
(sorted) overlap whose current region base is `>= 0x80000000`.
Recomputed with that exact algorithm on the FD10 table:
in-filter adjacent overlaps `[]`; the 4 stock MMIO overlaps are
all skipped by the `< PcdSystemMemoryBase` branch. Independently,
Validate runs in SEC (`MemoryPeim`, before any DxeCore/GCD), so a
triggered deadloop would freeze in SEC after an `Overlap!` ERROR
line and could never produce a later DxeCore `Length` assert.

## 1. ValidateMemoryMap exact code

`SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c:41-82`
(snapshot = pristine):

```c
STATIC VOID
ValidateMemoryMap (
  IN OUT EFI_MEMORY_REGION_DESCRIPTOR *MemoryDescriptor,
  IN     UINT8                         MemoryDescriptorCount)
{
  BOOLEAN IsInvalid = FALSE;

  // Verify Memory Region Count
  ASSERT (MemoryDescriptorCount - 1 < MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT);   // :50

  // Sort Memory Regions
  PerformQuickSort (MemoryDescriptor, MemoryDescriptorCount, sizeof (EFI_MEMORY_REGION_DESCRIPTOR), CompareMemoryRegions);  // :53

  for (UINT8 i = 0; i < MemoryDescriptorCount - 1; i++) {                          // :56
    EFI_MEMORY_REGION_DESCRIPTOR *CurrentRegion = &MemoryDescriptor[i];            // :58
    EFI_MEMORY_REGION_DESCRIPTOR *NextRegion    = &MemoryDescriptor[i + 1];        // :59
    EFI_PHYSICAL_ADDRESS EndAddress = CurrentRegion->Address + CurrentRegion->Length;  // :62

    // Skip Register Regions
    if (CurrentRegion->Address < FixedPcdGet64 (PcdSystemMemoryBase)) {            // :65
      continue;                                                                    // :66
    }

    // Check for Overlap
    if (EndAddress > NextRegion->Address) {                                        // :70
      DEBUG ((EFI_D_ERROR, "\"%a\" (0x%llx) and \"%a\" (0x%llx) Overlap!\n", CurrentRegion->Name, CurrentRegion->Address, NextRegion->Name, NextRegion->Address));  // :71
      IsInvalid = TRUE;                                                            // :74
    }
  }

  if (IsInvalid) {                                                                 // :79
    CpuDeadLoop ();                                                                // :80
  }
}
```

Checks performed — exhaustive list from the body above:

| Check | Code | Detail |
|---|---|---|
| Count ASSERT | `:50` | Only `ASSERT` in the function: `MemoryDescriptorCount - 1 < MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT`. No other sanity bound. |
| Sort | `:53`, comparator `:20-39` | `PerformQuickSort` by `Address` only (in place). Sortedness is *imposed*, never pre-checked. No duplicate-base special case (equal bases + nonzero length flags at `:70` if `>=` base). |
| Skip filter | `:65-67` | `continue` when **CurrentRegion** (sorted-low) `Address < PcdSystemMemoryBase`. `a71.dsc`: `PcdSystemMemoryBase\|0x80000000`. Filter tests current only — not next, not end. |
| Overlap | `:62,:70` | Adjacent pairs only (`i`, `i+1` after sort): `Address+Length > Next->Address`. No alignment check, no zero-length check, no `Address+Length` overflow check, anywhere in `:43-82` (harness token-asserted). |

Classes included: **all descriptors, no class filter.** Caller
passes the whole table (`MemoryPeim:120 GetMemoryMap(...);
:123 ValidateMemoryMap(MemoryDescriptor, MemoryDescriptorCount)`,
`GetMemoryMap` = whole `gMemoryDescriptor[]`, `MemoryMapLib.c:176-184`).
Inside Validate the only fields read are `Address`/`Length`
(sort, skip, end) and `Name` (failure print). `HobOption`,
`ResourceType`, `ResourceAttribute`, `MemoryType`, `ArmAttributes`
are never read — AddMem/AddDev/NoHob, SYS_MEM/MEM_RES/MMIO,
Reserv/Conv/MmIO all enter the sort and are filtered solely by
the `:65` current-address test. (FD10 coincidence, harness-asserted:
base `>= 0x80000000` <=> `AddMem` — 41 AddMem at/above, 48
AddDev/NoHob below — so in FD10 the address filter and an AddMem
filter coincide, but the code filter is address-only.)

Failure action: **not an ASSERT, not an error return.**
`VOID` function (`:43-45`); each overlap prints one
`EFI_D_ERROR … Overlap!` line (`:71`, visible under FD10's
ERROR+INFO mask, DXESEQ §1) and sets `IsInvalid`; after the loop
one `CpuDeadLoop()` (`:79-81`) spins forever. `MemoryPeim` has no
recovery path because Validate never returns on failure. Distinct
from the SecMain error-return path (returns -> SecEntry returns ->
`ModuleEntryPoint.S:72-73 b .`), which Validate bypasses entirely
by deadlooping in place.

## 2. FD10 inputs recomputed per the Validate filter

Own parse of the FD10 snapshot (89 descriptors), exact `:53-76`
simulation (sorted adjacent, `:65` skip): in-filter overlaps
`[]`; skipped adjacent overlaps = the 4 below — each pair is
adjacent in sorted order and skipped because its sorted-low
(current) base `< 0x80000000` (`continue` before the `:70` test).

| # | Sorted pair (low -> high) | Bases + sizes | Intersection | HobOption pair | In-filter? |
|---|---|---|---|---|---|
| 1 | `GPU_CC` -> `GPU_CPR` (`MemoryMapLib.c:137-138`) | `0x05090000+0x10000` -> `0x0509A000+0x4000` | `0x4000` (CPR inside CC) | AddDev x AddDev | **No** — low `0x05090000 < 0x80000000` |
| 2 | `MDSS` -> `DISP_CC` (`:168` x `:158`) | `0x0AE00000+0x134000` -> `0x0AF00000+0x20000` | `0x20000` (DISP_CC inside MDSS) | AddDev x AddDev | **No** — low `0x0AE00000 < 0x80000000` |
| 3 | `IMEM Base` -> `IMEM Cookie Base` (`:123-124`) | `0x14680000+0x0002B000` -> `0x146AA000+0x1000` | `0x1000` (Cookie inside Base) | NoHob x AddDev | **No** — low `0x14680000 < 0x80000000` |
| 4 | `QTIMER` -> `APSS_WDT_TMR1` (`:165-166`) | `0x17C00000+0x110000` -> `0x17C10000+0x1000` | `0x1000` (WDT inside QTIMER) | AddDev x AddDev | **No** — low `0x17C00000 < 0x80000000` |

All-pairs recompute agrees: exactly
these 4 pairs (descriptor-order naming in HOBZERO §1: IMEM pair,
GPU pair, DISP_CC/MDSS pair, QTIMER pair); AddMem x AddMem
all-pairs `[]`; no overlapping pair involves AddMem. No duplicate
bases in the table (sort stability irrelevant).

Note on DRAM end (brief discrepancy): Validate performs **no**
overflow check (`:62` unchecked add), so overflow is outside its
reach either way. Per HOBZERO audit text (not the brief's
`0x13A000000`): verified max end `0x1FCB00000`
(`DRAM Above Payload 0x105900000+0xF7200000`), nothing beyond.

## 3. Sequence vs the "DXE Heap line"

Premise correction: **there is no success DXE Heap line.**
`InitializeMemory` (`SiliciumPkg/Sec/Sec.c:53-89`) contains
exactly one `DEBUG` call — the failure line (harness-asserted,
DXESEQ §1a S5 agrees):

```c
LocateMemoryRegionByName ("DXE Heap", &UefiMemoryRegion);    // Sec.c:62
LocateMemoryRegionByName ("DXE_Heap", &UefiMemoryRegion);    // Sec.c:63
if (UefiMemoryBase == 0 && UefiMemorySize == 0) {            // :70
  DEBUG ((EFI_D_ERROR, "Failed to Locate \"DXE Heap\" Memory Region!\n"));  // :71
  return EFI_NOT_FOUND;                                      // :72
}
HobList = HobConstructor (...);                              // :76
Status = MemoryPeim (UefiMemoryBase, UefiMemorySize);        // :80
```

Placement, precisely:

1. The only DXE-Heap DEBUG line (failure, `:71`) is **before**
   Validate — and on that branch Validate never runs (return at
   `:72` -> `SecMain:119-121` return -> `b .` spin). This is the
   FD9 hang mode, not FD10.
2. On FD10 success the locate is **silent**, then immediately
   `HobConstructor` (`:76`) -> `MemoryPeim` (`:80`) ->
   `GetMemoryMap` (`MemoryInitPei.c:120`) ->
   **`ValidateMemoryMap` (`:123`)** -> AddHob loop (`:126-143`)
   -> MMU configure (`:146`).
3. Validate is therefore long **before** GCD: it runs inside
   SEC's `InitializeMemory`, called from `SecMain:118`, before
   `BuildCpuHob:124`, `PlatformPeim:130`, `DecompressFirstFv:145`,
   and `LoadDxeCoreFromFv:152` (the jump to DxeMain, whose GCD
   prints/asserts come after — DXESEQ §1b D3). It does not run
   after, or anywhere near, GCD priming.

Consequence for the user report: "passes the heap line" cannot
mean a literal printed success line (none exists). Read as
"no `Failed to Locate` line, later DxeCore assert seen", it is
already conclusive for this lane: reaching any DxeCore assert
requires `LoadDxeCoreFromFv:152`, reachable only after
`MemoryPeim` returns, which requires Validate to have returned
without deadlooping. A Validate trigger would instead freeze in
SEC showing `"%a" (0x%llx) and "%a" (0x%llx) Overlap!` — not a
`Length` assert. The §2 recompute makes the same point without
relying on screen reading at all.

## 4. Verdict

**Ruled out (passed, double proof).** (a) Exact-algorithm
recompute on the FD10 89-descriptor snapshot: in-filter adjacent
overlaps `[]`, all 4 overlaps out-of-filter (sorted-low base
`< 0x80000000`, none AddMem) — `CpuDeadLoop()` at
`MemoryInitPei.c:80` cannot trigger on this table. (b) Placement:
Validate runs in SEC before DxeCore exists; its failure signature
(`Overlap!` ERROR + spin) is incompatible with any later DxeCore
`Length` assert observation. No live suspect pair. HOBSRC rank-2
deadloop hypothesis is closed for FD10; no descriptor patch is
indicated by this path (a seed-sized `DXE Heap`+0x1000 would be
caught in-filter — see harness seed).

## 5. Harness / seeds / logs

- `scripts/test-valmem.py` — stdlib, writes nothing. Parses
  `--memmap-c`, else FD10 snapshot, else embedded 89-entry table
  (snapshot == embedded asserted when present). Asserts:
  `PcdSystemMemoryBase == 0x80000000` (live dsc), count 89, no
  duplicate bases, exact Validate-sim in-filter `[]` and skipped
  == 4-pair list, AddMem all-pairs `[]`, all-pairs == 4 pairs,
  pair bases/HobOptions out-of-filter, >=0x80000000<=>AddMem
  coincidence, and live tokens for Validate body (no
  alignment/zero/class check), MemoryPeim order, Sec.c order +
  failure-only DEBUG, SecMain order, entry `b .` spin
  (FALLBACK constants labelled under `--fallback`).
  PASS: `logs/phase-valmem-test.log` (snapshot),
  `logs/phase-valmem-fallback.log` (embedded/fallback).
- Seeds FAIL rc=1: literal tmp copy with `DXE Heap` size
  `0x012E9000 -> 0x012EA000` via `--memmap-c`
  (`logs/phase-valmem-seed.log`, in-filter pair
  `DXE Heap`/`Sched Heap` 0x1000); in-memory equivalent
  `--seed-overlap` (`logs/phase-valmem-seed2.log`).
- Cleanup: `logs/phase-valmem-cleanup.log` (scratch
  `tmp/phase-valmem/` removed, harness re-run PASS post-cleanup).
