# CAP128-AUDIT — 128-descriptor cap origin (HOBPOOL finding)

Host-only static source. No device ops, no Mu edits, no git. Scratch
only `tmp/phase-cap128/` (deleted at end). Logs
`logs/phase-cap128-*.log`. Sources snapshot-first: FD10 source is
`tmp/phase-fd10/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c`
(sha256 `9854437d23ee…`, **89 descriptor tokens**, `DXE Heap
0x9A917000+0x012E9000` at `:109`); its consumer files
(`MemoryMapLib.h`, `MemoryInitPei.c`, `Sec.c`) are byte-identical to
live (harness/inventory sha256). Live `/home/signalss/a71/uefi` itself
is pristine FD2, not FD10: `MemoryMapLib.c` sha256
`3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99`,
71 descriptor tokens (HAKIOSDIFF pristine, clone-verified). The
harness asserts snapshot **==89** and live **==71**, and cross-checks
89 by replaying the six `patches/*memmap*.patch` +
`memmap-heap-fix.patch` hunks over the live tokens
(71→73→75→78→89→89→89; replay also serves as fallback if the snapshot
is absent), matching the binary parses in R0911TRACE/R1214TRACE
(71 desc FD2 / 89 desc FD10 in `windows*.fd`).

## Verdict

**The 128 cap is a compile-time `#define`, not a PCD and not a field
width.** `MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT 128`
(`Silicon/Silicium/SiliciumPkg/Include/Library/MemoryMapLib.h:11`).
Exactly two consumers use it, both in `MemoryInitPei.c`: the debug
`ASSERT (MemoryDescriptorCount - 1 < MAX_...)` (`:50`) and the stack
array `MemoryTable[MAX_...]` (`:109`, 128 × 32 B = 4096 B). The
descriptor table itself is **unsized** (`gMemoryDescriptor[]`,
`MemoryMapLib.c:18`) and its count is `UINT8` (`GetMemoryMap` out-param
`MemoryMapLib.h:121`, `ARRAY_SIZE` assigned at `MemoryMapLib.c:122`),
so 128 is neither an allocation bound on the table nor a width
limit (UINT8 admits 255). Descriptor 129 in debug deadloops on the
`:50` ASSERT before any fill; in release it writes one 32-byte
`ARM_MEMORY_REGION_DESCRIPTOR` past the stack `MemoryTable` (no
truncation, no wrap — at 129). Nominal FD10 headroom is 39 slots
(128−89); sentinel-safe headroom is 38 (see §1).

## 1. Cap definition and descriptor-129 behavior

Definition: `MemoryMapLib.h:11`
`#define MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT 128`, next to
`#define MAX_MEMORY_REGION_NAME_LENGTH 32` (`:12`). No PCD token of
this name/value exists (harness: define is the only `128` binding in
`Silicon/Silicium`). Structs: `EFI_MEMORY_REGION_DESCRIPTOR`
(`MemoryMapLib.h:42-51`) = `Name[32]` + Address 8 + Length 8 +
5×4 enum/attr fields = 68 B → **72 B** padded (`0x48`, the FD stride
in R0911TRACE/R1214TRACE); `ARM_MEMORY_REGION_DESCRIPTOR`
(`Mu_Basecore/MdePkg/Include/Library/ArmLib.h:40-45`) = 8+8+8+4 →
**32 B** padded, so `MemoryTable[128]` = 4096 B on the SEC stack.

Consumers, in execution order (`SecMain → InitializeMemory →
MemoryPeim`, `Sec.c:62,76,80`):

| # | Consumer | file:line | Bound | Cap? |
|---|---|---|---|---|
| 1 | SEC name lookup `LocateMemoryRegionByName ("DXE Heap"/"DXE_Heap")` | `Sec.c:62-63`, loop `MemoryMapHelper.c:21` (addr variant `:54`) | `UINT8 i < MemoryDescriptorCount` | **No** — reads the unsized table; 129 entries read validly |
| 2 | PHIT construction `HobConstructor (DXE Heap base, size, …)` | `Sec.c:76-77` → `PrePiHobLib/Hob.c:67-99` | PHIT fields only, no descriptor loop | **No** cap token in Sec.c/Hob.c |
| 3 | Validate `ASSERT (Count - 1 < MAX_...)` | `MemoryInitPei.c:50`, called `MemoryPeim:123` after `GetMemoryMap:120` | debug-only | **Yes — first enforcement** |
| 4 | Table fill + HOB build | `MemoryInitPei.c:126-143`: `AddHob:128` per descriptor, `MemoryTable[Index]` writes `:136-139`, `Index++:142`; only `HobOnlyNoCacheSetting` skips (`:131-133`) | `UINT8 i < Count`, `Index` unbounded | **Yes — stack array `:109`** is the physical bound |
| 5 | MMU sentinel scan `while (MemoryTable->Length != 0)` | `ArmMmuLibCore.c:860-867` | zero-`Length` sentinel in `MemoryTable` | Implicit: needs a zero slot after the fill |
| 6 | GCD add loop | `Gcd.c:2927` HOB walk → `CoreInternalAddMemorySpace:3002` → `CoreConvertSpace:1433` | `!END_OF_HOB_LIST (Hob)` | **No** — heap linked list (§4) |

