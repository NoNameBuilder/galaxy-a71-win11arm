# PEI MMU page-table allocation audit (MMUALLOC lane)

## Verdict

**Runtime MMU tables are heap-allocated, not descriptor-fixed. They eat
`0x2F8D0` of PHIT headroom FD10 — margin survives.**

- FD10: **47 table pages** (`0x2F000` top-down) + 47 allocation HOBs
  (`0x8D0` low-end list) = **`0x2F8D0` total PHIT shrink**.
- SECPHIT headroom before MMU ≈ `0x815000` (exact model §3: `0x8159F0`).
  MMU term eats 3.6%; remaining exact margin vs Minimal (`0x1E0000`)
  = **`0x7E6120` > 0**. Verdict: **no** — MMU tables do not cause the
  GCD assert.
- Pristine comparison: 41 pages, total shrink `0x297B0`.
- The `MMU PageTables` descriptor (`0x9FF8D000+0x3000`) is **not** table
  storage: no code path reads its address as a translation-table base
  (§1). Its own overlap with the DXE Heap segment is 0 B, but the
  runtime term is the heap allocation, not 0.

Fix delivered: `patches/mmualoc-note.patch` — **NEGATIVE, comment-only**
(no SEC allocation defect proven; heap allocation is the upstream PrePi
design and pristine boots). Applies rc=0 on FD10 `MemoryMapLib.c` in
scratch; stripped == original (`logs/phase-mmualoc-patch.log`).

## Scope / methods

Host-only, no device ops, no git ops. Mu tree
`/home/signalss/a71/uefi` and Basecore feed
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c` read-only;
whole-file snapshots copied first into `tmp/phase-mmualoc/snap/`
(deleted at end, verified empty). Mu-tree `Mu_Basecore` copy of
`ArmMmuLibCore.c` is byte-identical to the Basecore feed copy
(sha256 prefix `bf3be06245f00c6d`, 0 diff lines) — citations use the
feed path.

FD10 descriptor table is not on disk (prior lane scratch deleted);
reconstructed in scratch by applying the FD10 memmap stack
(`memmap-msa -> memmap-fwregions -> memmap-reserved ->
memmap-reserved2 -> memmap-modem -> memmap-heap-fix`, order per
`scripts/fd-build-windows10.sh`) to a pristine `MemoryMapLib.c` copy.
Reconstruction checks: 89 descriptors, `DXE Heap` at `:109`
`0x9A917000+0x12E9000`, tail descriptors unchanged (§2) — matching
SECPHIT §3.

Table counts are a faithful Python mirror of
`UpdateRegionMappingRecursive` allocation counting (harness
`scripts/test-mmualoc.py`, §5), cross-checked by hand against the
code conditions quoted below.

## 1. Code trail: descriptor address never used

Call chain (only `ArmConfigureMmu` call site in Silicium+Qcom source;
grep of `Silicon/Silicium` + `Silicon/Qualcomm/QcomPkg` `.c` files):

```
Sec.c:76-80  HobConstructor(heap base..top); PrePeiSetHobList;
             MemoryPeim(UefiMemoryBase, UefiMemorySize)
MemoryInitPei.c:120  GetMemoryMap(&MemoryDescriptor, &Count)
MemoryInitPei.c:126-143  per descriptor: AddHob(d); MemoryTable[i] =
             {PhysicalBase=VirtualBase=Address, Length, ArmAttributes}
             (only HobOnlyNoCacheSetting skipped, :131)
MemoryInitPei.c:146  ArmConfigureMmu(MemoryTable,
                       &TranslationTableBase, &TranslationTableSize)
