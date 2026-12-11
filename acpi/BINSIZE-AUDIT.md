# BINSIZE-AUDIT — exact `MinimalMemorySizeNeeded` for a71 FD10

Scope: only the Minimal number derivation. GCD full sim is a separate lane.
Host-only static audit. FD10 tree: `tmp/phase-fd10/uefi/`. Cross-checked
against snapshot Basecore `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/`
and pristine hakios tree `/home/signalss/a71/uefi/`.

## Verdict

```
CalculateTotalMemoryBinSizeNeeded(NULL, gMemoryTypeInformation)  = 0x1C2000
MinimalMemorySizeNeeded = 0x10000 + 0x1C2000                     = 0x1D2000
Available (given)     = 0x9F5000 - 0x2F8D0                       = 0x9C5730
                      (task text stated 0x9C2130; arithmetic is 0x9C5730,
                       difference 0x3600 — verdict unaffected either way)
Minimal (0x1D2000) < Available (≈0x9C5xxx) by ≈0x7F3xxx..0x7F4xxx
```

**`Gcd.c:2791` `ASSERT (Length >= MinimalMemorySizeNeeded)` cannot fire on
size grounds if the largest free region really is ≈0x9C5xxx.**
The assert suspect must be looked at elsewhere by the GCD lane (e.g. the
actual `Length` after `FindLargestFreeRegion` / page alignment / HOB layout
being much smaller than the PHIT-free-minus-MMU approximation, or a
different assert). Prior estimate ≈0x1E0000 was the 64K-granularity value;
it does **not** apply to this build (see §3).

Fallback caveat: if the MemoryTypeInformation HOB were missing/corrupt,
`PopulateMemoryTypeInformation` zeroes every bin (`MemoryBin.c:186-196`)
and Minimal would be just `0x10000`. The HOB is produced in this build
(§1), so `0x1D2000` is the effective value.

## 1. Effective `gMemoryTypeInformation` — derivation chain

There is **no** `PcdMemoryTypeInformationTable` PCD in this Basecore
(grep: 0 hits in snapshot and in FD10 tree). The table comes from the
older EmbeddedPkg per-type PCDs via a hardcoded HOB builder.

| Level | What | File:line (FD10 tree) |
|---|---|---|
| DXE default | `gMemoryTypeInformation[EfiMaxMemoryType+1]`, all `NumberOfPages = 0` | `Mu_Basecore/MdeModulePkg/Core/Dxe/Mem/Page.c:59-77` |
| HOB builder | `BuildMemoryTypeInformationHob()`: hardcoded `Info[6]` = 5 types + `EfiMaxMemoryType` terminator, pages from `PcdGet32(PcdMemoryTypeEfi*)` | `Mu_Basecore/EmbeddedPkg/Library/PrePiHobLib/Hob.c:920-941` (types/pages `:926-938`) |
| HOB emitted | `MemoryPeim()` calls builder iff `PcdPrePiProduceMemoryTypeInformationHob` | `Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c:152-155` |
| Feature flag | `gEmbeddedTokenSpaceGuid.PcdPrePiProduceMemoryTypeInformationHob\|TRUE` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:121` |
| PCD defaults (dec) | all nine `PcdMemoryTypeEfi* = 0` | `Mu_Basecore/EmbeddedPkg/EmbeddedPkg.dec:117-125` |
| PCD overrides (effective) | Silicium values below; **only source** — `a71.dsc` `[PcdsFixedAtBuild]` has no `PcdMemoryType*`, `MooreaPkg.dsc.inc`/`QcomPkg.dsc.inc` have none either | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:45-53` |
| Include chain | `a71.dsc:35 !include MooreaPkg/MooreaPkg.dsc.inc` → `MooreaPkg.dsc.inc:25 !include QcomPkg/QcomPkg.dsc.inc` → `QcomPkg.dsc.inc:10 !include SiliciumPkg/SiliciumPkg.dsc.inc` | as cited |
| Populate into DXE global | `PopulateMemoryTypeInformation()` copies HOB over `gMemoryTypeInformation`, aligning pages | `Mu_Basecore/MdeModulePkg/Core/Dxe/Mem/MemoryBin.c:123-197`, align `:156-169` |
| GCD call | `Populate…` then Minimal computation | `Mu_Basecore/MdeModulePkg/Core/Dxe/Gcd/Gcd.c:2583,2596` |
| Baked confirmation | FD10 AutoGen: `_PCD_VALUE_PcdMemoryTypeEfiRuntimeServicesData 300`, `…Code 150`, others 0 | `Build/a71Pkg/DEBUG_CLANGPDB/AARCH64/EmbeddedPkg/Library/PrePiHobLib/PrePiHobLib/DEBUG/AutoGen.h:42,49,56,63,70` |

