# BOOTLANE1 audit — early-boot chain SEC→PEI→DXE for FD17 (hakios base + deltas)

Lane BOOTLANE1 (BOOT, LIGHT host-only). Python stdlib only, `nice -n 10`.
No builds, no device/flash, no QEMU/network. Scratch only
`tmp/phase-bootlane/` (seed copy there in `--seed` run, removed; dir
verified absent at end). Logs `logs/phase-bootlane1-*.log`.
Deliverables: this audit, `scripts/test-bootlane1.py`,
`logs/phase-bootlane1-*.log`. Live trees read-only (sha spot in harness).

**VERDICT: `BOOTLANE-CHAIN-NAMED`** — full chain reconstructed in one
place (§1–§6), FD2-vs-FD17 hang discriminators named (§7). Headlines
re-read live this lane MATCH priors (no drift): `ModuleEntryPoint.S`
`_ModuleEntryPoint`:15 → `bl PlatformAssemblyInitialize`:23 →
`MainEntryPoint`:42/stack `mov sp`:51 → `SecEntry` `ldr`:63/`blr`:70;
`SecMain` order `PlatformInitialize`:100 → `SerialPortInitialize`:104 →
`PrintFirmwareVersion`:110 → `InitializeMemory`:118; memmap source
**71** entries, `ARRAY_SIZE` count, FD17 **89**; timer assert chain to
`TimerFreq != 0` (`ArmArchTimerLib.c:34`); winload errata call present
but **macro=0 compiled-out** on a71 chain; QTIMER write offset live
`0x10000` (not `0x100000`, §6 conflict box). FD17 = hakios-devices
`85f10e23b8185adf854df78f63a721a0012b6240` + canonical FD16 deltas
(18 APPLIES rows, FD17HAKIOS1-AUDIT.md), **without** D1–D5
(PATCHMANIFEST1-AUDIT.md: `in-FD17=2` of the 8 examined —
reserved2, memmap-heap-fix; D1/D2/D3/D4/D5/gpu-v2 `missing=6`).

Live files (sha256 spot, harness-pinned):

| File | Path under `/home/signalss/a71/uefi` | Lines | sha256 prefix |
|---|---|---:|---|
| ModuleEntryPoint.S | `Silicon/Silicium/SiliciumPkg/Sec/AArch64/ModuleEntryPoint.S` | 73 | `1cb5a130…e39` |
| Sec.c | `Silicon/Silicium/SiliciumPkg/Sec/Sec.c` | 184 | `9977edb1…8754` |
| MemoryMapLib.c (pristine source) | `Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` | 123 | `3f4872e5…de99` |
| MemoryInitPei.c | `Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c` | 158 | `dced274a…edb` |
| PlatformSec.c / PlatformRegisters.h | `Silicon/Qualcomm/RennellPkg/Library/PlatformSecLib/` | 40 / 14 | `43525fec…3139` / `fb695293…6386` |
| PlatformHelper.S (pristine live tree) | `Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S` | 10 | `a550e226…db8` |
| KernelErrataPatcherLib.c | `Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/` | 199 | `d493a1a3…841` |
| ErrataPatchesLib.c (Qcom, a71 link) | `Silicon/Qualcomm/QcomPkg/Library/ErrataPatchesLib/` | 63 | `93abd8ce…37a` |
| ArmArchTimerLib.c | `Mu_Basecore/ArmPkg/Library/ArmArchTimerLib/` | 248 | `0a5305fb…035` |

FD17 specimen note (EL3TARGET1-AUDIT.md): hakios FD17-rev uefi sibling
(`0ae47b9e…`) `ModuleEntryPoint.S` lines are shifted vs live Moorea
specimen (`bl PlatformAssemblyInitialize`:17 vs :23, `ldr x0,SecEntry`:54
vs `ldr x1`:63, `blr x0`:60 vs `blr x1`:70) — **order unchanged**,
register/line shift only. Tables below use live line numbers;
FD17-rev numbers quoted where they differ.

## §1 SEC entry → SecMain → heap locate

### 1a `_ModuleEntryPoint` → `PlatformAssemblyInitialize` → `MainEntryPoint` → `SecEntry`

Source: MODENTRY1-AUDIT.md / MAINENTRY1-AUDIT.md / PLATASM1-AUDIT.md
(live quoted there; re-verified headlines this lane).

| Step | File:line (live) | Verbatim token |
|---|---|---|
| `_ModuleEntryPoint` entry | `ModuleEntryPoint.S:15` | `ASM_FUNC (_ModuleEntryPoint)` |
| save prev-stage x0 (only pre-`bl` setup) | `:20` | `mov   x19, x0` |
| **platform asm init (el3-cnt write site in FD17)** | `:23` (FD17-rev `:17`) | `bl    ASM_PFX (PlatformAssemblyInitialize)` |
| SPAN off | `:26-:29` | `EL1_OR_EL2 (x0)` / `mrs x0, sctlr_el1` / `msr sctlr_el1, x0` |
| VFP on | `:33` | `bl    ASM_PFX (ArmEnableVFP)` |
| EL1 path | `:37-:38` | `1:bl ASM_PFX (SetupExceptionLevel1)` → `b ASM_PFX (MainEntryPoint)` |
| EL2 path | `:39-:40` | `2:bl ASM_PFX (SetupExceptionLevel2)` → `b ASM_PFX (MainEntryPoint)` |
| `MainEntryPoint` label | `:42` | `ASM_PFX (MainEntryPoint):` |
| stack base/size | `:44-:45` | `MOV64 (x0, FixedPcdGet64 (PcdCPUCoresStackBase))` / `MOV32 (x1, FixedPcdGet32 (PcdCPUCorePrimaryStackSize))` |
| stack end | `:48` | `add   x2, x0, x1` |
| **stack pointer set** | `:51` | `mov   sp, x2` |
| clear stack | `:54-:57` | `mov x3, xzr` / `0:stp x3, x3, [x0], #16` / `cmp x0, x2` / `b.lt 0b` |
| `SecEntry` address load | `:63` (FD17-rev `:54`, `x0`) | `ldr   x1, =ASM_PFX (SecEntry)` |
| restore entry arg | `:64` | `mov   x0, x19` |
| **transfer to SecEntry** | `:70` (FD17-rev `:60`, `blr x0`) | `blr   x1` |
| spin if returned | `:73` | `b     .` |

