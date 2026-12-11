# HOBSRC-AUDIT — SEC/PEI HOB source truth, descriptors vs XBL HOBs (FD10)

Host-only static. No device ops, no git. Sources read-only:
`/home/signalss/a71/uefi` (BootShim, SiliciumPkg Sec/MemoryInitPei,
a71Pkg MemoryMapLib, QcomPkg PlatformPei, Mu_Basecore PrePiHobLib/
PrePiHobListPointerLib), FD10 snapshot
`tmp/phase-fd10/uefi/.../MemoryMapLib.c` (89 desc) preferred over live
hakios (71 desc) for descriptor numbers, `tmp/stockxbl/xbl.elf` strings
scan (method §3). Prior lanes: ASSERTSCAN, MEMPROT, GCD, SECPHIT,
HOBZERO, DEBUGCAP (cited, not recomputed). Scratch `tmp/phase-hobsrc/`
deleted at end; harness PASSes post-cleanup (§5).

## Verdict

**Descriptor-only. XBL HOBs are NOT consumed.** No code in the
BootShim→SEC→MemoryPeim path reads an incoming `EFI_HOB_LIST`, an XBL
memory table, or any XBL-passed region list. SEC builds a fresh HOB
list at the DXE Heap descriptor (`HobConstructor` + `PrePeiSetHobList`,
TPIDRURW), then `MemoryPeim` emits resource/allocation HOBs verbatim
from the static `GetMemoryMap` descriptor array. Therefore:

- MEMPROT page-aligned proof **stands**: modelled GCD inputs are
  exactly the descriptor-derived HOBs, all 4K-aligned (FD10 89/89,
  harness §5).
- Even hypothetically merged, the stock XBL text table contains **no**
  unaligned-Length entry (§3: 65 rows, 0 bad) — XBL-as-source cannot
  produce the `:529` assert either.
- Contradiction resolves as paraphrase/hang-type error, ranked §4.

## 1. SEC entry contract: BootShim → FD (`br x5`, x0 passthrough)

BootShim source: `/home/signalss/a71/uefi/BootShim/BootShim.S`
(build `Makefile:13`: `-DFD_BASE -DFD_SIZE`; fd-build scripts pass
`FD_BASE=0x9FC00000 FD_SIZE=0x300000`, `REQUIRES_KERNEL_HEADER=1`).

```
_Head: adr x1, _Payload; b _Start                       BootShim.S:5-6
_Start: mov x4,x1; ldr x5,=FD_BASE; ldr x6,=FD_SIZE     :24-26
_CopyLoop: ldp/stp … FD copied to FD_BASE                :28-32
           … payload copy to 0xF0000000 …                :40-65
_NoPayload: ldr x5,=FD_BASE; … cache clean …            :68,136-140
           br x5                                        :141
_Payload:  (FD appended at build time)                  :152
```

- **No register is set for SEC.** Shim writes only x1–x14; `x0` is
  never written (harness-asserted: no `mov/ldr/str/add/sub x0`
  destination in BootShim.S) — the incoming x0 (arm64 boot-protocol
  device-tree pointer from the bootloader/boot image; cf.
  MemoryMapLib.c:24 "passes the tree in x0") survives untouched
  through copy+clean to `br x5` (= FD_BASE = FD `_ModuleEntryPoint`).
- FD entry asm (`SiliciumPkg/Sec/AArch64/ModuleEntryPoint.S`):
  `mov x19, x0` (:20, callee-saved across PlatformAssembly/VFP),
  stack setup, then `mov x0, x19; blr x1(SecEntry)` (:63-70).
  Comment :59-62 records the old bug (x0 held SecEntry's own address
  because x1 was passed instead) — fixed to x0 passthrough.
- `SecEntry(UINT64 EntryArg)` (`Sec.c:159-183`) → `SecMain(EntryArg)`
  (:94). EntryArg is used **once**, opaquely:
  `BuildGuidDataHob(&gSiliciumEntryArgHobGuid, &EntryArg, sizeof(EntryArg))`
  (`Sec.c:142`), comment :138-141 "not dereferenced here: a junk
  argument is rejected by the consumer" (UniXNURamDiskDxe, outside
  this tree; grep of `/home/signalss/a71/uefi` finds only the GUID
  def `SiliciumPkg.dec:15`, Sec.inf consume, and this producer).