At descriptor 129 (one initializer added to `gMemoryDescriptor[]`):

- **Compile/link: no overflow.** The array is unsized (`[]`,
  `MemoryMapLib.c:18`) and statically initialized, so it lives in
  `.data`, not BSS, and simply grows to 129 × 72 B; there is no
  fixed-array neighbour in the translation unit to overflow into
  (next item is the `GetMemoryMap` function, `MemoryMapLib.c:115`;
  FD layout neighbours are linker-chosen, not source-determined).
  `*MemoryDescriptorCount = ARRAY_SIZE (...)` (`:122`) assigns 129
  into a `UINT8` — fits, no truncation/wrap at 129. Truncation bites
  only at ≥256 descriptors (256→0, 257→1, …), silencing every loop.
- **Debug (this `-b DEBUG` build): `ASSERT` deadloop, before fill.**
  Lookup (step 1) and PHIT construction (step 2) succeed; `MemoryPeim`
  calls `ValidateMemoryMap` (`:123`) whose `:50` ASSERT evaluates
  `129 - 1 < 128` = false. Screen text per `DebugLib.c:222`
  `ASSERT [%a] %a(%d): %a` + `CpuDeadLoop` (`:235`):
  **`ASSERT [Sec] MemoryInitPei.c(50): MemoryDescriptorCount - 1 < MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT`**.
  No descriptor HOB is built (validate precedes the `:126` loop).
  At exactly 128 the ASSERT passes (`127 < 128`).
- **Release (`NDEBUG`, ASSERT out): stack write past `MemoryTable`.**
  Validate's sort/overlap scan (`:53,56`) runs over the valid 129
  entries; the fill loop builds the #129 resource/alloc HOBs (`AddHob`
  `:128`) and then writes `MemoryTable[Index=128]` (32 B at array
  offset +4096) — the **first out-of-bounds slot**. `Index` has no
  guard (`:142`). Adjacent bytes are the rest of the `MemoryPeim`
  stack frame (locals declared `:108-114` and compiler-placed
  spills/saved registers; exact layout is compiler-defined — **not
  BSS**, and not nameable from source). Each further descriptor
  writes 32 B deeper. The MMU scan (`ArmMmuLibCore.c:860`) then lacks
  a guaranteed zero sentinel and can walk mapping garbage.
- **Sentinel caveat at exactly 128:** the ASSERT admits 128 entries,
  but if all 128 fill the table (no `HobOnlyNoCacheSetting` among
  them — true of both current tables, harness-counted 0), the
  `:860` sentinel read is already one slot past the array. Safe
  ceiling is therefore **127 filled entries**; the ASSERT's 128 is
  one too generous. Only the 128th *filled* entry is affected;
  `HobOnly` descriptors count toward the ASSERT (raw `Count`) but
  not toward the fill.

## 2. Counts reconcile — 71 live, 89 FD10

Harness-grade parse (regex over the 8-field descriptor token
`{"Name", Addr, Len, HobOption, ResourceType, ResourceAttr,
MemoryType, ArmAttr}`), recomputed this lane:

| Era | Source | Descriptors | Resource HOBs | Alloc HOBs | Fill (`MemoryTable`) |
|---|---|---|---|---|---|
| FD2 / pristine | live `MemoryMapLib.c` tokens (sha `3f4872e5…`) | **71** (23 AddMem + 46 AddDev + 2 NoHob) | 69 | 14 | 71 |
| FD10 | snapshot `tmp/phase-fd10/uefi/…/MemoryMapLib.c` (sha `9854437d…`, `:109` heap); replayed-patch set identical | **89** | 87 | 19 | 89 |