Pre-first-`bl` (`:15-:22`): only `mov x19, x0` — no EL/stack setup
before `PlatformAssemblyInitialize` (MODENTRY1 census: `CurrentEL`/
`mrs`/`msr`/`EL1_OR_EL2`/`mov sp` ×0 before `:23`). So in FD17 the
el3-cnt patch inside `PlatformAssemblyInitialize` (§4) runs
**before any stack/timer use in SEC**.

`SecEntry` body (live `Sec.c:159-184`, quoted this lane):
`ArmDisableDataCache ();` :164 → `ArmInvalidateInstructionCache ();`
:167 → `ArmEnableInstructionCache ();` :170 → invalidate stack/FD
cache ranges :173-174 → `ASSERT (SecVectorTable …)` :177 →
`ArmWriteVBar ((UINTN)SecVectorTable);` :180 →
`SecMain (EntryArg);` :183.

### 1b `SecMain` body order + FB/heap locate (SECFB1/SECMEM1/HOBCHAIN1)

Definition order ≠ execution order. Execution inside `SecMain`
(`Sec.c:93-156`, live):

| # | Step | Sec.c line | Note |
|---|---|---|---|
| 0 | `SecMain (EntryArg)` def | `:93` | called from `SecEntry`:183 |
| 1 | `PlatformInitialize ();` | `:100` | first body call; Rennell impl calls `DisableWatchDogTimer` (§6) |
| 2 | `Status = SerialPortInitialize ();` | `:104` | `#ifndef MDEPKG_NDEBUG` gate :102; `EFI_ERROR` → `return;` :106 (heap never reached) |
| 3a | `PrintFirmwareVersion ();` call | `:110` | same DEBUG gate |
| 3b | ↳ `ClearFrameBuffer ();` | def `:24`, call `:43` | before any print |
| 3c | ↳ FB locate space | `:29` | `LocateMemoryRegionByName ("Display Reserved", &FrameBufferRegion);` return discarded |
| 3d | ↳ FB locate underscore | `:30` | `"Display_Reserved"` — no such descriptor, writes nothing |
| 3e | ↳ guard + clear | `:33-:34` | `if (Address != 0 && Length != 0) ZeroMem (Address, Length);` — **variables**, no `0x9C000000` literal in Sec.c (literal lives in descriptor `MemoryMapLib.c:50` `0x9C000000+0x01800000`) |
| 3f | ↳ first DEBUG newline | `:46` (again `:49`) | delay is **external**, inside this DEBUG path (§4: `FrameBufferSerialPortLib.c:108`) |
| 4 | `InitializeDebugAgent (…POSTMEM_SEC…)` | `:113` | still DEBUG-gated (`SaveAndSetDebugTimerInterrupt (TRUE);` :114) |
| 5a | `Status = InitializeMemory ();` call | `:118` | unconditional (after `#endif` :115) |
| 5b | ↳ heap locate space | `:62` | `LocateMemoryRegionByName ("DXE Heap", &UefiMemoryRegion);` return discarded |
| 5c | ↳ heap locate underscore | `:63` | `"DXE_Heap"` — no such descriptor |
| 5d | ↳ copies | `:66-:67` | `UefiMemoryBase = UefiMemoryRegion.Address;` / `UefiMemorySize = …Length;` (:58 out-struct **uninitialised**) |
| 5e | ↳ guard | `:70-:72` | `if (UefiMemoryBase == 0 && UefiMemorySize == 0)` → `DEBUG`+`EFI_NOT_FOUND` — latent D1: both-miss garbage passes `&&` (D1 fix `||`+zero-init **absent in FD17**, PATCHMANIFEST1) |
| 5f | ↳ `HobConstructor` / `PrePeiSetHobList` / `MemoryPeim` | `:76` / `:77` / `:80` | §2 chain; `BuildStackHob (PCDs)` :86 after `MemoryPeim`, PCD-only |
| 6 | `BuildCpuHob` / `SetBootMode` / `PlatformPeim` | `:124` / `:127` / `:130` | post-memory HOBs |
| 7 | `ProcessLibraryConstructorList ();` | `:136` | DXE-driver lib ctors later |
| 8 | `BuildGuidDataHob (&gSiliciumEntryArgHobGuid, …)` | `:142` | publish prev-stage x0 |
| 9 | `DecompressFirstFv ();` → `LoadDxeCoreFromFv (NULL, 0);` | `:145` / `:152` | hand-off to DxeCore (no PEIM FFS in FD2/FD17/FD16 — FD2BIN1/FD17BIN1: SEC TE → DxeCore → DXE) |

