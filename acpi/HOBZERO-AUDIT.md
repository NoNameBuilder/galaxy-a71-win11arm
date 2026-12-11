# FD10 zero-length / overlap descriptor audit (SM-A715F, HOBZERO lane)

## Verdict

**Zero-length source RULED OUT in the FD10 descriptor table.**

- All 89 descriptors: size ≠ 0, size ≥ `0x1000`, size 4K-aligned, base 4K-aligned.
- AddMem overlap pairs: **none** (41 AddMem entries).
- Overflow beyond verified DRAM end: **none** (max end exactly `0x1FCB00000`).
- SEC `AddHob` has **no** zero-Length filter — a zero descriptor *would*
  emit a zero ResourceLength HOB — but FD10 contains no zero or
  sub-page descriptor for it to emit.
- Even a hypothetical zero ResourceLength HOB would not reach the GCD
  `Length != 0` asserts (`Gcd.c:463/:633`) via HOB priming: both GCD
  entry guards return `EFI_INVALID_PARAMETER` on `Length == 0` first
  (`Gcd.c:765`, `:1180`). The remaining Length candidate is the
  Minimal assert at `Gcd.c:2518`, which is the GCD lane's sim
  (MMUALLOC leaves `0x7E6120` margin after MMU tables).
- Only anomalies found: 4 pre-existing stock MMIO all-pairs overlaps,
  all below `0x80000000` (outside `ValidateMemoryMap` scope), none
  involving AddMem, none zero-length related.

Fix delivered: `patches/hobzero-note.patch` — **NEGATIVE, comment-only**
(anchored on the device tail, far from the heap segment; no descriptor
bytes changed). Applies rc=0 on the FD10 snapshot; harness PASSes on
the patched copy (`logs/phase-hobzero-patch.log`).

## Scope / methods

