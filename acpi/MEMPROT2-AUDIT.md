# MEMPROT2-AUDIT — adversarial re-audit of `MemoryProtectionSupport.c:529` (FD10, SM-A715F SM7150)

Host-only static audit. No device ops, no git ops. Snapshot
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c` (cited as
snapshot); FD10 tree `tmp/phase-fd10/uefi/` (cited as FD10 tree).
`MemoryProtectionSupport.c` byte-identical snapshot↔FD10 (MEMPROT lane).
Proof under attack: `acpi/MEMPROT-AUDIT.md` §3 table (rows `:650`/`:685`/`:721`).

## Verdict

**GAP-FREE — MEMPROT proof holds, expanded.** No unaligned candidate
exists in FD10 inputs reaching `:529`. Every MEMPROT row re-attacked
plus 8 new sub-sources it did not model (sort-window, FV raw length,
stack/alloc HOBs, memory-bin splits, synthesized reserved entries,
APRIORI drivers, image `SplitTable`, policy-OFF records): all closed
in source (§2). One MEMPROT wording imprecision found, not a
reachability gap: GCD splits are **not** all at aligned bases — an FV
HOB can split GCD at a raw unaligned end (§2 row 8) — but that
interior split provably cannot reach `:529` operands. If a device
photo shows `:529`, live GCD/EFI state differed from snapshot code
paths modelled here; §3 lists the only three envelope breaches that
could fire it, each source-checked impossible on this path.

## 1. Attack surface (re-derived)

Callee `GetOverlappingMemorySpaceRegion` (`MemoryProtectionSupport.c:507-557`):
`ASSERT (*PhysicalStart aligned)` `:528`, `ASSERT (*Length aligned)`
`:529`, **then** `ALIGN_VALUE` rounds inputs `:530-532` and GCD
entries `:539-540` post-assert. Only caller `FillInMemoryMap`
(`:592-754`), 3 sites passing `&OverlapLength`:

| Site | `*PhysicalStart` | `*Length` (`OverlapLength=`) |
|---|---|---|
| `:649-656` leading | `&StartOfAddressSpace` (`=MemorySpaceMap[0].BaseAddress` `:640`) | `MemoryMapCurrent->PhysicalStart - StartOfAddressSpace` (`:649`) |
| `:684-691` middle | `&LastEntryEnd` | `NextEntryStart - LastEntryEnd` (`:684`) |
| `:720-727` tail | `&LastEntryEnd` | `EndOfAddressSpace - LastEntryEnd` (`:720`); `EndOfAddressSpace`=last GCD `Base+Length` (`:641-642`) |

Loop updates `:672`/`:706`/`:742` set next `*PhysicalStart` =
`aligned_endpoint − RemainingLength`, `RemainingLength` = difference
of two `ALIGN_VALUE(...,EFI_PAGE_SIZE)` values (`:530-540`, `:550`)
⇒ aligned. Only **first iteration** per loop exposes raw endpoints.
Inputs: GCD map (`CoreGetMemorySpaceMap`, STEP 2 `:1307`), EFI map
(`CoreGetMemoryMap`, STEP 1 `:1263`), envelope `[0]`/`[count-1]`.

## 2. Row-by-row attack

| # | MEMPROT row / new source | Attack | Source evidence | Verdict |
|---|---|---|---|---|
| 1 | Leading `:650`: `[0]=0` | `SortMemorySpaceMap` passed descriptor **count** where def expects **bytes** (`:634` vs `:428`,`:450` `MemoryMap+*MemoryMapSize`) ⇒ sort window = first ~count/48 entries only. If GCD array unsorted, `[0]` could be mid entry (e.g. post-FV unaligned base) ⇒ leading length unaligned | GCD list is a sorted contiguous partition by construction: initial single entry template base 0, `EndAddress=(1<<SizeOfMemorySpace)-1`, NonExistent (`Gcd.c:49-62` template, `:2624-2632`); `CoreInsertGcdMapEntry` (`Gcd.c:454-484`) keeps left piece at old base (`BottomEntry`, `InsertTailList` just before entry `:465-472`) and right pad just after (`TopEntry`, `InsertHeadList` `:474-481`); `CoreMergeGcdMapEntry` merges neighbours only (`:552-558`). Induction over every split ⇒ list ascending, `[0]` = piece covering 0, base **0** invariant (left piece never moves). Partial sort is no-op on already-sorted head. | **Closed.** MEMPROT caveat was correct; now proven, not assumed |
| 2 | Middle `:685` 1st iter: EFI endpoints | Live EFI map (MEMPROT rank-1 exposure) from AP1–AP5/DxeCore allocations outside 89-descriptor model could carry unaligned start/end | `MEMORY_MAP` entries only via `CoreAddRange` (`Page.c:169-...`, `ASSERT (Start & EFI_PAGE_MASK)==0` `:179`) fed by `CoreAddMemoryDescriptor` (`Page.c:571-594`): unaligned start **silently dropped** (`:580-582`), `End=Start+pages<<12-1` (`:589`). All splits at page boundaries. `CoreGetMemoryMap` emits `PhysicalStart=Entry->Start`, `NumberOfPages=EFI_SIZE_TO_PAGES(End-Start+1)` (`Page.c:1954-1958`) ⇒ both endpoints page-aligned by invariant, any allocation source | **Closed** |
| 3 | Middle, new: memory-bin splits in `CoreGetMemoryMap` | Bin split emits entries at `BinStart`/`BinEnd+1` (`Page.c:2035,2057-2058,2065,2087-2088,2107,2127-2128`, `EFI_SIZE_TO_PAGES` deltas). Unaligned bin ⇒ unaligned EFI endpoint ⇒ `:529` | Empty/non-special bins skipped (`Page.c:1977-1985`). Bins: `AllocateAlignedPages(...,RUNTIME_PAGE_ALLOCATION_GRANULARITY)` (`MemoryBin.c:490-493`), each bin size `ALIGN_VALUE(...,Granularity)` (`MemoryBin.c:168`), carved `Base=LastBin−pagesToSize`, `Maximum=LastBin−1` (`:528-529`) ⇒ `BinStart` and `BinEnd+1` granularity- (hence page-) aligned. PEI MTI-HOB bins (`Gcd.c:2793-2804`) ride page-allocated HOB descriptor | **Closed** (source MEMPROT did not model) |
| 4 | Middle, new: synthesized EFI entries from GCD | `CoreGetMemoryMap` synthesizes descriptors for Reserved / runtime-MMIO / Persistent / Unaccepted GCD entries (`Page.c:2162-2205`, `:2207+`, `:2240+`) using raw GCD base/length. Unaligned GCD reserved (raw resource priming) ⇒ unaligned EFI start | Guarded by own asserts `Page.c:2170-2171` (base+length) — would fire **earlier, different line**, never `:529`; FD10 resource descriptors all aligned (HOBZERO 89). FV GCD is MMIO **without** `EFI_MEMORY_RUNTIME` ⇒ not synthesized (`:2163-2164`) | **Closed** |
| 5 | Middle/leading/tail iter 2+ (`:672/:706/:742`) | `RemainingLength` from unaligned GCD interior could poison next `*PhysicalStart` (`:528` sibling) and next `*Length` | `Remaining = PhysicalEnd − MapEntryEnd`, both `ALIGN_VALUE` up (`MPS:530-532,539-540,550`) ⇒ aligned regardless of GCD entry alignment. `aligned − aligned = aligned` (§1) | **Closed**, re-verified |
| 6 | Tail `:721`: `EndOfAddressSpace = 1<<bits` | Last array element ≠ tail piece (sort quirk touches head only; count-as-bytes window ≪ total), or bits <12 ⇒ `2^bits` unaligned | Sorted partition (row 1) ⇒ last = tail NonExistent piece, `Base+Length = End+1 = 2^bits` (descriptor `Length=End−Base+1`, `PiDxeCis.h:169` struct end; emitted `CoreGetMemorySpaceMap` `Gcd.c:1767+`). `bits`=PHIT `SizeOfMemorySpace` (`Gcd.c:2618,2630`) from `BuildCpuHob(ArmGetPhysicalAddressBits(),...)` (FD10 `Sec.c:124`); PARange encodings ≥32 ⇒ `2^bits` page-aligned for every legal value. Sort window cannot reach last element (window = count bytes from head, count≥3 in FD10) | **Closed** |
| 7 | Tail 1st iter `LastEntryEnd` (`:714-715`) | Last EFI entry end unaligned | Same EFI-endpoint invariant row 2: `PhysicalStart + NumberOfPages<<12` | **Closed** |
| 8 | New: FV HOB raw length | `BuildFvHob` stores raw `FvSize=FwVolHeader.FvLength` (FD10 `FwVol.c:815,961`; `Hob.c:612-613`, no alignment assert); GCD priming `CoreAllocateMemorySpace(MMIO, FirmwareVolumeHob->Length)` raw (`Gcd.c:2813-2821`) ⇒ GCD split at possibly unaligned FV end, next GCD base unaligned. MEMPROT §3 "splits at aligned descriptor bases" is **wrong for this source** | Inert for `:529`: (a) callee `ALIGN_VALUE`s GCD start/end **post-assert** (`MPS:539-540`); (b) envelope uses only `[0]`=0 and tail end=`2^bits` (rows 1,6) — FV is interior in FD10 layout; (c) FV MMIO not synthesized to EFI map (row 4). Even worst-case unaligned `FvLength` cannot enter any `:528/:529` operand | **Closed — wording gap in MEMPROT, not reachability gap.** Concrete unaligned GCD boundary exists in principle; proven inert |
| 9 | New: stack + allocation HOBs | `BuildStackHob` base/length raw PCDs; alloc-HOB GCD priming raw base/length (`Gcd.c:2772-2780`) | `BuildStackHob` asserts `IS_ALIGNED` both (FD10 `Hob.c:781-784`); FD10 PCDs `0x9FF90000`/`0x40000` aligned (`a71.dsc:84-85`). Alloc EFI descriptor via `CoreAddMemoryDescriptor(...,RShiftU64(Length,EFI_PAGE_SHIFT))` (`Gcd.c:2785-2790`) + drop-unaligned guard (row 2); PrePi allocs are page allocations. DxeCore bin `MemoryLength` from `PageAlignLength` free region (`Gcd.c:2386-2391,2751-2759`) | **Closed** |
| 10 | Remainder / HOB-list / PHIT | `EfiFreeMemoryBottom` unaligned (+HOB headers) could leak as GCD/EFI boundary | Every use `PageAlignAddress`/`PageAlignLength` before GCD add or descriptor add (`Gcd.c:2400-2401,2408-2409,2837-2838,2898-2899`); HOB-list-covering space deferred then aligned (`:2851,2898-2906`) | **Closed**, re-verified |
| 11 | APRIORI AP1–AP5 (PcdDxe, EnvDxe, ReportStatusCodeRouter, StatusCodeHandler, RuntimeDxe; FD10 `APRIORI.inc:3-9` before CpuDxe `:10`) | Pre-CpuDxe driver GCD/EFI adds outside HOB model (EnvDxe is binary) | All core-service allocations are `AllocatePages`/pool ⇒ row-2 invariant. Any `AddMemorySpace` goes through partition insert (row 1, interior-only effect) or `CoreAddMemoryDescriptor` drop-guard (row 2). RuntimeDxe converts pointers over existing map; no raw-boundary add in snapshot source. EnvDxe binary not disassembled — bounded by same two invariants for any page-allocation behaviour | **Closed** within modelled behaviour; only EnvDxe-internal raw GCD add would reopen, no evidence |
| 12 | Task-4 nuance: image `SplitTable` + policy OFF | STEP12 image splits at unaligned image ends feed FillIn; or policy-zero makes STEP12 set RO/XP on unaligned records | Order kills it: STEP3 FillIn `:1320`, STEP10 FillIn `:1473`, **STEP12 `SplitTable` `:1513-1519` after both**; no FillIn after; helper's only caller is FillIn. Hypothetically inert anyway: records page-rounded — non-protected `ALIGN_VALUE` base/size (`MemoryProtection.c:573-574`), `SetNewRecord` `EfiSizeToPages`/`CodeSegmentBase` (`ImagePropertiesRecordLib.c:239,250,259`). Policy: HOB absent ⇒ `ZeroMem(&gDxeMps)` (`DxeMemoryProtectionHobLib.c:292-298`), path runs unconditional (MEMPROT §1 step 4); `ProtectUefiImage` early-return when `gCpu==NULL` (`MemoryProtection.c:505-507`) only *removes* pre-CpuDxe records | **Closed** |
| 13 | EFI-map sort (`SortMemoryMap :633`) | Unsorted EFI map ⇒ middle gap endpoints reversed/unaligned | Alignment needs only each endpoint aligned (row 2); gap guarded by `NextEntryStart > LastEntryEnd` (`:681`); diff of two aligned values aligned in either order | **Closed** (sort irrelevant to alignment) |
| 14 | `bits` from CPU HOB absent/zero | `SizeOfMemorySpace=0` ⇒ `1<<0` end ⇒ tail unaligned | `Sec.c:124` always `BuildCpuHob(ArmGetPhysicalAddressBits(),...)`; PHIT present in FD10 SEC emission (HOBZERO). `bits=0` not reachable on this path | **Closed** |

## 3. Verdict detail

No gap. `:529` unreachable with FD10 inputs by construction, now
with expanded source coverage rows 3, 4, 8, 9, 11, 12 added.
MEMPROT fix spec (floor envelope at `:640-642`) remains optional
defence-in-depth, not a needed fix.

Only breaches that could fire `:529` in principle — each
source-checked impossible here: (a) GCD list not a sorted partition
(broken `CoreInsertGcdMapEntry` invariant, row 1), (b) `bits < 12`
(row 6/14), (c) an EFI endpoint unaligned (rows 2–4 invariant +
drop-guard). A device photo of `:529` therefore implies live state
outside snapshot code paths (different build/HOB state), consistent
with MEMPROT §4 text-match analysis standing unchanged.

## 4. Harness / seeds / logs

- `scripts/test-memprot2.py` — stdlib only, writes nothing. Token
  asserts on live snapshot sources (embedded fallback labelled when
  a live file is absent): `:528/:529` lines, 3 gap expressions,
  3 loop updates, envelope lines, sort count-as-bytes + byte-size
  def, GCD partition-insert tokens, raw FV priming, `PageAlign`
  tokens, `CoreAddMemoryDescriptor` drop-guard, bin-granularity
  tokens, synthesized-entry asserts, HobLib zeroing, STEP3/10
  before STEP12 `SplitTable`. Alignment recompute over expanded
  table: bits ∈ {32,36,40,44,48} envelope, partition-invariant
  simulation incl. unaligned FV split (inert), sort-window size,
  bin carve, synthesized-reserved, iter-2 invariant, image-record
  rounding.
- PASS: `logs/phase-memprot2-test.log` (rc=0).
- Seed FAIL rc=1: `--unalign-boundary` twists envelope start by
  `0x800` (`logs/phase-memprot2-seed.log`).
- Policy grep evidence: `logs/phase-memprot2-policy.log`.
- Cleanup: `logs/phase-memprot2-cleanup.log` (scratch
  `tmp/phase-memprot2/` removed; harness re-run PASS post-cleanup;
  prior lanes' scratch untouched).