Boot-priority read: heap (step 5) is boot-blocking (error → `return`
:120, no HOBs); FB clear/print/delay (step 3) are DEBUG-only
(cosmetic + timer-reach, §4). In a release `MDEPKG_NDEBUG` build
steps 2–4 vanish; FD builds are `-b DEBUG` (FD17HAKIOS1 build line),
so step 3 executes.

`InitializeMemory` def `Sec.c:53-89` (`STATIC`:53 → `}`:89; sole call
:118 — SECMEM1). `HobConstructor` (external def `Hob.c:67-99`):
HANDOFF+END list written at heap base itself
(`EfiFreeMemoryBottom = UefiMemoryBase` at Sec.c:76 arg 3),
`return Hob` = `UefiMemoryBase`. `PrePeiSetHobList(HobList)` Sec.c:77
→ `ArmWriteTpidrurw((UINTN)HobList)` (`PrePiHobListPointer.c:43`) —
published in TPIDRURW, no memory global (HOBCHAIN1).

## §2 Memory: 71-entry source → 89 in FD17 → MMU

### 2a Pristine source table (live `MemoryMapLib.c`, 123 lines)

- Array: `gMemoryDescriptor[] = {` :18 (`STATIC EFI_MEMORY_REGION_DESCRIPTOR`:16-18),
  closing `};` :113. First entry :22 `{"SEC DEBUG/LOG", 0xA1400000, 0x00800000, …}`;
  last :108 `{"SMMU", 0x15000000, 0x000D0000, …}`.
  Tail :104 `QTIMER`, :105 `APSS_WDT_TMR1`, :106 `APSS_ACTPM_WRAP`,
  :107 `MDSS 0x0AE00000+0x00134000`, :108 `SMMU` (MEMMAPTAIL1/MEMMAPLIB1).
- **Count = 71** entries parsed over :18–:113 (MEMMAPLIB1 full table;
  harness re-counts live). Count macro, no literal `71`:
  `GetMemoryMap` def :116-123 — `*MemoryDescriptor = gMemoryDescriptor;`
  :121, `*MemoryDescriptorCount = ARRAY_SIZE (gMemoryDescriptor);` :122;
  `ARRAY_SIZE` = `sizeof(Array)/sizeof((Array)[0])` (`Base.h:1411`);
  cap `MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT 128`
  (`MemoryMapLib.h:11`), enforced only by assert `MemoryInitPei.c:50`.
- Prototype `MemoryMapLib.h:118-121`; sole scoped caller
  `MemoryInitPei.c:120` (GETMEMMAP1).

### 2b 71 → 89 delta (quoted arithmetic, not re-derived)

Per RESERVED2HUNT1-AUDIT.md / PATCHMANIFEST1-AUDIT.md / MEMMAPLIB1 §3:

```
71 + 4 + 3 + 11 = 89
  fwregions +4  (71→75)   patches/a71pkg-memmap-fwregions.patch
  reserved  +3  (75→78)   patches/a71pkg-memmap-reserved.patch
  reserved2 +11 (78→89)   patches/a71pkg-memmap-reserved2.patch
```

reserved2 +11 by split (ends unchanged): Kernel block 1 removed →
10 added (5× `DRAM Above Kernel` at
`0xA2B00000/0xA4C00000/0xB0400000/0xC0000000/0xE7800000` + 5 Reserv
`CDSP SEC`/`TIMA Region`/`RKP Region`/`Modem Shared`/`Camera Mem`)
= **+9**; Payload block 1 removed → 3 added (`DRAM Above Payload`×2 +
`SEC DEBUG RDX` Reserv) = **+2**; total **+11**. Renames/size-only
add 0: D3 renames 5 and D4 QTIMER shrink are FD18-only (§3), heap-fix
(`DXE Heap Upper`→`DXE Heap` final line
`{"DXE Heap", 0x9A917000, 0x012E9000, …}`, FD17HAKIOS1:62/FD17DESC1
idx28) adds 0. FD17 live parse this lane: count **89**, array off
`0xC070`, `DXE Heap` x1 @ `0x9A917000+0x012E9000`. `msa` step in the
canonical stack (FD17HAKIOS1 mapping) precedes fwregions and does
not change the +4/+3/+11 accounting quoted above.

### 2c `GetMemoryMap → ValidateMemoryMap → loop → ArmConfigureMmu` flow

`MemoryPeim` def `MemoryInitPei.c:102-158` (params
`UefiMemoryBase`/`UefiMemorySize` :105/:106 **dead** — x1 each, body
never uses them; consumes TPIDRURW HOB list indirectly via `AddHob`
(HOBCHAIN1/MEMPEIMHEAD1)):

| Step | Line(s) | Vars / tokens |
|---|---|---|
| decls | :108-:114 | `Status=EFI_SUCCESS`, `MemoryTable[MAX…128]={0}` :109, `MemoryDescriptor=NULL` :110, `TranslationTableBase=NULL` :111, `MemoryDescriptorCount=0` :113, `Index=0` :114 |
| entry DEBUG | :117 | `DEBUG ((EFI_D_WARN, "MMU In\r"));` — on-device milestone marker |
| get map | :120 | `GetMemoryMap (&MemoryDescriptor, &MemoryDescriptorCount);` → 71 (pristine source) / **89 (FD17 built)** |
| validate | :123 | `ValidateMemoryMap (MemoryDescriptor, MemoryDescriptorCount);` (def :41-82, §3) |
| loop | :126 | `for (UINT8 i = 0; i < MemoryDescriptorCount; i++) {` |
| add HOB | :128 | `AddHob (MemoryDescriptor[i]);` **before** cache branch |
| cache skip | :131-:132 | `if (HobOption == HobOnlyNoCacheSetting) continue;` — skips only MMU fill, not :128 |
| MMU fill | :136-:139 | `PhysicalBase`/`VirtualBase` = `.Address`, `Length`, `Attributes` = `.ArmAttributes` |
| index | :142-:143 | `Index++;` / loop `}` |
| **MMU** | **:146** | `Status = ArmConfigureMmu (MemoryTable, &TranslationTableBase, &TranslationTableSize);` error → DEBUG :148 + `return Status;` :149 |
| type-info HOB | :153-:154 | `FeaturePcdGet (PcdPrePiProduceMemoryTypeInformationHob)` → `BuildMemoryTypeInformationHob ();` |
| return | :157-:158 | `return EFI_SUCCESS;` / `}` (EOF) |