Patch replay (descriptor +/- lines only, harness-ordered):
`a71pkg-memmap-msa` −1+3 → **73**; `a71pkg-memmap-fwregions` −2+4 →
**75**; `a71pkg-memmap-reserved` −1+4 → **78**;
`a71pkg-memmap-reserved2` −2+13 → **89** (the R12 window: 13 split
descriptors — 5 `DRAM Above Kernel` + 2 `DRAM Above Payload` Conv
tails around 6 Reserv carves — replacing 2, net **+11**, per
R1214TRACE §Identity); `a71pkg-memmap-modem` ±0 comment-only → 89;
`memmap-heap-fix` −1+1 rename (`DXE Heap Upper`→`DXE Heap
0x9A917000+0x012E9000`) → 89. Total FD2→FD10 **+18** = R08 +2, R09 +2,
R11 +3, R12 +11 — matches R0911TRACE/R1214TRACE binary parses (71/89)
and HOBPOOL's recomputed 69/87 resource, 14/19 alloc counts. No
`HobOnlyNoCacheSetting` descriptor exists in either era, so fill ==
descriptor count in both.

## 3. Headroom budget

Nominal: **128 − 89 = 39 slots** (FD10); sentinel-safe: **127 − 89 =
38** (§1). The merged DSDT adds **zero** descriptors: ACPI tables are
installed post-DxeCore-init by `AcpiTableDxe`/`AcpiPlatformDxe`
(HAKIOSDIFF R05–R07), while the descriptor table is static SEC data
consumed only by `GetMemoryMap`/`MemoryPeim` before DxeCore exists —
no AML byte is ever parsed on that path. Only a patch that edits
`MemoryMapLib.c`'s table (the memmap patches above) spends slots:
each added descriptor costs 1 slot, splitting one range into *k*
costs *k*−1.

Budget note (future carves): hold net descriptor growth ≤38 before
the sentinel binds (≤39 only fires the debug ASSERT); re-check fill
count, not raw count, if any `HobOnlyNoCacheSetting` entry appears.
Raising the cap later means widening `UINT8` count (`MemoryMapLib.h:121`)
*and* reserving a sentinel slot — bumping the define alone past 255
would truncate `Count` to `Count mod 256` (`MemoryMapLib.c:122`).

## 4. GCD segments 136 > cap 128 — distinct counts

The 136 is **not** a descriptor count: it is the elementary-segment
count over `[0, 2^40)` when split at the 87 FD10 resource-HOB range
boundaries (90 covered + 46 `NonExistent` gaps; FD2: 72+46=118 from
69 ranges — HOBPOOL §2, harness-recomputed). GCD entries are built
in DxeCore *after* SEC, from the resource HOBs, by the unbounded
HOB walk at `Gcd.c:2927` → `CoreInternalAddMemorySpace:3002` →
`CoreConvertSpace:1433`, where each split allocates fresh
`EFI_GCD_MAP_ENTRY` pool objects (`CoreAllocateGcdMapEntry:422,429`)
and links them into the sorted map list (`CoreInsertGcdMapEntry:471,480`)
— there is no fixed array and no `MAX_ARM_...` token anywhere in
`Gcd.c`. Splits (post-SEC, including later AP-stage allocations)
therefore raise the segment count freely past 128 without touching
the SEC cap; conflating the two counts is a category error, and even
the modelled 136 sits comfortably in heap-list storage.

## 5. Harness / seed / logs

- `scripts/test-cap128.py` (stdlib): cap define ==128 @
  `MemoryMapLib.h:11`, struct-size recompute (72 B / 32 B / 4096 B),
  consumer tokens + execution-order (`Sec.c` lookup < HobConstructor <
  `MemoryPeim`), cap-token absence in Sec/Helper/Hob/GCD/MemoryMapLib
  sources, ASSERT/sentinel semantics model (128 pass / 129 fail /
  ≥256 UINT8 truncation), live parse **==71** (sha `3f4872e5…`,
  69 res / 14 alloc) + patch-replay intermediates 73/75/78/**89**/89/89
  (87 res / 19 alloc, `DXE Heap 0x9A917000+0x012E9000`, GCD segs
  118 / 136), headroom 39 nominal / 38 sentinel-safe, plus snapshot-first
  FD10 parse ==89 cross-checked against the replay set. Post-cleanup
  PASS (snapshot present; replay alone suffices if it is absent).
- Seed `--seed`: copies live `MemoryMapLib.h` to
  `tmp/phase-cap128/seed/`, flips the cap constant `128`→`127`,
  seeded cap==128 assert must FAIL rc1; production header sha
  unchanged, seed copy removed by the harness.
- Logs: `logs/phase-cap128-inventory.log` (shas, token greps,
  live/replay counts), `-harness.log`, `-seed.log`,
  `-harness-postclean.log`, `-cleanup.log`.

## Cleanup

Scratch only `tmp/phase-cap128/`; deleted before finish, verified
absent (`logs/phase-cap128-cleanup.log`), harness re-run PASS
post-cleanup. No other paths written besides this audit,
`scripts/test-cap128.py`, and `logs/phase-cap128-*.log`.