Host-only, no device ops, no git ops. Snapshot parsed first:
`tmp/phase-fd10/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c`
(89 descriptors; `DXE Heap` rename at `:109`). Prior audits read:
`acpi/HANG-AUDIT.md` (stage provenance, count 89), `acpi/MMUALLOC-AUDIT.md`
§2-3 (max descriptor end `0x1FCB00000`, margin `0x7E6120`),
`acpi/SECPHIT-AUDIT.md` §2 (AddHob field mapping). SEC consumer read
read-only in the Silicium copy: `MemoryInitPei.c` under
`/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/`;
HOB builders + GCD in the mu_basecore feed
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c`
(`EmbeddedPkg/Library/PrePiHobLib/Hob.c`, `MdeModulePkg/Core/Dxe/Gcd/Gcd.c`).
Full 89-entry parse: `logs/phase-hobzero-analyze.log`.
Scratch only under `tmp/phase-hobzero/` (deleted at end, verified).

Enum/macro definitions: `SiliciumPkg/Include/Library/MemoryMapLib.h:30-37`
(HobOption: NoHob/AddMem/AddDev/HobOnlyNoCacheSetting/AllocOnly/MaxMem),
`:56-62` (MEM_RES=`EFI_RESOURCE_MEMORY_RESERVED`, MMAP_IO, SYS_MEM=`EFI_RESOURCE_SYSTEM_MEMORY`),
`:71`+`:17-25` (SYS_MEM_CAP), `:81-95` (Conv=`EfiConventionalMemory`,
Reserv=`EfiReservedMemoryType`, BsData, RtData=`EfiRuntimeServicesData`, MmIO).

## 1. Descriptor anomalies (89 parsed)

Counts: AddMem 41, AddDev 46, NoHob 2, HobOnlyNoCacheSetting 0,
AllocOnly 0. ResourceType: SYS_MEM 19, MEM_RES 22, MMAP_IO 48.
MemoryType: Conv 11, Reserv 23, BsData 7, RtData 3, MmIO 45.

### Zero / sub-page / alignment — empty

| Check | Result |
|---|---|
| size == 0 | **none** |
| size < `0x1000` | **none** |
| size % `0x1000` != 0 | **none** |
| base % `0x1000` != 0 | **none** |
| minimum size | `0x1000` exactly (14 entries: CPU Vectors, Info Blk, IMEM Cookie Base, MCCC_MCCC_MSTR, SLP_CNTR, TSENS0, TSENS1, TSENS0_TM, PSHOLD, TSENS1_TM, SILVER_CLK_CTL, GOLD_CLK_CTL, L3_CLK_CTL, APSS_WDT_TMR1) |

Every descriptor therefore survives `PageAlignLength(size)` ≥ `0x1000`
(`PageAlignLength` = `AlignValue(v,12,FALSE)`, `Gcd.c:389-393`, `:347-362`;
`PageAlignLength(0)=0`, and a sub-page positive length would also floor
to 0 — neither case exists here).

### Overflow — none vs verified DRAM end

| Check | Result |
|---|---|
| max end | `0x1FCB00000` — `DRAM Above Payload` `0x105900000+0xF7200000` (`MemoryMapLib.c:69`) |
| entries beyond `0x1FCB00000` | **none** |
| entries beyond `0x100000000` (4G) | SEC DEBUG RDX (`0x100000000+0x5900000`), DRAM Above Payload above (both intentional >4G DRAM) |

Prompt-supplied "DRAM end `0x13A000000`" does **not** match the file:
the stock comment at `MemoryMapLib.c:32-35` gives 6 GiB SKU DRAM
`0xA2B00000..0x1FCB00000`, and the Payload partition comment at `:60`
ends at `0xA2B00000+0x15A000000 = 0x1FCB00000`. Taken literally,
`0x13A000000` is exceeded only by that same last entry (by
`0xC2B00000`) — but that address lies *inside* the documented DRAM
range, so it is not a verified end and not an overflow. MMUALLOC §2
independently uses max end `0x1FCB00000` (< 2^39).

### Overlaps — AddMem none; 4 stock MMIO pairs (all-pairs)

AddMem×AddMem pairs (41 choose 2, interval test): **0**.
`ValidateMemoryMap` (`MemoryInitPei.c:56-76`) sorts by base, skips
regions with `Address < PcdSystemMemoryBase` (`0x80000000`, `:65-67`),
and deadloops only on an adjacent `EndAddress > Next` at/above that
base (`:70-81`) — no such pair exists.

All-pairs overlaps (89 choose 2): exactly 4, all device-tail MMAP_IO
entries below `0x80000000`, all unchanged from pristine hakios
(identical device entries in pristine/FD10 tables):

| # | Pair (descriptor order) | Overlap |
|---|---|---|
| 1 | `IMEM Base` `0x14680000+0x2B000` (NoHob) × `IMEM Cookie Base` `0x146AA000+0x1000` (AddDev) | `0x1000` (Cookie wholly inside Base) |
| 2 | `GPU_CC` `0x5090000+0x10000` × `GPU_CPR` `0x509A000+0x4000` (both AddDev/MmIO) | `0x4000` (CPR wholly inside CC) |
| 3 | `DISP_CC` `0xAF00000+0x20000` × `MDSS` `0xAE00000+0x134000` (both AddDev/MmIO) | `0x20000` (DISP_CC wholly inside MDSS) |
| 4 | `QTIMER` `0x17C00000+0x110000` × `APSS_WDT_TMR1` `0x17C10000+0x1000` (both AddDev/MmIO) | `0x1000` (WDT wholly inside QTIMER) |

These are inherited stock register-map double-descriptions, skipped
by ValidateMemoryMap's `< 0x80000000` scope; they emit overlapping
MMIO resource HOBs, not zero-length ones. GCD-lane note only: pair 1
loses its NoHob side at HOB emission (§2), pairs 2-4 both reach GCD
as MMIO resource HOBs (`Gcd.c:2691-2694`).

## 2. SEC HOB emission rules (per descriptor class)

`MemoryPeim` (`MemoryInitPei.c:120-143`) calls `AddHob` for **every**
descriptor after Validate (which only sorts + overlap-checks, §1 — no
Length or alignment check anywhere in `:43-82`), and copies every
descriptor except `HobOnlyNoCacheSetting` into the MMU `MemoryTable`
(`:131-139`; NoHob entries are mapped too).

`AddHob` (`MemoryInitPei.c:86-100`):

```c
if (HobOption == AddMem || HobOption == AddDev || HobOption == HobOnlyNoCacheSetting) {
  BuildResourceDescriptorHob (ResourceType, ResourceAttribute, Address, Length); } // :92-93