`AddHob` def :86-100: two independent `if`s (no `else`) —
`BuildResourceDescriptorHob` :93 (guard :92 `AddMem||AddDev||HobOnlyNoCacheSetting`)
and `BuildMemoryAllocationHob` :98 (guard :97 SYS_MEM/RtData) →
external `CreateHob` (`Hob.c:101-144`, `GetHobList ()` :112 →
TPIDRURW). Loop itself is `LINEAR-NO-CHECK` (no skip/merge :126-143);
only pre-loop guard is §3.

Order arithmetic: 120 < 123 < 126 < 128 < 131 < 136 < 142 < 146.

## §3 Descriptor risks: 4 overlaps + duplicate names

### 3a Four pristine overlap pairs (OVERLAP4_1-AUDIT.md, FD18 enumeration; FD17 same pairs)

| # | A (idx/name/base+size) | B | Excess A_end−B_base (FD17 / FD18) | Interval shared |
|---|---|---|---|---|
| 1 | idx56 `GPU_CC 0x05090000+0x10000` | idx57 `GPU_CPR 0x0509a000+0x4000` | `0x6000` / `0x6000` | `0x4000` |
| 2 | idx87 `MDSS 0x0ae00000+0x134000` | idx77 `DISP_CC 0x0af00000+0x20000` | `0x34000` / `0x34000` | `0x20000` |
| 3 | idx42 `IMEM Base 0x14680000+0x2b000` | idx43 `IMEM Cookie Base 0x146aa000+0x1000` | `0x1000` / `0x1000` | `0x1000` |
| 4 | idx84 `QTIMER 0x17c00000+0x110000` (FD17) / `+0x100000` (FD18) | idx85 `APSS_WDT_TMR1 0x17c10000+0x1000` | **`0x100000` / `0xf0000`** | `0x1000` (B wholly inside A) |

All 4 pairs are pristine device pairs (present orig/FD16/FD17/FD18;
FD17DESC1: `OVERLAPS-4-PRISTINE-UNCHANGED`).

**Why unreachable in `ValidateMemoryMap`** (VALIDMAP1-AUDIT.md,
live re-verified): def `MemoryInitPei.c:41-82` (`STATIC`:41),
sort :53 `PerformQuickSort (…, CompareMemoryRegions)`, assert :50
(cap 128), loop :56, `EndAddress = Address+Length` :62, **guard
:65 `if (CurrentRegion->Address < FixedPcdGet64 (PcdSystemMemoryBase)) {`
→ `continue;` :66** (skips overlap check :70 for that pair),
overlap `if (EndAddress > NextRegion->Address)` :70 → DEBUG :71 →
`IsInvalid = TRUE;` :74 → `CpuDeadLoop ();` :80. Live PCD:
`a71.dsc:68` `gArmTokenSpaceGuid.PcdSystemMemoryBase|0x80000000`.
All 8 member bases (`0x05090000`, `0x0509a000`, `0x0ae00000`,
`0x0af00000`, `0x14680000`, `0x146aa000`, `0x17c00000`, `0x17c10000`)
are `< 0x80000000` → guard always taken for these pairs →
validation-reachable pairs **0/4**; they reach `AddHob` :128 via the
loop unchecked. D4's skip-branch DEBUG (FD18-only) does not change
reachability — it only prints (§6). Static consequence only;
assuming pair current = lower member after sort :53.

### 3b Duplicate names: FD17 pre-D3 vs FD18 renamed

| | FD17 (live parse) | FD18 (FD18DESC1/CHANGEDESC1) |
|---|---|---|
| count / distinct | 89 / **84** | 89 / **89** |
| `DRAM Above Kernel` | **×5** idx3,5,8,10,12 @ `0xa2b00000/0xa4c00000/0xb0400000/0xc0000000/0xe7800000` | bare ×1 (idx3) + `… 2/3/4/5` ×1 each |
| `DRAM Above Payload` | **×2** idx14,16 @ `0xf4000000`/`0x105900000` | bare ×1 (idx14) + `… 2` ×1 (idx16) |
| D3 new names | ×0 all 5 | ×1 each (`renamed=5`, positional idx [5,8,10,12,16]) |
| other duplicates | none (82 other names ×1) | none |

D3 patch `patches/silicbug1-d3-dram-unique.patch`
(sha `8465883d…5131f`) **absent from FD17** (PATCHMANIFEST1
ABSENT-FROM-MAPPING; FD17 table byte-identical to FD16) and present
in FD18 post-reserved2. Risk read: name lookup is first-match
(`MemoryMapHelper.c` loops in order — GETMEMMAP1 §4), so a lookup of
`"DRAM Above Kernel"`/`"DRAM Above Payload"` in FD17 can only ever
return segment 1 (idx3/idx14). Early-boot name consumers actually
used are `"DXE Heap"`/`"Display Reserved"`/`"QTIMER"` — all ×1 in
both FD17 and FD18 — so duplicates are latent for SEC/PEI, live
only for a later consumer naming a >1 segment.