```

Dead outputs: `TranslationTableBase/Size` are locals declared
`MemoryInitPei.c:111-112`, written only by the `:146` call, never read
(harness asserts exactly 2 occurrences each). `"MMU PageTables"` string
occurs in **none** of `Sec.c`, `MemoryInitPei.c`, `ArmMmuLibCore.c`.
`ArmConfigureMmu` (`ArmMmuLibCore.c:714-718`) takes only the region
table; there is no parameter that could carry `0x9FF8D000`.

Library resolution (`SiliciumPkg.dsc.inc`): `ArmMmuLib ->
UefiCpuPkg/Library/ArmMmuLib/ArmMmuBaseLib.inf` (`:174`), SEC-scope
`MemoryAllocationLib -> EmbeddedPkg/Library/PrePiMemoryAllocationLib`
(`:344-346`), `ArmLib -> MdePkg/Library/ArmLib/ArmBaseLib.inf` (`:135`).
CpuDxe (`ArmPkg/Drivers/CpuDxe/CpuDxe.inf`, `SiliciumPkg.dsc.inc:401`)
is a DXE component loaded long after GCD init; its
`ArmSetMemoryAttributes` path updates the **live** tables via
`ArmGetTTBR0BaseAddress()` (`ArmMmuLibCore.c:700-709`) — in-place, not
descriptor-based, and outside the SEC PHIT term. No PEI `CpuPei` MMU
setup exists in this platform.

Allocator (`PrePiMemoryAllocationLib/MemoryAllocationLib.c`):

```c
AllocatePages(p) -> InternalAllocatePages(p, EfiBootServicesData)  // :99-106
  NewTop  = EfiFreeMemoryTop & ~EFI_PAGE_MASK                       // :49
  NewTop -= PagesSize                                               // :60
  EfiFreeMemoryTop = NewTop                                         // :72
  BuildMemoryAllocationHob(NewTop, PagesSize, BsData)               // :77-81
