# GCD-AUDIT — FD10 DxeCore Length assert after DXE Heap (SM-A715F, GCD lane)

Host-only static audit. No device ops. Original Mu tree and pristine
Basecore feed read-only; FD10 build tree read-only.

## Verdict

**NEGATIVE. No memmap patch justified (`patches/memmap-heap2-fix.patch`
is comment-only).** No DxeCore assert mentioning Length is reachable
with the modelled FD10 HOB set. The original suspect —
`ASSERT (Length >= MinimalMemorySizeNeeded)` — cannot fire on size
grounds. The best textual match for a paraphrased screen
"DxeCore + length" assert is `MemoryProtectionSupport.c:529`
`ASSERT ((*Length & EFI_PAGE_MASK) == 0)`, but modelled inputs there
are also page-aligned, and its deep audit belongs to the MEMPROT
sibling lane (see Lane split). Exact screen text was never provided;
only a paraphrase exists in repo docs. Photo checklist below states
exactly which values would settle it.

## Deliverables

- `acpi/GCD-AUDIT.md` (this file)
- `patches/memmap-heap2-fix.patch` — NEGATIVE, comment-only
- `scripts/test-gcd.py` — stdlib harness, PASS live; `--seed` FAILs exit 1
- `logs/phase-gcd-harness.log`, `logs/phase-gcd-seed.log`, `logs/phase-gcd-enum.log`

## Enumeration: every Length-word assert in Core/Dxe

Grep `ASSERT.*[Ll]ength` over `MdeModulePkg/Core/Dxe/**` (full output:
`logs/phase-gcd-enum.log`). Exactly 4 hits, identical pristine vs FD10
except the size-assert line number (FD10 Gcd.c carries +273 lines):

| # | Location (pristine / FD10) | Expression | Caller chain | FD10 reachability |
|---|---|---|---|---|
| 1 | `Gcd.c:2518` / `Gcd.c:2791` | `ASSERT (Length >= MinimalMemorySizeNeeded)` | `CoreInitializeMemoryServices` (DxeMain:275) | **Cannot fire modelled** — see Minimal/sim below |
| 2 | `Gcd.c:463` | `ASSERT (Length != 0)` (`CoreInsertGcdMapEntry`) | GCD map insert | **Dead** — callers guard `Length == 0` → `EFI_INVALID_PARAMETER` first; string absent from FD10 `DxeCore.efi` (count 0) |
| 3 | `Gcd.c:633` | `ASSERT (Length != 0)` (`CoreSearchGcdMapEntry`) | GCD map search | **Dead** — same guard; string absent from binary |
| 4 | `MemoryProtectionSupport.c:529` | `ASSERT ((*Length & EFI_PAGE_MASK) == 0)` | `CoreInitializeMemoryProtection` (DxeMain:475) → `InitializePageAttributesForMemoryProtectionPolicy` (`MemoryProtection.c:1135` call site) → `GetMemoryMapWithPopulatedAccessAttributes` (:1700) → `FillInMemoryMap` (:1320/:1473) → `GetOverlappingMemorySpaceRegion` (:650/:685/:721) | **Not reachable modelled** — all modelled GCD/EFI boundaries page-aligned (harness §E). Deep-dive: MEMPROT lane |

Binary corroboration (FD10 `DxeCore.efi`, live-read by harness):
`(*Length & 0xFFF) == 0` count 1, `Length >= MinimalMemorySizeNeeded`
count 1, `Length != 0` count 0. So the on-screen assert, if it truly
mentions "Length", is #1 or #4. #2/#3 cannot be the screen text.

### Non-"Length"-word page asserts (for completeness)