## §4 Timer: CNTFRQ read → assert, el3 write order

### 4a Read chain (source lines, live)

| Link | Site | Token |
|---|---|---|
| asserting getter | `ArmArchTimerLib.c:26` `GetPlatformTimerFreq (` | `UINTN TimerFreq;` :30 |
| reg read assignment | `:32` | `TimerFreq = ArmGenericTimerGetTimerFreq ();` |
| **assert** | **`:34`** | **`ASSERT (TimerFreq != 0);`** |
| return | `:36` | `return TimerFreq;` |
| internal callers | `:111` (`NanoSecondDelay`), `:247` (`GetTimeInNanoSecond`) | `MulDivWithRounding (…, GetPlatformTimerFreq (), …)`; `:222` `GetPerformanceCounterProperties` calls getter **without** assert path |
| phy getter | `ArmGenericTimerPhyCounterLib.c:58` | `ArmGenericTimerGetTimerFreq (VOID)` |
| fallback (uefi variant) | `:64-:66` | `Freq = ArmReadCntFrq (); if (!Freq) { Freq = FixedPcdGet64 (PcdTimerFreqOverwrite); }` |
| actual reg read | `AArch64ArchTimerSupport.S:47-:48` | `ASM_FUNC(ArmReadCntFrq)` / `mrs   x0, cntfrq_el0` |
| reg writer (dead) | `ArmGenericTimerPhyCounterLib.c:53` | `ArmWriteCntFrq (FreqInHz);` inside `ArmGenericTimerSetTimerFreq` — **×0 callers** in a71/Silicium trees (TIMERASSERT1) |

`TimerFreq` is a **hardware-register read**, not a PCD.
`PcdTimerFreqOverwrite` DEC default `0` (`SiliciumPkg.dec:47`),
×0 a71 overrides → fallback yields 0 on reg=0 (feed FD2 variant has
no fallback at all — plain `return ArmReadCntFrq ();`, TIMERASSERT1;
immaterial, both 0). Lib mapping: `USE_PHYSICAL_TIMER=1`
(`MooreaPkg.dsc.inc:15`) → PhyCounterLib; `TimerLib` =
ArmArchTimerLib (`SiliciumPkg.dsc.inc:151`, `Sec.inf:47`,
`FrameBufferSerialPortLib.inf:22`).

### 4b SEC/DXE reach + el3 patch presence per FD17

SEC reach (DEBUG build): `SecMain:110 PrintFirmwareVersion` →
`DEBUG("\n")` Sec.c:46 → `SerialPortWrite` (`FrameBufferSerialPortLib.c:243`)
→ `AdvanceNewLine` :101 → `MicroSecondDelay (FB_DELAY_US)` :108 →
`NanoSecondDelay` (`ArmArchTimerLib.c:111`) → getter → **assert :34**.
First DEBUG newline is the first SEC-stage timer reach
(TIMERASSERT1 Task 3; `SerialPortInitialize` is no-op-success).
DxeCore carries the same `ArmArchTimerLib.c`/`TimerFreq != 0` strings
in FD2/FD17 R01 relink (FD2BIN1 row 2) — the asserting **source site
is `:34` above** in both SEC and DXE contexts; binary string site
quoted in CNTFRQ1 (FD2 SEC TE @`0xaae8`, FD16/FD17 same offsets).

el3 patch (`patches/el3-cnt-enable.patch`, target
`MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S`):
body = EL2-only `cnthctl_el2 |= BIT0|BIT1` (distinct enable,
`CurrentEL==0x8` guard) **then** set-if-zero CNTFRQ write
`mrs x0, cntfrq_el0; cbnz x0, 2f; ldr x0, =19200000; msr cntfrq_el0, x0`.
Does **not** touch `CNTCR.EN` (patch comment: EL3-owned/XBL).

| Build | el3 patch | SEC assert strings | `19200000` LE literal in raw FD (live this lane) | `TimerFreq != 0` raw FD (live) |
|---|---|---|---|---|
| orig | NO | NO/NO | 0 | 0 |
| FD2 | NO | YES/YES | 0 | ≥1 (SEC TE plain) |
| FD16 | YES | YES/YES | 1 @FD `0x73030` (CNTFRQ1) | ≥1 |
| **FD17** | **YES** | **YES/YES** | **1 (live recount)** | **≥1 (live)** |

FD17 evidence chain (EL3TARGET1-AUDIT.md verdict
`EL3TARGET-HAKIOS-CONFIRMED`, quoted): pristine hakios-uefi sibling
blob `375012cf…` = live stub (`ASM_FUNC (PlatformAssemblyInitialize)`:8
+ `// Nothing to do Here.` + `ret`, counts cntfrq/cnthctl/19200000 ×0);
FD17 mapping row APPLIES + applied sha `2caf2056…4dbb441` (mapping2
log); CNTFRQ1 FD17 literal ×1 @`0x73030`. **Order:**
`bl PlatformAssemblyInitialize` (:23 live / :17 FD17-rev, §1a)
executes patch body **before** `SecEntry` transfer (:70/:60) <
`SecMain:110` first delay — write-before-first-delay holds in source
order. UNRESOLVED (carried): incoming `CNTFRQ_EL0` left by XBL/EL3
and correctness of `19200000` value are not provable from trees;
patch is set-if-zero so a nonzero incoming value is untouched.

## §5 Winload patch chain (one table)