if (ResourceType == EFI_RESOURCE_SYSTEM_MEMORY || MemoryType == EfiRuntimeServicesData) {
  BuildMemoryAllocationHob (Address, Length, MemoryType); }                        // :97-99
```

The alloc test is **outside** the HobOption test. `BuildResourceDescriptorHob`
(`PrePiHobLib/Hob.c:159-178`) copies all four fields verbatim
(`Hob->ResourceLength = NumberOfBytes`, `:177`; only guard is
`Hob == NULL` after `CreateHob`). `BuildMemoryAllocationHob`
(`Hob.c:824-851`) asserts page alignment (`:832-835`; 0 is aligned)
and copies Length verbatim (`:845`). **Zero sizes are emitted, not
filtered** — latent hazard only; FD10 has none (§1).

Emission by FD10 class (counts parsed):

| Class (HobOption / ResourceType / MemoryType) | n | Resource HOB | Alloc HOB (type) |
|---|---|---|---|
| AddMem / MEM_RES / Reserv | 22 | yes | no (neither test) |
| AddMem / SYS_MEM / Conv | 8 | yes | yes (Conv) |
| AddMem / SYS_MEM / BsData | 7 | yes | yes (BsData) |
| AddMem / SYS_MEM / Reserv (`ABOOT FV`) | 1 | yes | yes (Reserv) |
| AddMem / SYS_MEM / RtData | 3 | yes | yes (RtData; both alloc conditions true, one HOB) |
| AddDev / MMAP_IO / MmIO | 45 | yes | no |
| AddDev / MMAP_IO / Conv (`IMEM Cookie Base`) | 1 | yes | no (Conv label irrelevant to alloc test) |
| NoHob / MMAP_IO / Conv (`AOP_SS_MSG_RAM`, `IMEM Base`) | 2 | **no** | **no** (MMAP_IO, not RtData) |
| HobOnlyNoCacheSetting / AllocOnly | 0 | — | — |
| **Totals** | **89** | **87** | **19** |

So "Conv" as a MemoryType does not by itself create an allocation
HOB: the two NoHob Conv MMAP_IO regions produce no HOB at all
(MMU mapping only), and the AddDev Conv cookie produces resource-only.

## 3. Verdict on the GCD `Length != 0` path

`PageAlignLength(0) = 0` (`Gcd.c:389-393` → `AlignValue` `:347-362`),
so the prompt's mechanism is arithmetically correct *if* a zero
descriptor existed. It does not (§1: min size `0x1000`, all aligned,
so `PageAlignLength(size) ≥ 0x1000` for every entry, including via
`CoreAddMemorySpace`'s SystemMemory page length at `Gcd.c:1522-1523`).

Second barrier (worth more than the first): HOB-priming calls cannot
reach the asserts with Length 0 at all.

- Resource side: `CoreInitializeGcdServices` passes
  `ResourceHob->ResourceLength` raw to `CoreInternalAddMemorySpace`
  (`Gcd.c:2724-2729` → `:1415-1433`) → `CoreConvertSpace`, whose
  `if (Length == 0) return EFI_INVALID_PARAMETER` (`:765-768`) precedes
  `CoreSearchGcdMapEntry` (`:785`, assert `:633`) and the insert loop
  `CoreInsertGcdMapEntry` (`:961`, assert `:463`). The returned
  Status is overwritten by the next HOB / at `:2745` — a zero entry
  would be silently dropped GCD-side, not asserted.
- Alloc side: allocation-HOB priming (`:2772-2780`) goes through
  `CoreAllocateMemorySpace` → `CoreAllocateSpace`, guarded at
  `:1180-1183` before its `CoreSearchGcdMapEntry` calls (`:1217`, `:1310`).

**Ruled out twice for FD10:** (a) no zero/sub-page descriptor exists
to emit; (b) even a hypothetical zero HOB hits the `:765/:1180`
guards before `:463/:633`. A direct caller bypassing both guards
would be a GCD-internal source, not descriptor hygiene — GCD lane's
territory. The live candidate remains `Gcd.c:2518`
`Length >= MinimalMemorySizeNeeded` (SECPHIT/MMUALLOC margins say it
should not fire on modelled numbers; GCD lane sims the device values).

## 4. Conventional HOBs vs GCD TESTED / other-HOB search (table only)

Mask math: `SYS_MEM_CAP` = `SYSTEM_MEMORY_RESOURCE_ATTR_CAPABILITIES`
(`MemoryMapLib.h:17-25`, via `:71`) = PRESENT|INITIALIZED|TESTED|
UNCACHEABLE|WRITE_COMBINEABLE|WRITE_THROUGH_CACHEABLE|
WRITE_BACK_CACHEABLE|EXECUTION_PROTECTABLE|READ_PROTECTABLE|
WRITE_PROTECTABLE = `0x703C07` (bit values `PiHob.h:248-286`).
`MEMORY_ATTRIBUTE_MASK` (`Gcd.c:19-30`) keeps only PRESENT(1)|
INITIALIZED(2)|TESTED(4)|READ_PROTECTED(0x80)|WRITE_PROTECTED(0x100)|
EXECUTION_PROTECTED(0x200)|READ_ONLY_PROTECTED(0x40000)|
16/32/64_BIT_IO|PERSISTENT|SPECIAL_PURPOSE. The cacheability and
`…_PROTECTABLE` capability bits of SYS_MEM_CAP are outside the mask
(protectable `0x100000/0x200000/0x400000` ≠ protected `0x80/0x100/0x200`),
so `SYS_MEM_CAP & mask = 0x7 = TESTED_MEMORY_ATTRIBUTES`
(`Gcd.c:32-34`). **Every SYS_MEM_CAP descriptor passes the TESTED
check** (`:2342` PHIT search, `:2467` other-HOB search,
`:2664` priming classification) exactly equal, not approximately.

The other-HOB search (`Gcd.c:2428-2510`) runs only if the primary
PHIT length < Minimal (`:2428`). Per Conv-labelled descriptor
(11 total), attrs/type/top disposition there (final eligibility via
HighAddress ordering `:2488` and `FindLargestFreeRegion ≥ Minimal`
`:2495-2499` is the GCD lane's sim, not decided here):

| Descriptor | HobOption/Type/Attr | Masked TESTED? | Other-HOB search disposition |
|---|---|---|---|
| `DRAM Above Kernel` `0xA2B00000+0x1500000` (end `0xA4000000`) | AddMem/SYS_MEM/SYS_MEM_CAP | pass (=0x7) | eligible on attrs/type/top* |
| `DRAM Above Kernel` `0xA4C00000+0xB500000` (end `0xB0100000`) | AddMem/SYS_MEM/SYS_MEM_CAP | pass | eligible* |
| `DRAM Above Kernel` `0xB0400000+0x9C00000` (end `0xBA000000`) | AddMem/SYS_MEM/SYS_MEM_CAP | pass | eligible* |
| `DRAM Above Kernel` `0xC0000000+0x2000000` (end `0xC2000000`) | AddMem/SYS_MEM/SYS_MEM_CAP | pass | eligible* |
| `DRAM Above Kernel` `0xE7800000+0x8800000` (end `0xF0000000`) | AddMem/SYS_MEM/SYS_MEM_CAP | pass | eligible* |
| `DRAM Above Payload` `0xF4000000+0xC000000` (end exactly `0x100000000`) | AddMem/SYS_MEM/SYS_MEM_CAP | pass | eligible* (see top note) |
| `DRAM Above Payload` `0x105900000+0xF7200000` (end `0x1FCB00000`, above 4G) | AddMem/SYS_MEM/SYS_MEM_CAP | pass | eligible* (see top note) |
| `DXE Heap` `0x9A917000+0x12E9000` (end `0x9BC00000`) | AddMem/SYS_MEM/SYS_MEM_CAP | pass | **skipped explicitly** as `PhitResourceHob` (`:2440-2442`); it is the primary PHIT candidate (`:2370`) |
| `AOP_SS_MSG_RAM` `0xC300000+0x100000` | NoHob/MMAP_IO/INITIALIZED | n/a | **no HOB emitted** (AddHob `:92`); absent from GCD entirely |
| `IMEM Base` `0x14680000+0x2B000` | NoHob/MMAP_IO/INITIALIZED | n/a | **no HOB emitted**; absent from GCD |
| `IMEM Cookie Base` `0x146AA000+0x1000` | AddDev/MMAP_IO/INITIALIZED | fail (0x2 ≠ 0x7) | **skipped by ResourceType** ≠ SYS_MEM (`:2463`); would also fail TESTED (`:2467`) |

\* Top check (`:2481`): `ResourceTop > MAX_ALLOC_ADDRESS` skips. On
AArch64 `MAX_ALLOC_ADDRESS = 0xFFFFFFFFFFFF` (48-bit,
`AArch64/ProcessorBind.h:141`), so **no** FD10 Conv top (max
`0x1FCB00000`) is skipped — including the two at/above 4G. A 4G
assumption for MAX_ALLOC_ADDRESS would wrongly skip the last two
rows' predecessors (`0xF4000000` segment ends exactly at 4G).
For completeness: the 22 MEM_RES/SYS_MEM_CAP/Reserv descriptors
pass the masked-attr arithmetic too but are skipped in both GCD
searches by ResourceType ≠ SYS_MEM (`:2338`, `:2463`) — they are
Reservations, not Conv candidates.

## 5. Patch / harness / logs

- `patches/hobzero-note.patch` — NEGATIVE comment-only, inserted
  after the `SMMU` device-tail descriptor (`MemoryMapLib.c:169`
  context), independent of the heap segment the GCD lane may rename:
  no stacking conflict expected. `patch -p1` rc=0 in scratch over
  the FD10 snapshot; result diff-identical to the intended patched
  copy (`logs/phase-hobzero-patch.log`).
- `scripts/test-hobzero.py` — stdlib, writes nothing. Parses
  `--memmap-c`, else the FD10 snapshot, else embedded 89 (snapshot
  == embedded asserted when present). Asserts count==89, zero-size
  list == [], min size `0x1000`, base/size 4K-aligned, max end
  `0x1FCB00000`, AddMem overlaps == [], all-pairs == the 4 pairs in
  §1, HOB counts 87/19, SYS_MEM_CAP masked TESTED, and live
  SEC/GCD source tokens (FALLBACK labelled). PASS post-cleanup path:
  `logs/phase-hobzero-test.log`.
- Seeds: literal tmp copy with `DXE Heap` size zeroed
  (`--memmap-c tmp/phase-hobzero/seed/MemoryMapLib.c`) → FAIL exit 1
  (`logs/phase-hobzero-seed.log`); equivalent `--zero-size "DXE Heap"`
  → FAIL exit 1 (`logs/phase-hobzero-seed2.log`).
- Full parse: `logs/phase-hobzero-analyze.log`.
- Cleanup: `logs/phase-hobzero-cleanup.log` (scratch removed,
  harness re-run PASS after cleanup — embedded/snapshot path only).