Snapshot cross-check: snapshot `Page.c` default and `MemoryBin.c`
Populate/Calculate are identical to FD10 (`diff`: MemoryBin differs only
in ResourceDescriptor2 plumbing at `:215-258`, not in `:60-197`;
snapshot GCD lines are `2319`/`2518` vs FD10 `2596`/`2791`).

### Bin-by-bin (effective HOB, before Populate alignment)

Builder emits exactly 5 entries (`Hob.c:926-938`). Silicium also sets
`PcdMemoryTypeEfiBootServicesCode/Data`, `…EfiLoaderCode/Data`
(`SiliciumPkg.dsc.inc:50-53` = 1000/800/10/0) — **excluded**: neither
`PrePiHobLib.inf:48-52` nor `Hob.c` references them; the builder has no
slots for them. Counting them would be wrong.

| # | Type | PCD (Silicium dsc.inc) | Raw pages |
|---|---|---|---|
| 0 | `EfiACPIReclaimMemory` | `:45` | 0 |
| 1 | `EfiACPIMemoryNVS` | `:46` | 0 |
| 2 | `EfiReservedMemoryType` | `:47` | 0 |
| 3 | `EfiRuntimeServicesData` | `:48` | 300 |
| 4 | `EfiRuntimeServicesCode` | `:49` | 150 |
| 5 | `EfiMaxMemoryType` (terminator) | `Hob.c:937-938` | 0 |

## 2. `CalculateTotalMemoryBinSizeNeeded` algorithm (exact)

`Mu_Basecore/MdeModulePkg/Core/Dxe/Mem/MemoryBin.c:60-110`:

- Loop `for (Index=0; Type != EfiMaxMemoryType; Index++)` (`:79`) —
  terminator excluded, no other type filtering/sorting; zero-page bins
  contribute 0.
- Per bin: `TotalSize += EFI_PAGES_TO_SIZE(NumberOfPages)` (`:90`).
  Comment `:89`: “NumberOfPages is already aligned” — alignment happened
  in Populate, not here.
- **BinTop=NULL path (the GCD call, `Gcd.c:2596`):** `:93-95`
  `if (BinTop == NULL) continue;` — no per-bin padding is added. So with
  NULL, total = plain sum of aligned bin sizes. (Non-NULL BinTop would
  add `*BinTop & (Granularity-1)` padding per bin, `:98-100` — not used
  for Minimal.)

Alignment in Populate (`MemoryBin.c:156-169`, nonzero bins only):
`NumberOfPages = EFI_SIZE_TO_PAGES(ALIGN_VALUE(EFI_PAGES_TO_SIZE(pages), Granularity))`
with `Granularity = RUNTIME_PAGE_ALLOCATION_GRANULARITY` for
Reserved/ACPINVS/RuntimeCode/RuntimeData (`:157-162`), else
`DEFAULT_PAGE_ALLOCATION_GRANULARITY` (`:164`).

Formula:

```
MinimalMemorySizeNeeded
  = MINIMUM_INITIAL_MEMORY_SIZE                                  (Gcd.c:17, 0x10000)
  + Σ_type ALIGN_UP(raw_pages × 0x1000, granularity(type))       (Populate)
  Gcd.c:2596 (FD10) / Gcd.c:2319 (snapshot 8f10084c)
```

## 3. Granularity — the 4K trap (why 0x1E0000 is wrong here)

`Mu_Basecore/MdePkg/Include/AArch64/ProcessorBind.h:164-169`:

```c
#define DEFAULT_PAGE_ALLOCATION_GRANULARITY  (0x1000)
#ifdef __DEPRECATED_AARCH64_4K_RUNTIME_GRANULARITY
#define RUNTIME_PAGE_ALLOCATION_GRANULARITY  (0x1000)
#else
#define RUNTIME_PAGE_ALLOCATION_GRANULARITY  (0x10000)
#endif
```