Live lib `Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/`
(KEPHAND1/KEPPATCH1/ERRATAPATCH1, re-verified this lane):

| Step | Site | Token / semantics |
|---|---|---|
| hook def | `KernelErrataPatcherLib.c:62` | `KepAllocatePagesHook (` (params :63-66) |
| orig call first | `:71` | `Status = mOrigAllocatePages (Type, MemoryType, Pages, Memory);` error → return :73 |
| parse gate | `:77` | `if (!KepParseAllocatedMemory ((*Memory), Pages, MemoryType)) return EFI_SUCCESS;` |
| parse helper | `:32` def; `:43` | records range iff `MemoryType == EfiLoaderCode && LoaderCount < MAX_LOADER_RANGES` |
| **winload gate** | `:52` | `if (IsWinloadMemory (LoaderBase[i], LoaderEnd[i])) return TRUE;` (:50 loop over saved ranges) |
| one-shot restore | `:82` | `gBS->AllocatePages = mOrigAllocatePages;` (+CRC :85-86) before patching |
| unprotect | `:92` | `Status = SetWinloadProtection (FALSE);` failure → DEBUG :94 + `return EFI_SUCCESS;` :95 (patch skipped) |
| **patch call** | **`:99`** | **`ApplyPlatformErrataPatches (mWinloadBase, mWinloadEnd);`** bare `VOID` call, no status capture |
| reprotect | `:102` | `Status = SetWinloadProtection (TRUE);` failure DEBUG-only :104, still `return EFI_SUCCESS;` :107 |
| def (Qcom a71 link) | `ErrataPatchesLib.c:45` | `ApplyPlatformErrataPatches (Base, End)` body :48-53 |
| **macro gate** | `ErrataPatchesLib.c:49` (+helper `:15`) | `#if HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA == 1` → `ApplyReadActlrEl1Patch (Base, End);` :51 |
| **macro value** | `MooreaPkg.dsc.inc:20` | `HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA = 0`, ×0 override in `a71.dsc` (chain: `a71.dsc:35`→Moorea→`QcomPkg.dsc.inc:37`) |

**Answer: YES, compiled-out.** On the a71 chain the def compiles
**empty** — `:99` modifies **×0 bytes** in an a71 source build
(KEPPATCH1/ERRATAPATCH1). With macro=1 the helper would scan
`[Base,End)` :22 for `mrs x?, actlr_el1` (`0xD5381020` mask :27) and
rewrite to `mov x?, #0`. Registration is late-DXE, not SEC:
constructor `KernelErrataPatcherLibConstructor` INF:15 → ReadyToBoot
event → `gBS->AllocatePages = KepAllocatePagesHook;` :170 /
`gBS->ExitBootServices = KepExitBootServicesHook;` :171 (no
`InstallProtocol` ×0 lib-wide, KEPHAND1). `IsWinloadMemory` body
(Winload.c) not re-chased this lane.

## §6 Watchdog: QTIMER region → APSS_WDT write + 0x10000/0x100000 conflict

Consumer chain (QTIMERSEC1/WDTOFFSET1/QTIMERUSE1, live re-verified):

| Step | Site | Token |
|---|---|---|
| caller | `PlatformSec.c:30` `PlatformInitialize ()` → `:33` | `DisableWatchDogTimer ();` (called from SecMain:100, §1) |
| fn | `:14-:27` | `DisableWatchDogTimer ()` |
| name lookup | `:20` | `Status = LocateMemoryRegionByName ("QTIMER", &QTimerRegion);` (:17 local descriptor; error → return :22) |
| registry defs | `PlatformRegisters.h:7` / `:12` | `#define APSS_WDT_OFFSET 0x10000` / `#define APSS_WDT_ENABLE_OFFSET 0x8` (included `PlatformSec.c:11`) |
| **write** | **`:26`** | **`MmioWrite32 (QTimerRegion.Address + APSS_WDT_OFFSET + APSS_WDT_ENABLE_OFFSET, 0x0);`** |
| effective addr | arithmetic | `0x17C00000 + 0x10000 + 0x8 = 0x17C10008` = idx85 `APSS_WDT_TMR1` base `0x17C10000` +8 |
| descriptor | `MemoryMapLib.c:104-:105` | `QTIMER 0x17C00000+0x00110000` (pristine/FD17) / `APSS_WDT_TMR1 0x17C10000+0x00001000` |

No frame/syscnt/CNT tokens in `PlatformSec.c` — watchdog-disable
only. Bare `0x17c10008` literal sites ×0 in all scopes (WDTOFFSET1).
hakios `mpss.c:670` `apcs = {0x17c00000, 0x1000}` + doorbell `:680`
is a different token/class (APCS mailbox +0xc), not this write.

### Conflict box — `0x10000` vs `0x100000` (both claims stated)

- **Claim A — write offset = `0x10000`.** Live-supported:
  `PlatformRegisters.h:7` define `APSS_WDT_OFFSET 0x10000` (sole
  define, WDTOFFSET1 scope counts 2/2/0) **and** descriptor
  arithmetic `0x17C10000 − 0x17C00000 = 0x10000` (WDT base − QTIMER
  base, MemoryMapLib.c:104/:105). Effective write `0x17C10008`.