FreePages(...) { /* allocated memory is lost */ }                   // :275-282 no-op
```

`BuildMemoryAllocationHob` (`PrePiHobLib/Hob.c:824-851`) =
`CreateHob(EFI_HOB_TYPE_MEMORY_ALLOCATION,
sizeof(EFI_HOB_MEMORY_ALLOCATION))` (`:837`) = 48 B in the HOB list
(`PiHob.h` alloc struct: hdr 8 + GUID 16 + base 8 + len 8 + type 4 +
reserved 4). So **each table page costs `0x1000` of `EfiFreeMemoryTop`
plus one 48 B MemoryAllocation HOB** at the low end. Orphan tables in
the recursive splitter (`TablesToFree`, `ArmMmuLibCore.c:489-497`)
would also leak (`FreePages` no-op), but the guard-page split that
creates orphans cannot trigger here: `AllocatePages` itself mutates no
table entry between the two `IsTableEntry` checks (`:347` vs `:372`)
in this call path — simulation produces 0 orphans both maps.

Table allocation points in `ArmMmuLibCore.c`:

- root: `TranslationTable = AllocatePages (1)` (`:834`), then
  `ArmSetTTBR0 (TranslationTable)` (`:889`);
- children: `TranslationTable = AllocatePages (1)` (`:362`) inside
  `UpdateRegionMappingRecursive`, `ZeroMem(..., EFI_PAGE_SIZE)` (`:395`),
  linked via `TT_TYPE_TABLE_ENTRY` (`:462-464`);
- descent forced when `Level <= 0`, region start/end misaligned for
  the level block, the current table page itself lies in the block
  being mapped (`:341-343`), or a table entry already exists.

Misleading output (not used by caller): `*TranslationTableSize =
RootTableEntryCount * sizeof(UINT64)` (`:843-845`) reports only the
root table's used entries (16 B at 40-bit, §2), **not** the total
47-page allocation. Using it as the MMU term would undercount by
`0x2EFC0`.

## 2. Size formula and exact counts

4 KB granule: `TT_ENTRY_COUNT = 512` (`AArch64Mmu.h:43`), one page per
table. `ArmGetPhysicalAddressBits()` reads `ID_AA64MMFR0_EL1.PARange`
(`ArmLibSupport.S:172-186`, table 32/36/40/42/44/48/52) at runtime.

40-bit PA (task basis): `MaxAddressBits = MIN(40, 48) = 40`
(`ArmMmuLibCore.c:745-749`), `T0SZ = 64-40 = 24` (`:753`),
`GetRootTableLevel = (24-16)/9 = 0` (`:166`),
`GetRootTableEntryCount = 512 >> ((24-16) % 9) = 512>>8 = 2` (`:155`).
Full page allocated regardless (`:834`), only 2 entries zeroed (`:858`).
Coverage per entry: L0 512 GB (`2^39`), L1 block 1 GB, L2 block 2 MB,
L3 page 4 KB. Max descriptor end is `0x1FCB00000` (< 2^39), so a
single L0 entry / L1 table serves the whole map; L2/L3 tables appear
only where alignment forces descent (small MMIO/device regions,
misaligned DRAM edges, the table-heap block rule `:342`).

Faithful-simulation counts (sorted-by-address region order, exactly
as `MemoryInitPei.c:53,126` feeds `MemoryTable`; NoHob descriptors
are mapped too — only `HobOnlyNoCacheSetting` is skipped):

| Map | L0 | L1 | L2 | L3 | Pages | Top bytes |
|---|---|---|---|---|---|---|
| Pristine (71) | 1 | 1 | 5 | 34 | **41** | `0x29000` |
| FD10 (89) | 1 | 1 | 6 | 39 | **47** | `0x2F000` |

Sensitivity (simulated PA 36–48): 41–43 pages pristine / 47–48 FD10 —
root level/entry-count changes do not move the conclusion.

Descriptor tail (both maps identical):

```
SEC Heap        0x9FF00000+0x8C000   ends 0x9FF8C000
CPU Vectors     0x9FF8C000+0x1000    ends 0x9FF8D000  (pristine :55, FD10 :116)
MMU PageTables  0x9FF8D000+0x3000    ends 0x9FF90000  (pristine :56, FD10 :117)
UEFI Stack      0x9FF90000+0x40000   ends 0x9FFD0000  (pristine :57, FD10 :118)
```

The descriptor reserves only **3 pages**, sandwiched contiguously —
even if code used it, 47 pages cannot fit without overwriting
`UEFI Stack`. This corroborates §1: the name is a mapping/reservation
label (it gets resource + BsData allocation HOBs via `AddHob`
`MemoryInitPei.c:92-99`, and an identity MMU mapping like every other
descriptor), not table storage.

## 3. Intersection math (exact)

Runtime allocation range (first top-down consumer — `MemoryPeim`
runs before `DecompressFirstFv`/`LoadDxeCoreFromFv`, `Sec.c:80,145,152`):

| Map | Heap segment | Tables range | Overlap w/ segment | Overlap w/ descriptor |
|---|---|---|---|---|
| Pristine | `0x97700000+0x4500000` | `[0x9BBD7000, 0x9BC00000)` | `0x29000` (100%) | 0 |
| FD10 | `0x9A917000+0x12E9000` | `[0x9BBD1000, 0x9BC00000)` | `0x2F000` (100%) | 0 |

Descriptor range `[0x9FF8D000, 0x9FF90000)` vs FD10 segment: gap
`0x9FF8D000 - 0x9BC00000 = 0x438D000`, overlap **0 B**. The
descriptor's own BsData allocation HOB therefore subtracts nothing
from a heap-segment GCD candidate beyond its 48 B list cost (already
in SECPHIT's low-end count) — but the runtime tables subtract via
PHIT movement, next section. Both statements are needed; quoting
only "descriptor outside heap ⇒ MMU term 0" would be wrong.

PHIT arithmetic FD10 (segment length `0x12E9000`; SECPHIT §4 model):

```
low-end excl MMU   56 + 106*48 + 504            = 0x1610
low-end incl MMU   0x1610 + 47*48               = 0x1EE0
top-down excl MMU  FVMAIN 0x8AD000 + scratch 0x10000 + DxeCore 0x35000 = 0x8F2000
top-down incl MMU  + 47 pages                   = 0x921000
GCD length excl    0x12E9000 - 0x1610 - 0x8F2000 = 0x9F59F0   (SECPHIT ~0x9F5000)
GCD length incl    0x9F59F0 - 0x2F8D0            = 0x9C6120
margin incl        0x9C6120 - 0x1E0000           = 0x7E6120
MMU total shrink   0x2F000 (FreeTop) + 0x8D0 (FreeBottom) = 0x2F8D0
```

GCD-lane inputs from this lane: **MMU term FD10 = `0x2F8D0`**
(`0x2F000` top + `0x8D0` list), tables at `[0x9BBD1000, 0x9BC00000)`,
47 BsData allocation HOBs of 48 B each in the list. Pristine term
`0x297B0` (`0x29000 + 0x7B0`) if the lane sims pristine too.

## 4. Other SEC HOBs inside the DXE Heap segment (for GCD lane)

**Low end — HOB list itself lives at segment base.** `Sec.c:76`
`HobConstructor((VOID*)UefiMemoryBase, ..., (VOID*)UefiMemoryBase,
(VOID*)(base+size))`; `Hob.c:91-95` sets `EfiFreeMemoryBottom =
HobEnd+1` = base+56 (48 B PHIT + 8 B end header). `CreateHob`
(`Hob.c:120,128-140`) appends 8-aligned at `EfiEndOfHobList` and
advances `EfiFreeMemoryBottom`. FD10 low-end inventory at DxeCore:

| Item | Bytes | Evidence |
|---|---|---|
| PHIT + end marker | 56 | `Hob.c:78,94` |
| Descriptor HOBs 87 res + 19 alloc ×48 | `0x13E0` | `MemoryInitPei.c:92-99`; counts §2 |
| **MMU table alloc HOBs 47 ×48** | **`0x8D0`** | §1 (`ArmMmuLibCore.c:362,834` -> `Hob.c:837`) |
| Ancillary fixed (stack 48, MemTypeInfo 72, CPU 16, Fv 24, Guid 32×4, FV/FV2/FV3 144, Module 72) | 504 | SECPHIT §4b; `Sec.c:86,124,142`, `PlatformPei.c:93,97,100,133`, `FwVol.c:961-977`, `PrePiLib.c:149` |
| Pool HOBs (variable) | symbolic | `AllocatePool` = `CreateHob(MEMORY_POOL, align8(8+size))` (`MemoryAllocationLib.c:347-352`, `PiHob.h:481-486`); conditional Guid HOBs `PlatformPei.c:105,114,120` ≤32 B each — GCD lane residual, excluded from MMU term |

Low-end total incl. MMU (excl. pool/conditional): `0x1EE0`
(base `0x9A917000` -> `EfiFreeMemoryBottom` ≈ `0x9A918EE0`).

**High end — page allocations down from segment top** (`0x9BC00000`
both maps; each also one 48 B alloc HOB in the list above, except
counted in rows per SECPHIT §4):

| Consumer | Size | Range/mechanism |
|---|---|---|
| **MMU tables (this lane)** | `0x2F000` | first, `[0x9BBD1000,0x9BC00000)` |
| LZMA scratch | `0x10000` | `FwVol.c:446 AllocatePages` |
| FVMAIN decompressed dst | `0x8AD000` | `FwVol.c:454 AllocatePages(+1 page)` |
| DxeCore image | `0x35000` | `PrePiLib.c:35,81 AllocateCodePages->AllocatePages`; no stack pages (`Sec.c:152` passes StackSize 0) |

**Outside segment** (HOBs in list, memory elsewhere): stack memory
`0x9FF90000+0x40000` (`a71.dsc:73-74` PCDs, `Sec.c:86`); FV region
memory at `PcdFvBaseAddress` (`PlatformPei.c:133`); every descriptor
allocation-HOB range except `DXE Heap` itself (Conv, spans whole
segment — GCD fallback uses PHIT free range, SECPHIT §4a). PEI pool
growth shares the low end with the HOB list (same `CreateHob`
mechanism), it is not a separate arena.

## 5. Harness / logs

`scripts/test-mmualoc.py` (stdlib, writes nothing): parses embedded
pristine-71/FD10-89 descriptor tables + live Mu `MemoryMapLib.c` when
present, asserts MMU descriptor `0x9FF8D000+0x3000` and tail
contiguity, simulates exact table counts (41/47) and top-down ranges,
asserts overlap math (runtime 100% in segment, descriptor 0 B), PHIT
arithmetic (`0x2F8D0`, margin `0x7E6120`), and live code-trail tokens
(dead `TranslationTableBase` outputs, no descriptor reference).
Seed: `--mmu-address 0x9B000000` (descriptor moved into heap segment
in the harness's tmp-equivalent embedded data) -> FAIL exit 1.

Logs: `logs/phase-mmualoc-test.log` (PASS),
`logs/phase-mmualoc-seed.log` (FAIL as required),
`logs/phase-mmualoc-patch.log` (patch rc=0, comment-only),
`logs/phase-mmualoc-cleanup.log` (post-cleanup PASS + scratch empty).