`MemoryProtectionSupport.c:528` (PhysicalStart pair of #4),
`MemoryProtection.c:969` / `MemoryProtectionSupport.c:1732`
(StackBase), `Mem/Page.c:179/:662` (`CoreAddRange` Start),
`Mem/Page.c:2170-2171/:2212-2213/:2245-2246` (merge-entry BaseAddress
and `EndAddress-BaseAddress+1` length). All take GCD/EFI boundaries as
inputs; harness models 139 FD10 boundaries, all `% 0x1000 == 0`, so
none is reachable modelled either. They do not match a "length" screen
paraphrase except the Page.c merge length form, which is downstream
of the same aligned GCD map.

### Adjacent modules (wrong-module check)

Searched `CpuDxe`, `ConSplitterDxe`, `SecurityStubDxe`, `RuntimeDxe`:
zero Length-word asserts except `CpuDxe/AArch64/Mmu.c:544`
`ASSERT ((BaseAddress != NULL) && (RegionLength != NULL) && ...)` —
a pointer-null check, not a length value, and its message would not
read as a length failure. No adjacent-module candidate explains the
report better than #4.

## MinimalMemorySizeNeeded = 0x1D2000 exact (BINSIZE lane, re-verified)

- `MINIMUM_INITIAL_MEMORY_SIZE 0x10000` (Gcd.c).
- `CalculateTotalMemoryBinSizeNeeded(NULL, gMemoryTypeInformation)`
  (MemoryBin.c) = RtData 300p + RtCode 150p = 450p × 0x1000 = `0x1C2000`.
  Other three HOB types: 0 pages. PCDs read live from
  `SiliciumPkg.dsc.inc` by harness.
- Runtime granularity = `0x1000`, not 64K: FD10 defines
  `__DEPRECATED_AARCH64_4K_RUNTIME_GRANULARITY` (SiliciumPkg.dsc.inc:14),
  so `ProcessorBind.h` selects 4K and no align-up inflates the bins.
- Total: `0x10000 + 0x1C2000 = 0x1D2000`. (Superseded SECPHIT modelling
  used conservative `0x1E0000`; verdict unchanged either way.)
- FD10 `BuildMemoryTypeInformationHob` (Hob.c) emits only the two
  runtime PCDs + `EfiMaxMemoryType` terminator; CleanAndError fallback
  would give `0x10000`, smaller still.

## GCD candidate simulation (harness `scripts/test-gcd.py`)

SEC builds PHIT with `EfiMemoryTop = EfiFreeMemoryTop = 0x9BC00000`
(named DXE Heap `0x9A917000+0x12E9000` top), free bottom grows up with
the HOB list; PrePi allocates top-down inside the segment: FVMAIN dst
`EFI_SIZE_TO_PAGES(0x8AC000+4)+1` pages = `0x8AE000` (FwVol.c:454/:463),
LZMA scratch `0x10000` (:446), DxeCore image `SizeOfImage 0x94000`
(measured in FD10 `DxeCore.efi`; PrePiLib.c:81), MMU tables 47 pages
top-down + 47 alloc HOBs low-end (MMUALLOC lane: `0x2F8D0`).

FD10 modelled (harness output):

```
1a EfiMemoryTop..ResourceTop      = 0        (tops coincide)
1b PHIT free (no FindLargest)     = 0x966000
1c ResourceStart..HobStart        = 0        (HobStart == segment base)
final Length = 0x966000, Minimal = 0x1D2000, margin = 0x794000
```

Cross-checks: SECPHIT file-pages model (DxeCore `0x35000`) gives
1b ≈ `0x9C5000`; BINSIZE lane available = `0x9C5730`. All models clear
Minimal by ≥ `0x794000`. Pristine segment (`0x97700000+0x4500000`,
41 MMU pages): 1b = `0x3B83000`, margin `0x39B1000`.

Logic proof independent of modelling constants: a device
`Length < Minimal` failure at #1 implies `Found == TRUE` (else
`ASSERT(Found)` fires first), 1a = 0 (tops coincide by construction),
so 1b itself was < Minimal on device — i.e. the PHIT free range would
have had to shrink by > `0x794000` beyond every modelled consumer.
Fallback candidates self-cancel: SEC `AddHob` emits a whole-descriptor
allocation HOB for every SYS_MEM descriptor, so `FindLargestFreeRegion`
over each fallback candidate returns 0.

Seed control: `--seed` shrinks the FD10 segment by `0x900000` in-sim;
1b drops below Minimal, harness FAILs exit 1 (`logs/phase-gcd-seed.log`).
The sim can fail — it just does not fail unseeded.

## Lane split (MEMPROT sibling)

MEMPROT lane owns the deep audit of `MemoryProtectionSupport.c:529`.
This lane traces only the shallow caller chain (table above) and the
FD10 alignment truth: all 89 descriptors page-aligned (base and size,
none zero/sub-page — HOBZERO lane), SEC HOB list low-end and top-down
allocations page-multiple, PHIT tops page-aligned (`0x9BC00000`).
Therefore the `*Length` values reaching :529 via
`GetOverlappingMemorySpaceRegion` (GCD descriptor boundaries and
address-space ends `0` / `2^40`) are page-aligned modelled. If device
evidence ever shows :529 firing, the unaligned boundary must come
from a source outside the FD10 descriptor table — that hunt is
MEMPROT's, and any fix belongs to its patch, not heap2.

## Screen-text uncertainty / photo checklist

Repo contains no captured device DEBUG values (DEBUGCAP lane:
framebuffer 90×100, no scrollback). User report is paraphrase only:
"DxeCore assert mentioning Length after DXE Heap line". Ranked matches:

1. `(*Length & 0xFFF) == 0` — MemoryProtectionSupport.c:529 (FD10
   binary form). Screen would show file:line + that expression.
2. `Length >= MinimalMemorySizeNeeded` — Gcd.c:2791 (FD10). Preceded
   on screen by DEBUG_INFO lines printing BaseAddress/Length/
   MinimalMemorySizeNeeded (Gcd.c:2785-2786). **If those values are
   ever photographed, they settle everything:** modelled expectation
   Length ≈ `0x966000`–`0x9C5730` vs Minimal `0x1D2000`. A photographed
   Length < `0x1D2000` would falsify this audit's model and point at
   an unmodelled SEC-side consumer; a photographed page-misaligned
   Length points at :529/MEMPROT.
3. `Length != 0` — ruled out: absent from FD10 binary.

Needed from device (no device ops performed by this lane): one photo
(or serial capture) of the assert line with file:line, plus the
preceding ~5 DEBUG lines. Without it, "wrong assert assumed" remains
the live explanation, with :529 the prime candidate by elimination.

## Harness

`scripts/test-gcd.py`: Python stdlib only, writes nothing, exit 0/1.
Live-parses Gcd.c / MemoryProtectionSupport.c / Page.c / MemoryBin.c /
SiliciumPkg.dsc.inc and descriptor lists from `scripts/test-secphit.py`
(ast literal) when present (FD10 tree → pristine Mu tree → Basecore
feed); otherwise embedded FALLBACK constants, labelled in output.
Checks: assert inventory + guards, Minimal exact, descriptor alignment
+ counts (89 descs, 87 resource / 19 alloc HOBs), candidate sim
FD10+pristine, boundary alignment, binary string counts, seed shrink.
Post-cleanup PASS with fallback stated is recorded in
`logs/phase-gcd-harness.log` (regenerated after scratch deletion).

## Patch decision

No new root cause proven by simulation/parse → NEGATIVE.
`patches/memmap-heap2-fix.patch` is comment-only, stacks after
`memmap-heap-fix.patch` on the FD9 order
(fwregions→reserved→reserved2→modem→heap-fix→heap2-note), and warns
against resizing DXE Heap on this evidence. Revisit only with photo
values from the checklist above.
