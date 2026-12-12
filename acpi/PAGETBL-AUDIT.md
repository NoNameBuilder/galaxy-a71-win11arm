# PAGETBL-AUDIT — ArmCpuDxe/ArmMmuLib page-table pool sizing vs FD10 mapped ranges

Host-only static audit. No device ops, no Mu edits, no git. Scratch only
`tmp/phase-pagetbl/` (deleted at end). Logs `logs/phase-pagetbl-*.log`.
Closes the symbolic `M_mmu` term left open in HANGSYNTH LH-b (HANGSYNTH §2:
"(i) symbolic MMU-table term `M_mmu` uncounted").

Sources (snapshot-first, read-only): Basecore feed
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c`
(`UefiCpuPkg/Library/ArmMmuLib/AArch64/ArmMmuLibCore.c`,
`ArmPkg/Drivers/CpuDxe/*`, `EmbeddedPkg/Library/PrePiMemoryAllocationLib/`);
Silicium tree tokens under `/home/signalss/a71/uefi`
(`Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c`,
`Sec/Sec.c`, `Include/Library/MemoryMapLib.h`, `SiliciumPkg.dsc.inc`).
Descriptor tables: embedded FD10-89 / FD2-pristine-71 from
`scripts/test-mmualoc.py` (ast-literal import, harness); TT-run baseline
cross-checked against `scripts/test-cpudxe.py` EMBEDDED_RUNS.

## Verdict

- **There is no page-table pool to size.** No PCD, no static array, no
  reserved arena at either phase. Every translation table is one 4 KB page
  obtained per-table from the phase allocator: Hob-backed top-down
  allocation in SEC/PEI (`PrePiMemoryAllocationLib`), DxeCore memory
  services in DXE (`UefiMemoryAllocationLib` via `ArmPkg/Drivers/CpuDxe/CpuDxe.inf:40,48`
  `ArmMmuLib` + `MemoryAllocationLib`). The only fixed-size array in the
  path is descriptor staging `MemoryTable[MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT]`
  = `MemoryTable[128]` (`MemoryMapLib.h:11`, `MemoryInitPei.c:109`) — it
  holds region descriptors, not page tables.
- **FD10 demand = 47 pages** (`0x2F000` top-down + 47×48 B HOBs = `0x2F8D0`
  PHIT cost) at the 40-bit PA basis (L0 1, L1 1, L2 6, L3 39). FD2
  (pristine-71) demand = 41 pages (`0x297B0`). Delta **+6 pages** (+1 L2,
  +5 L3), total PHIT delta `0x6120`.
- **Margin: large.** Demand is <4% of pre-MMU PHIT free (`0x9F59F0`,
  SECPHIT model); post-MMU GCD margin vs exact Minimal `0x1D2000` is
  `0x7F4120` (SECPHIT arithmetic) / ≥`0x794000` (GCD-lane model).
  **Pool exhaustion cannot explain the FD10 hang at AP6** — the tables
  whose growth AP6 could trigger are built in SEC before DxeCore starts,
  and DXE growth draws on all of conventional memory, not a pool.
- The named `MMU PageTables` descriptor (`0x9FF8D000+0x3000`, 3 pages) is
  a decoy label: no code reads it as a table base, and 3 pages could not
  hold the 47-page demand anyway (MMUALLOC §1–2, re-verified tokens).

## 1. Pool: location, size, unit, growth failure

### Allocation points (both, exact)

`ArmMmuLibCore.c` (feed, AArch64):

```c
// :362-365  child table, inside UpdateRegionMappingRecursive
TranslationTable = AllocatePages (1);
if (TranslationTable == NULL) {
  return EFI_OUT_OF_RESOURCES;
}
// :395  ZeroMem (TranslationTable, EFI_PAGE_SIZE);

// :834-837  root table, ArmConfigureMmu
TranslationTable = AllocatePages (1);
if (TranslationTable == NULL) {
  return EFI_OUT_OF_RESOURCES;
}
```

Harness asserts `TranslationTable = AllocatePages (1);` occurs exactly
twice and no `AllocatePages (0)` token exists in the live file. No
`Pcd*PageTable*`/`Pcd*TranslationTable*`/`PcdMmuDescriptors` token exists
in `ArmMmuLibCore.c`, `SiliciumPkg.dsc.inc`, or `MemoryMapLib.h`
(harness regex, 0 hits). Unit: `TT_ENTRY_COUNT 512`
(`MdePkg/Include/AArch64/AArch64Mmu.h:43`) × 8 B = one `EFI_PAGE_SIZE`
(4 KB) page per table, `ZeroMem`'d at `EFI_PAGE_SIZE` (`:395`); root
allocates a full page but only `RootTableEntryCount` entries are used
(`:843-845,858` — at 40-bit PA, 2 entries, 16 B reported; the
`TranslationTableSize` out-param reports root entries only, never the
47-page total).

### Phase allocators (the actual "pool")

| Phase | Allocator | Backing | On exhaustion |
|---|---|---|---|
| SEC/PEI (initial build, `ArmConfigureMmu` via `MemoryPeim`) | `EmbeddedPkg/Library/PrePiMemoryAllocationLib` (`SiliciumPkg.dsc.inc:346`) | PHIT free range inside DXE Heap segment: `EfiFreeMemoryTop` decremented top-down (`MemoryAllocationLib.c:49,60,72`), one 48 B `EFI_HOB_MEMORY_ALLOCATION` per page at low end (`:77-83`) | `InternalAllocatePages` returns `NULL` when `NewTop < EfiFreeMemoryBottom + sizeof(EFI_HOB_MEMORY_ALLOCATION)` (`:65-67`) or on underflow (`:56-58`); no DEBUG in allocator; `FreePages` is a no-op — "The allocated memory is lost" (`:275-282`) |
| DXE (live growth via `ArmSetMemoryAttributes`) | `UefiMemoryAllocationLib` (`SiliciumPkg.dsc.inc:359`; `CpuDxe.inf:48`) | DxeCore conventional-memory pages | `AllocatePages` returns `NULL` → `EFI_OUT_OF_RESOURCES` (`ArmMmuLibCore.c:362-365`) |

Growth failure is **never silent-stop and never `RETURN_BUFFER_TOO_SMALL`**:
child/root alloc failure returns `EFI_OUT_OF_RESOURCES` up the recursion;
`UpdateRegionMappingRecursive` frees the partially built new subtree when
the failing level created it (`:447-460`, `FreePageTablesRecursive` +
`FreePages`), then propagates. Existing live entries are not reverted.

Block-mapping condition (why most descriptors cost no child pages),
`ArmMmuLibCore.c:341-343` verbatim:

```c
if ((Level <= 0) || (((RegionStart | BlockEnd) & BlockMask) != 0) ||
    ((Level < 3) && (((UINT64)PageTable & ~BlockMask) == RegionStart)) ||
    IsTableEntry (*Entry, Level))
```

Descent (new table alloc) iff: root level (L0 never blocks), region
start/end misaligned for the level block, the current table page lies
inside the block being mapped, or a table entry already exists. Otherwise
a block entry is written in the parent: L1 = 1 GB block, L2 = 2 MB block,
L3 = 4 KB page (`:474-482`). No PCD gates this; it is pure address
arithmetic on `BlockMask` (`BlockShift = (Level+1)*9 + 16`, `:307`).

## 2. Demand FD10

Mapped ranges: 89 descriptors, union coverage `0x176EBE000` =
6,290,137,088 B (5.86 GiB), raw sum incl. 4 overlapping pairs
`0x176EE4000`, span `0x100000..0x1FCB00000`. (Task premise "~3.25 GB DRAM
range" does not match the descriptor arithmetic — computed values above;
the largest single stretch, top WB chain `0xA1C01000..0x1FCB00000`, is
itself `0x15ABFF000` ≈ 5.9 GiB decimal. Flagged, not used.)

Demand formula (faithful mirror of `UpdateRegionMappingRecursive`
allocation counting, harness `simulate()`):

```
pages = 1 (root, AllocatePages(1) :834)
      + Σ over each L1 index touched needing descent: 1 L1 table
      + Σ over each misaligned L1 block: L2 tables
      + Σ over each L2 block with a sub-2MB edge / attr change: L3 tables
cost  = pages × 0x1000 (top-down) + pages × 48 B (alloc HOBs, PEI only)
```

FD10 at 40-bit PA (`MaxAddressBits=40`, `T0SZ=24`, root level 0,
`ArmMmuLibCore.c:745-754,155,166`; one L0 entry covers 512 GB ≥ max end
`0x1FCB00000`, so a single L1 table suffices):

| Level | FD10 | Bytes |
|---|---|---|
| L0 root | 1 | `0x1000` |
| L1 | 1 | `0x1000` |
| L2 | 6 | `0x6000` |
| L3 | 39 | `0x27000` |
| **Total** | **47 pages** | top range `[0x9BBD1000, 0x9BC00000)` |

Reconciliation with CPUDXE "47 TT runs": the equality is **coincidence,
not a formula**. Runs (DEV 39 + NC 4 + WB 3 + WT 1 = 47, harness
`tt_runs()` == CPUDXE `EMBEDDED_RUNS` exactly) count maximal
same-attribute address spans; pages count table-tree nodes. A run costs
zero child pages where it fills whole 1 GB/2 MB blocks (the entire top WB
run is L1/L2 block entries in the single L1 table plus ≤6 L2 tables), and
a single run can cost several L3 tables at its misaligned edges. That
both numbers are 47 (and L3 pages 39 == DEV runs 39) is arithmetic
accident on this map — the harness asserts both independently.

Sensitivity: root level is runtime PA-bits (`ArmGetPhysicalAddressBits`,
`ID_AA64MMFR0_EL1.PARange`). At 36-bit basis (root L1) FD10 = 46 pages,
FD2 = 40; at 48-bit, 47/41 as above (harness checks 36-bit = 46). No basis
in 36–48 changes the verdict (MMUALLOC §2 same range).

## 3. Demand FD2 vs FD10 delta

FD2 descriptor set = pristine 71 (memmap patches begin at FD3/R08;
≤FD2 rows are ACPI/serial only — ROWSTRIAGE, HAKIOSDIFF R01–R07 at FD2,
R08 first FD3). Descriptor growth 71→89 (+18) is **partitioning, not
range growth**: mapped-byte sum identical (`0x176EE4000` both), union
identical, TT runs identical (47 = 39/4/3/1 both, harness), max end
identical. FD10 carves/splits (WLAN MSA, PIL NPU, IPA FW/GSI, GPU, R12
Reserv splits) subdivide existing WB spans with the same arm token, so
attribute runs do not grow — but each new small descriptor
(`0x2000` GPU, `0x5000` GSI, `0x10000` IPA FW edges inside a formerly
single WB block) forces descent past a block boundary, allocating L2/L3
tables that FD2's coarse descriptors did not need.

| | FD2 (71) | FD10 (89) | Δ |
|---|---|---|---|
| Pages (L0/L1/L2/L3) | 41 (1/1/5/34) | 47 (1/1/6/39) | +6 (+1 L2, +5 L3) |
| Top-down bytes | `0x29000` | `0x2F000` | +`0x6000` |
| Alloc HOBs | 41×48 = `0x7B0` | 47×48 = `0x8D0` | +`0x120` |
| **Total PHIT cost** | **`0x297B0`** | **`0x2F8D0`** | **+`0x6120`** |

This `0x6120` is the complete descriptor-growth effect on page-table
demand. Against the GCD margin (≥`0x794000`) it is two orders of
magnitude smaller; it cannot promote LH-b.

## 4. Margin and hang form if exhausted

Margin (SECPHIT model, MMUALLOC §3 arithmetic, harness-checked):
segment `0x12E9000` − low-end incl. MMU `0x1EE0` (56 + 106×48 + 47×48 +
504) − top-down incl. MMU `0x921000` (FVMAIN `0x8AD000` + scratch
`0x10000` + DxeCore `0x35000` + MMU `0x2F000`) = GCD length `0x9C6120`;
margin vs exact Minimal `0x1D2000` = **`0x7F4120`**. GCD-lane model
(length `0x966000`) gives `0x794000`. Either way MMU demand (`0x2F8D0`,
3.0% of pre-MMU PHIT free `0x9F59F0`) leaves >7.5 MB headroom. There is
no fixed pool whose exhaustion is reachable by descriptor growth: PEI
"pool" is the whole PHIT free range, DXE "pool" is all conventional
memory.

Hang forms (exact screen text), two distinct phases — neither matches a
DxeCore Length assert:

1. **PEI initial build exhausted** (`ArmConfigureMmu` alloc NULL →
   `EFI_OUT_OF_RESOURCES`): allocator prints nothing; `MemoryPeim`
   prints exactly one line then returns the status
   (`MemoryInitPei.c:147-150`):
   `Failed to Configure MMU! Status = <EFI_OUT_OF_RESOURCES string>`
   (`DEBUG ((EFI_D_ERROR, "Failed to Configure MMU! Status = %r\n", Status))`).
   `SecMain` then returns silently (`Sec.c:118-121`,
   `if (EFI_ERROR (Status)) { return; }`, no print, no ASSERT).
   Screen form: that single ERROR line, then blank freeze — no
   `[Sec]`/`[DxeCore]` assert line. This is pre-DxeCore; a CD10 hang
   showing DxeCore/AP lines proves this branch did not fire.
2. **DXE live growth exhausted** (AP6-era `ArmSetMemoryAttributes` split
   needs a page, `AllocatePages` NULL): ArmCpuDxe itself prints nothing
   (`CpuSetMemoryAttributes` returns status bare,
   `CpuMmuCommon.c:303-306`). The DxeCore notify caller prints
   (`MemoryProtection.c:331-338`)
   `SetUefiImageMemoryAttributes failed on <addr> of length <len> with attributes <attr> - <Status>`
   (format `"%a failed on %llx of length %llx with attributes %llx - %r\n"`)
   then `ASSERT_EFI_ERROR (Status)` (`:339`) — screen shows
   `ASSERT [DxeCore] ... !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)`
   (LH-a rank (2) form in HANGSYNTH/MX-C3), **not** a Length expression.
   `RemapUnusedMemoryNx` variant (inert on FD10, policy 0) ignores the
   return entirely (`CpuDxe.c:356-361`, no status check) — silent
   continuation, no hang.

SyncCacheConfig (AP6 step 5, CPUDXE §4) allocates nothing: read-only TT
walk. AP6 has no pool-exhaustion hang form of its own.

## 5. Harness / seed / logs / cleanup

- `scripts/test-pagetbl.py` (stdlib only): live-source tokens (pool
  `AllocatePages (1)` ×2, no PCD tokens, `TT_ENTRY_COUNT 512`, allocator
  NULL/HOB/no-op-loss tokens, both failure screen texts; labelled
  fallback snippets when feed absent), arithmetic (89/71 counts,
  alignment, mapped sums/union, TT runs ==47 == CPUDXE embedded,
  simulated 47/41 pages by level, +6-page/`0x6120` delta, 36-bit
  sensitivity 46, margin `0x7F4120`, 3-page decoy descriptor).
  PASS: `logs/phase-pagetbl-harness.log` (33 checks, rc=0).
- Seed: `--seed --armmmu-c tmp/phase-pagetbl/seed/ArmMmuLibCore.c` —
  pool-size token flipped `AllocatePages (1)` → `AllocatePages (0)` in
  the tmp copy only (×2) → FAIL rc=1 on exactly the two pool-token
  checks (`logs/phase-pagetbl-seed.log`).
- Post-cleanup rerun PASS and scratch cleanup:
  `logs/phase-pagetbl-harness-postclean.log`,
  `logs/phase-pagetbl-cleanup.log`. Scratch lived only in
  `tmp/phase-pagetbl/`, deleted before finish.