- **No `EFI_HOB_LIST` pointer in any register**: x0 = DTB/opaque arg,
  x1 = SecEntry address consumed by `blr` inside FD entry. HOB-list
  pointer storage for SEC is TPIDRURW
  (`ArmPlatformPkg/Library/PrePiHobListPointerLib/PrePiHobListPointer.c:24-46`:
  `PrePeiGetHobList = ArmReadTpidrurw()`, `PrePeiSetHobList =
  ArmWriteTpidrurw(...)`), written only by Sec.c:77 with the fresh
  constructor list. Cross-check (harness): `GetHobList` /
  `PrePeiGetHobList` tokens occur **0×** in `Sec.c` and
  `MemoryInitPei.c` — nothing reads an incoming list before the
  overwrite.

## 2. HOB construction: every producer, source class, merge rule

Classes: **(a)** `GetMemoryMap` descriptors (static
`gMemoryDescriptor[]`, `MemoryMapLib.c:16-113`, returned by
`GetMemoryMap` :115-123; name lookup = linear `AsciiStriCmp` over
same array, `MemoryMapHelper.c:18,23`), **(b)** XBL-passed list/data,
**(c)** computed constants/PCDs/allocations.

| # | HOB(s) | Producer (file:line) | Fed by | Value |
|---|---|---|---|---|
| 1 | PHIT (HANDOFF) | `Sec.c:76` `HobConstructor(base,size,base,base+size)`; fields `Hob.c:92-96` (Mu_Basecore `EmbeddedPkg/Library/PrePiHobLib/Hob.c`) | (a) `LocateMemoryRegionByName("DXE Heap"/"DXE_Heap")` `Sec.c:62-67` → `UefiMemoryRegion.Address/Length` | FD10: `EfiMemoryBottom=0x9A917000`, `EfiMemoryTop=EfiFreeMemoryTop=0x9BC00000`, `EfiFreeMemoryBottom=base+56` (SECPHIT §1/§3) |
| 2 | ResourceDescriptor ×87 (FD10) | `MemoryInitPei.c:92-93` (`AddHob`, called :128 for every descriptor after `GetMemoryMap` :120 + `ValidateMemoryMap` sort :123) → `Hob.c:175-178` verbatim copy | **(a)** `MemoryRegion.ResourceType/ResourceAttribute/Address/Length` | all-aligned pass-through (HOBZERO §2) |
| 3 | MemoryAllocation ×19 (FD10) | `MemoryInitPei.c:97-99` (SYS_MEM type or RtData) → `BuildMemoryAllocationHob` (asserts page-align, copies verbatim) | **(a)** same descriptor fields | DXE Heap itself is the sole alloc HOB intersecting PHIT segment (SECPHIT §4a) |
| 4 | MemoryTypeInformation | `MemoryInitPei.c:153-155` (`BuildMemoryTypeInformationHob`, FeaturePcd-gated) | (c) PCD runtime page counts (300/150 → Minimal 0x1D2000, GCD-AUDIT) | GUID data, no Length-to-GCD |
| 5 | Stack | `Sec.c:86` `BuildStackHob(PcdCPUCoresStackBase,PcdCPUCorePrimaryStackSize)` (a71.dsc:73-74 `0x9FF90000+0x40000`) | (c) PCD constants (descriptor-duplicated, outside PHIT) | 48 B |
| 6 | CPU | `Sec.c:124` `BuildCpuHob(ArmGetPhysicalAddressBits(),PcdPrePiCpuIoSize)` | (c) | drives GCD address-space size `1<<bits` (MEMPROT §3) |
| 7 | FV | `PlatformPei.c:133` `BuildFvHob(PcdFvBaseAddress,PcdFvSize)` | (c) PCD constants | |
| 8 | Guid: EntryArg | `Sec.c:142` | **(b)-adjacent**: x0 passthrough (§1), opaque 8 B data, never dereferenced in SEC | not a memory HOB; cannot feed GCD |
| 9 | Guid: InfoBlk / Shim / Prodmode | `PlatformPei.c:93,97,100` (`BuildXblHobs`) | (a) Info Blk descriptor addr via `LocateMemoryRegionByName` (:85-93); (c) `&ShLibraryLoader`, `FALSE` | data HOBs only |
| 10 | Guid: Scheduler / DTB-ext / FVList | `PlatformPei.c:105,114,120`, gated on `GetXblHobAddresses` (:136) | (b)-adjacent **code scan, not HOB list**: `XblProtocols.c:106-143` scans the "FD Reserved" **descriptor region** for stock-FD `BuildGuidDataHob` call sites and extracts protocol addresses by ADRP/ADD decode. On a71 tables (live 71 & FD10 89) there is **no "FD Reserved" descriptor** (harness-asserted) ⇒ early return :117-119 ⇒ Scheduler/DTB GUID HOBs not even built | conditional data HOBs only; no resource/alloc HOBs |
| 11 | FV / FV2 / FV3 (FVMAIN) | `FwVol.c` via `DecompressFirstFv` (`Sec.c:145`) | (c) FV headers + allocation sizes | SECPHIT §4b |
| 12 | Module (DxeCore image) | `PrePiLib.c:149` via `LoadDxeCoreFromFv(NULL,0)` (`Sec.c:152`) | (c) image size from PE/FV | |
| 13 | Top-down alloc HOBs (FVMAIN dst, LZMA scratch, DxeCore image, MMU tables) + low-end pool HOBs | `PrePiMemoryAllocationLib` (`InternalAllocatePages`/`AllocatePool`) | (c) sizes inside PHIT segment (SECPHIT §4c) | page-multiples by construction |