- **Claim B — `0x100000`.** Two distinct true uses, neither is the
  write offset: (i) QTNEIGH1 **excess**: FD17 QTIMER end − WDT base
  `0x17D10000 − 0x17C10000 = 0x100000` (FD18 `0xf0000`); interval
  shared bytes are `0x1000` (WDT wholly inside QTIMER). (ii) D4
  patch rationale (`patches/silicbug1-d4-qtimer-skipdebug.patch`
  header): QTIMER length `0x00110000 -> 0x00100000
  (= 0x17C10000-0x17C00000 from :104/:105)` — **arithmetically
  false**: that subtraction is `0x10000` (extra zero), and its
  companion “WDT end `0x17C11000` == old QTIMER end” is false
  (old end `0x17D10000`). QTIMERUSE1 GAP 1 flags exactly this ×10.
- **Resolution:** live defs support **A (`0x10000`)** for the
  `PlatformSec.c:26` write. FD17 carries pre-D4 length `0x110000`
  (D4 absent, PATCHMANIFEST1); FD18 carries `0x100000` length with
  overlap excess `0xf0000` still >0 — D4 shrinks but does **not**
  end QTIMER at WDT start. Neither consumer (write at +`0x10008`,
  mpss first page) is affected by the top-slice difference.

## §7 FD2 (SEC growth R01) vs FD17 — hang discriminators

Baseline identities (FD2BIN1-AUDIT.md / CNTFRQ1-AUDIT.md / FD17BIN1,
live recounts §4/§3): orig SEC TE 360104 B, `TimerFreq` strings 0,
desc 71; FD2 SEC TE 495272 B (`ArmArchTimerLib.c`+`TimerFreq != 0`
FD2-only), DxeCore gained descriptor copy + TimerLib (R01:
FrameBufferSerialPortLib default pulls TimerLib+MemoryMapHelperLib
into SEC/DXE), desc **71 identical** (table sha `74304252…` both);
FD17 SEC TE 499368 B, strings present + el3 literal present, desc
**89**. No PEI/PEIM FFS either side.

| # | Candidate discriminator | Evidence line(s) | On-device outcome confirming / refuting |
|---|---|---|---|
| D1 | **Timer assert exposure (top)** | FD2: assert YES, el3 NO, LE×0; FD17: assert YES, el3 YES, LE×1 (§4b live). Chain `SecMain:110→…→:108→ArmArchTimerLib.c:34` | **Confirm:** FD2 hangs/asserts at first DEBUG newline, FD17 prints version and proceeds → CNTFRQ=0 was FD2 hang, el3 set-if-zero sufficient. **Refute:** FD17 hangs at same assert point → write ineffective (EL3-owned write fault/ignored, or `19200000` wrong/clock not running: `CNTCR.EN` untouched) — both refute “FD17 timer-fixed”. |
| D2 | SEC R01 growth itself | TE 360104→495272 (FD2) / 499368 (FD17); strings FD2-only in orig diff (FD2BIN1 row 1) | **Confirm R01-as-cause:** orig reaches DXE, FD2+FD17 both hang in SEC before `MMU In`. **Refute:** orig hangs identically, or FD2 reaches DXE — growth is inert linkage. |
| D3 | **Memmap 71→89 (top)** | FD2 desc71 = orig table; FD17 desc89 distinct84 (§2b/§3b live). Consumption `MemoryInitPei.c:120/:123/:126/:146` | **Confirm FD17-specific:** FD17 hangs at/after `MMU In\r` :117 (Validate/loop/`ArmConfigureMmu:146`) while FD2 passes PEI→DxeCore. **Refute:** FD17 hangs before `MMU In` (SEC/timer), or FD2 hangs at same PEI point despite 71 — splits not cause. |
| D4 | Heap identity change | pristine `DXE Heap 0x97700000+0x04500000` (MemoryMapLib.c:48) vs FD17 `0x9A917000+0x012E9000` idx28 (heap-fix, FD17HAKIOS1:62) | **Confirm:** FD17 silent return at `SecMain:118-120` (`InitializeMemory` error, no HOBs) / no `MMU In`. **Refute:** `MMU In` prints → heap located (name ×1 both sides, locate itself cannot differ). |
| D5 | **DxeCore R01 relink (top)** | FD2BIN1 row 2: DxeCore FFS 189488→214576, gains `DXE Heap` record + `ArmArchTimerLib.c`; FD17 DxeCore `.text` identical to FD16 (FD17BIN1 row 2) | **Confirm:** orig DxeCore dispatches, FD2+FD17 hang in core/dispatcher (e.g. TimerFreq assert in DXE context). **Refute:** FD2 reaches DXE drivers (serial driver logs) — relink inert; FD17-only hang then points to D3/D4/D6, not R01. |
| D6 | **DisplayDxe DEPEX gate (top)** | FD2 DEPEX 126→162 B, +2 publisher-less GUIDs `A966CC4F…`/`47861DFF…`, PE identical → never dispatched (FD2BIN1 row 3); FD17 DEPEX 126 B orig-form 7-GUID (FD17BIN1 row 3) | **Confirm:** FD2 serial progresses past DXE with blank display; FD17 (7-GUID) dispatches DisplayDxe → display/GOP appears. **Refute:** FD17 also blank despite dispatch-list fix → hang is inside DisplayDxe/GOP init, not dispatch gate; FD2 blank+serial-progress refutes “display gate = hang”. |
| D7 | BdsDxe/HakiShim swap (R02/R03) | orig-only `HakiShim` GUID `64478724…` absent FD2; FD2 BdsDxe loses HakiShim strings, gains Qcom PBM (FD2BIN1 rows 5,8; FD2MODADD1) | **Confirm:** both FD2/FD17 hang at BDS/boot-option (post-DXE logs), orig boots via HakiShim. **Refute:** hang pre-BDS (PEI/DXE-core logs absent) — BDS swap downstream-irrelevant. |
| D8 | D1–D5 absence in FD17 | PATCHMANIFEST1: D1 heap-guard, D2 FB zero-init, D5 deadloops ABSENT-FROM-MAPPING FD17; FD18 delta = D1→D5 | **Confirm:** FD18 progresses where FD17 silently returns/spins (D1 `&&`→`\|\|` Sec.c:70, or D5 `CpuDeadLoop` makes FD17 silent hang visible in FD18). **Refute:** FD17=FD18 outcome at same milestone → D1–D5 not hang cause. |
| D9 | Duplicate names (FD17 ×5/×2) | §3b live census; first-match locate | **Confirm:** a consumer of segment ≥2 name fails FD17, FD18 (distinct89) passes. **Refute (expected for SEC/PEI):** early consumers use ×1 names only (`DXE Heap`/`Display Reserved`/`QTIMER`) — no early-boot effect. |
| D10 | QTIMER overlap/D4 | FD17 excess `0x100000`, FD18 `0xf0000`; guard unreachable 0/4 (§3a, §6) | **Confirm (unlikely):** FD18 D4 changes Validate outcome. **Refute (expected):** FD17=FD18 through `MemoryPeim` — guard :65 makes pairs unreachable regardless of D4 DEBUG/length. |