Silicium defines the deprecated-4K macro for all AARCH64 compiles:
`SiliciumPkg.dsc.inc:14  *_CLANGPDB_AARCH64_CC_FLAGS = -D __DEPRECATED_AARCH64_4K_RUNTIME_GRANULARITY`.
Confirmed in the actual FD10 DXE Core build:
`Build/.../MdeModulePkg/Core/Dxe/DxeMain/GNUmakefile:135` CC_FLAGS contains
`-D __DEPRECATED_AARCH64_4K_RUNTIME_GRANULARITY`.

Hence Runtime granularity = `0x1000` = Default. Populate alignment is a
no-op for every bin. (With 64K it would round 300→304 and 150→160 pages,
giving the stale ≈0x1E0000 estimate.)

## 4. Computation

| Type | Raw pages | Granularity | Aligned pages | Bytes |
|---|---|---|---|---|
| EfiACPIReclaimMemory | 0 | 0x1000 | 0 | 0x0 |
| EfiACPIMemoryNVS | 0 | 0x1000 (runtime branch, zero stays zero) | 0 | 0x0 |
| EfiReservedMemoryType | 0 | 0x1000 | 0 | 0x0 |
| EfiRuntimeServicesData | 300 | 0x1000 | 300 | 0x12C000 |
| EfiRuntimeServicesCode | 150 | 0x1000 | 150 | 0x96000 |
| **Total bins** | **450** | | | **0x1C2000** |
| + `MINIMUM_INITIAL_MEMORY_SIZE` (`Gcd.c:17`) | | | | 0x10000 |
| **MinimalMemorySizeNeeded** | | | | **0x1D2000** |

Hypothetical 64K-runtime value (not this build): bins `0x1D0000`,
Minimal `0x1E0000`.

## 5. Pristine hakios comparison

**Identical.** Pristine `/home/signalss/a71/uefi/` SiliciumPkg.dsc.inc has
the same macro (`:14`), same PCD values (`:45-53`), same feature flag
(`:121`); diff FD10-vs-pristine Silicium is only an added `UiApp.inf`
component line. Pristine `a71.dsc` differs from FD10 only in boot-timeout /
image-load PCDs, debug lib, HakiShim, ACPI component — no
`PcdMemoryType*` anywhere. Same builder, same Populate → same
**0x1D2000**.

## 6. Comparison vs available & nuances for GCD lane

```
PHIT free (given)        0x9F5000
- MMU tables (given)      0x2F8D0
= available approx        0x9C5730   (task text: 0x9C2130; Δ0x3600, immaterial)
Minimal                   0x1D2000
Margin                    0x9C5730 - 0x1D2000 = 0x7F3730
```

Minimal ≪ available: **the `Length >= MinimalMemorySizeNeeded` assert
cannot be the size failure** if the GCD lane's actual `Length` is anywhere
near this region. GCD lane must look elsewhere. Nuances flagged (not
solved here — GCD lane owns the sim):

- `Length` at the assert (`Gcd.c:2791` FD10) is not `PHITfree − MMU`:
  it is the result of `PageAlignAddress/PageAlignLength` plus
  `FindLargestFreeRegion` over MemoryAllocation HOBs (`Gcd.c:2670-2791`
  region), possibly further reduced/searched across other Resource HOBs
  (`:2703-2771`). MMU tables may sit inside, split, or sit outside the
  candidate region — largest-free-region vs total-free matters.
- Assertion line in snapshot is `:2518`, FD10 `:2791`; both are
  `ASSERT (Length >= MinimalMemorySizeNeeded)`.
- If HOB population failed, Minimal collapses to `0x10000` (§Verdict) —
  making the assert even harder to fire; a firing assert would then
  imply `Length` near zero, i.e. region-selection failure, not bin size.

## 7. Reproduction

`scripts/test-binsize.py` (stdlib only) parses the live
`SiliciumPkg.dsc.inc` (FD10 copy → pristine → embedded snapshot),
recomputes the sum above, asserts `0x1D2000`. Seed check: flip a page
count in a scratch copy → FAIL (see logs).