**Merge/override rules** (quote): there is no merge. (i)
`HobConstructor` fabricates the list from scratch at the DXE Heap
base and `Sec.c:77 PrePeiSetHobList(HobList)` overwrites TPIDRURW —
any incoming pointer/value is discarded un-read. (ii) `CreateHob`
(`Hob.c:112-143`) only appends at `EfiEndOfHobList`, 8-aligns
lengths, refuses overflow (`FreeMemory < HobLength → NULL` :125-127);
no existing-HOB search/override exists in this path. (iii)
Descriptor side: `ValidateMemoryMap` (`MemoryInitPei.c:53` sort,
:65-67 skip `<PcdSystemMemoryBase`, :70-81 overlap→`CpuDeadLoop`)
is the only gate; `AddHob` emits per-descriptor with no dedup,
filtering, or alignment fixup (HOBZERO §2). (iv) GCD priming
consumes exactly this list (MEMPROT §3 chain) — descriptor-derived
by construction.

## 3. XBL-consumed? No — and XBL table itself has no bad entry

Method (bounded, recorded in `logs/phase-hobsrc-xblscan.log`):
stdlib `re` ASCII runs `[ -~]{4,}` over `tmp/stockxbl/xbl.elf`
(4,194,304 B), descriptor-line regex
`0x<base>, 0x<size>, "<name>", <opt>, <rtype>, <attr>, <type>, <cache>`
anchored to embedded cfg text (`#MemBase…` header @0xc2ca5,
`MaxMemoryRegions = 73` @0xc2c01). Results:

- **65 text descriptor rows** parsed; **0 unaligned** (base%0x1000
  and size%0x1000 all 0, no zero sizes, min size `0x1000`).
- Stock DXE Heap row @0xc2ed8: `0x97700000, 0x04500000, "DXE Heap",
  AddMem, SYS_MEM, SYS_MEM_CAP, Conv` — all-aligned, pristine-parity.
- Limitation stated: header declares 73 regions; 8 are not text
  rows (DDR-training-supplied regions, cf. `MaxMemoryRegions`
  strings / "RAM Entry" format) — unparsed by this bounded method,
  and in any case unread by SEC (§1-2), so they cannot reach GCD.
- Live a71Pkg `MemoryMapLib.c:3-9` itself records provenance:
  "stock XBL memory map, from the A715FXXSBDXB1 xbl.elf descriptor
  table" — i.e. the XBL table was **transcribed into the descriptor
  array at build time** (then FD-lane splits/renames applied:
  FD10 89 desc). Runtime consumption of XBL is transcription,
  not a handoff. (AGENTS rule in hakios-devices: stock XBL map is
  authoritative for the table — consistent.)

**Verdict (b): XBL HOBs NOT consumed** (no list pointer, no table
read; the two (b)-adjacent items in §2 rows 8/10 are an opaque
pointer-data GUID and a dormant code-scan that no-ops without an
"FD Reserved" descriptor). And the counterfactual also fails:
merging the 65-row XBL text table could not produce an
unaligned-Length GCD entry. MEMPROT proof stands unmodified.

## 4. Ranked hypotheses if descriptor-only (contradiction resolution)

Given ASSERTSCAN (DxeCore assert-like Length set = 10; `Length != 0`
word-count 0; FD11 adds no early DxeCore asserts), MEMPROT/GCD
(both non-boilerplate candidates modelled unreachable), and §1-3
(no unmodelled HOB source), in rank order:

1. **Assert-expression misread / misattribution of which line hung**
   (most likely). The 8 non-prime DxeCore Length strings
   (ASSERTSCAN §2) a photo-paraphrase could conflate — small FB
   text (90 cols × 100 rows, 5×16 font scale 2, DEBUGCAP §2; the
   :529 line is 70 chars, fits one row, glyphs ~10×32 px):
   `(Length & 0x1) == 0` [CheckSum.c(118) #3 — nearest visual twin
   of #1: `0x1`/`0xFFF`, `(Length`/`(*Length` one glyph apart];
   `(Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)SourceBuffer)`;
   `(Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)Buffer)`;
   `(((Length) & ((sizeof (Value)) - 1U)) == 0U)`;
   `Length <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)Buffer + 1)`;
   `Length <= (0xFFFFFFFFFFFFFFFFULL - ((UINTN)Buffer) + 1)`;
   `(Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)DestinationBuffer)`;
   `(AsciiStrnLenS (Format, (_gPcd_FixedAtBuild_PcdMaximumAsciiStringLength) + 1) <= …)`.
   All 8 are BaseLib boilerplate recopied into DxeCore
   (ASSERTSCAN §2/§5 #3: no modelled early-memory call path).
   Sub-ranking within "some assert hung": #1 `:529` (prime by
   elimination, exact paraphrase match) > #2 `Gcd.c:2791` (would
   need Length<0x1D2000, falsifying the GCD model — photo hex
   values settle it) > #3 CheckSum > boilerplate-8.
2. **Non-assert deadloop/spin misread as assert hang.** Frozen
   screen identical from outside. SEC-phase candidates printing
   no `ASSERT [DxeCore]`: `ValidateMemoryMap` overlap
   `DEBUG_ERROR … Overlap!` → `CpuDeadLoop()` (`MemoryInitPei.c:71-81`
   — precedes DxeCore; would show "Overlap!" text, not Length);
   `SecMain` error returns (`Sec.c:105-106,120-121,131-133,148-149,
   153-155`) falling into ModuleEntryPoint spin `b .` (:72-73);
   any `CpuDeadLoop()` from DEBUG paths (`DebugLib.c` deadloop bit,
   DEBUGCAP §1). No DxeCore-assert text involved.
3. **Assert in another module misattributed to DxeCore** (least
   likely). ASSERTSCAN: other 94 FD10 modules carry only the same
   BaseLib boilerplate; CpuDxe `RegionLength != NULL` optimized
   out (0 occurrences); FD11 Xhci adds 37 boilerplate + 1 post-BDS
   DEBUG print (`Xhc->CapLength != 0`), no early asserts. Only
   near-miss: SEC-module PrePi align assert
   `(((BaseAddress) & 0xFFF) == 0) && (((Length) & 0xFFF) == 0)`
   (RAW layer fd 0xb650, ASSERTSCAN §2) — contains "Length & 0xFFF"
   but module token would be `[Sec]`, fires pre-DxeCore, and its
   inputs are PrePi allocations (page-multiple, SECPHIT §4c).

Resolution: either (1) with #1/#2 — which requires only a
photograph of the assert line's file:line (MEMPROT §4/GCD
photo checklist) — or (2). No descriptor/HOB patch is justified
by any of the three.

## 5. Harness / seed / logs

- `scripts/test-hobsrc.py` — stdlib, writes nothing (seed aside).
  Live-reads (FD10 snapshot first for descriptors): BootShim.S
  (x0-write absence, `br x5`, FD_BASE copy), ModuleEntryPoint.S
  (x19 save/restore), Sec.c (lookup→constructor order, fresh
  `PrePeiSetHobList`, EntryArg GUID, no `GetHobList` read),
  MemoryInitPei.c (`GetMemoryMap`→`AddHob` order, verbatim
  Resource/Alloc consumer tokens), MemoryMapHelper.c,
  PlatformPei.c/XblProtocols.c, PrePiHobListPointer.c (TPIDRURW),
  Hob.c PHIT fields, descriptor alignment (89 FD10 / 71 live,
  DXE Heap variant row, no "FD Reserved"), XBL text table
  (65 rows / 0 bad / DXE Heap row), ASSERTSCAN 10-string set.
  Absent files → labelled FALLBACK excerpts.
- PASS post-cleanup: `logs/phase-hobsrc-test.log` (rc=0,
  regenerated after scratch deletion).
- Seed: `--seed` copies MemoryInitPei.c to
  `tmp/phase-hobsrc/seed/`, flips descriptor-consumer token
  (`MemoryRegion.Length` → `Length + 1` in Resource HOB call) →
  consumer-token assert FAILs exit 1
  (`logs/phase-hobsrc-seed.log`).
- `logs/phase-hobsrc-xblscan.log` — bounded XBL strings/descriptor
  scan (§3 method, full 65-row table).
- Cleanup: `logs/phase-hobsrc-cleanup.log` (scratch removed,
  harness re-run PASS).