Top discriminators (boot-priority order): **D1 timer** (earliest
possible hang, binary-provable FD2≠FD17), **D3 memmap89** (only
FD17-vs-FD2 PEI-stage delta), **D5/D2 R01 relink** (common FD2+FD17
vs orig), **D6 DisplayDxe DEPEX** (FD17-favouring dispatch delta,
FD2≠FD17). Static only — no runtime claim; each row states the
milestone (`MMU In` :117, first DEBUG newline, DXE driver logs,
display) that confirms/refutes on device.

## §8 Gaps

- Incoming `CNTFRQ_EL0` from XBL/EL3 and `19200000` correctness:
  UNRESOLVED from trees (§4); FD17 applied `PlatformHelper.S` copy
  is gone (scratch deleted) — presence rests on EL3TARGET1 mapping
  evidence + CNTFRQ1/live literal recount, not a live applied file.
- `ArmConfigureMmu` body, `IsWinloadMemory` body, `LocateMemoryRegionByName`
  helper beyond call sites: not chased (call-site lines named).
- FD17-rev line numbers (:17/:54/:60) rest on EL3TARGET1 git-blob
  read; live-tree headlines (:23/:63/:70) re-verified here.
- No runtime/device proof: hang attribution is discriminator
  design (§7), not an observed hang.

## Harness

`scripts/test-bootlane1.py` (stdlib only, `nice -n 10`, ≤60 s):
live re-read asserts sha pins + headline lines/counts above
(ModuleEntryPoint order :23<…<:70, SecMain order :100<:104<:110<:118,
FB :29/:30 + heap :62/:63 + guard `&&` :70, memmap 71-count/head/tail/
`ARRAY_SIZE`:122, MemoryPeim flow :120/:123/:126/:128/:146, guard
:65 + PCD `a71.dsc:68`, timer chain :34/:111 + Phy :64 + `mrs`:48,
KEP chain :62/:77/:99 + macro=0, watchdog defines :7/:12 + write :26
+ `0x10000` arithmetic, el3 patch tokens, FD17/FD18/orig/FD2 live
img parses: desc counts 89/89/71/71, distinct 84/89, Kernel ×5/×1,
QTIMER lens `0x110000`/`0x100000`, heap idx28, overlaps=4 excesses,
raw `TimerFreq != 0` / `19200000` LE counts 0/1/1/1), prior-audit
tokens, verdict token. `--seed`: Sec.c copied to
`tmp/phase-bootlane/seed-Sec.c`, guard `&&`→`||` flip at :70, same
checks on seed copy must FAIL rc1 (seed copy + scratch dir removed
in-run). Runs:

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-bootlane1.py` | PASS rc0 | `logs/phase-bootlane1-harness.log` |
| `nice -n 10 python3 scripts/test-bootlane1.py --seed` | FAIL as required rc1 | `logs/phase-bootlane1-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-bootlane1-harness-postcleanup.log` |
| post-cleanup `--seed` | FAIL as required rc1 | `logs/phase-bootlane1-seed-postcleanup.log` |

Cleanup: `tmp/phase-bootlane/` deleted entirely, verified absent
(`logs/phase-bootlane1-cleanup.log`, written after deletion).
Deliverables ONLY: this audit, `scripts/test-bootlane1.py`,
`logs/phase-bootlane1-*.log`.

## Verdict

`BOOTLANE-CHAIN-NAMED` — SEC`_ModuleEntryPoint:15→PlatformAssemblyInitialize:23→MainEntryPoint:42/stack:51→SecEntry:63/70→SecMain (PlatformInitialize:100→SerialPort:104→Print/FB:110/:29→InitializeMemory/heap:118/:62→Hob:76→MemoryPeim:80)` →
`GetMemoryMap:120 (71 source→89 FD17)→Validate:123 (guard<0x80000000:65 unreachable 0/4)→loop:AddHob:128→ArmConfigureMmu:146` →
DXE (DxeCore, no PEIM); timer `cntfrq_el0` read (`AArch64ArchTimerSupport.S:48`→Phy:64→`ArmArchTimerLib:32/:34 ASSERT`) with FD17
el3 set-if-zero write before first delay; winload `:99` macro=0
compiled-out; watchdog write `0x17C10008` offset `0x10000` live
(§6). Gaps §8; discriminators §7.
