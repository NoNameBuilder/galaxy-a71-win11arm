# APCENSUS-AUDIT — AP1–AP8 first-dispatch entry/assert census (FD11)

Host-only binary-string + Basecore-source audit. No device ops, no Mu
edits, no git. Scratch only `tmp/phase-apcensus/` (deleted at lane end;
harness re-PASS post-cleanup). FD11 `out/SILICIUM_UEFI-windows11.fd`
3,145,728 B, sha256 `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82`
(current build; DXEPOST-era build `5989059b…50da1` accepted by harness
for the same PE strings). Method: DXEPOST's own — outer FV → GUIDED
LZMA (`EE4E5898-3914-4259-9D6E-DC7BD79403CF`) inner FVMAIN (9,232,384 B,
97 FFS), FFS walk (GUID/type/UI/DEPEX/PE32), APRIORI RAW payload.
Basecore feed `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c`.

Prior lanes cited, not redone: DXEPOST (AP1–AP8 order, APRIORI bypass,
length-risk counts, EnvDxe/ArmCpuDxe entry table), ENVDXE (AP2 internals
— entry prints only here), CPUDXE (AP6 internals — entry print only
here), DXESEQ (GCD-pass discriminators: `MemoryBaseAddress` line = full
GCD pass), DXEASSERT (sibling, present at read; owns DxeCore — its
3 Length asserts + `ASSERT(FALSE)`/`ASSERT_EFI_ERROR` traps cited in
§4, not recounted), ASSERTSCAN (boilerplate taxonomy).

## Verdict

- **16 entry-reachable DEBUG/error literals across AP1–AP8** (AP2: 8
  error-on-fail, AP7: 7 branch-dependent, AP6: 1 conditional-dead);
  AP1/AP3/AP4/AP5/AP8 entries are silent on the success path. Every
  other module DEBUG string in these PEs fires post-entry (protocol
  callbacks / workers / IRQ handler), listed as non-entry in §1.
- **Non-boilerplate asserts concentrate in AP1 and AP7**: PcdDxe 19,
  ArmGicDxe 8, StatusCodeHandlerRuntimeDxe 1 (`CharCount > 0`, worker),
  ReportStatusCodeRouterRuntimeDxe/RuntimeDxe/MetronomeDxe 0. AP3's PE
  contains **no assert or DEBUG strings at all** (binary-verified:
  2 junk fragments only, no `ASSERT [%a]…` format) — an AP3 hang is
  screen-silent between its `Loading driver` and install lines.
- No AP1–AP8 PE contains either DxeCore Length literal
  (`Length >= MinimalMemorySizeNeeded`, `(*Length & 0xFFF) == 0`);
  length-risk per DXEPOST stands (all boilerplate except ArmCpuDxe's
  GCD DEBUG strings, CPUDXE §3).

## Identity (FD11, harness-asserted)

| AP | Module | File GUID | FFS idx | PE32 B | PE32 sha256 (prefix) | DEPEX (FD11 bytes, APRIORI-bypassed per DXEPOST) |
|---|---|---|---|---|---|---|
| 1 | PcdDxe | `80CF7257-87AB-47F9-A3FE-D50B76D89541` | 2 | 91,136 | `74e95712ff078754` | `PUSH(Pcd) END` |
| 2 | EnvDxe | `90A49AFD-422F-08AE-9611-E788D3804845` | 24 | 65,536 | `10bb9c6c30444f27` | `TRUE END` |
| 3 | ReportStatusCodeRouterRuntimeDxe | `D93CE3D8-A7EB-4730-8C8E-CC466A9ECC3C` | 10 | 61,440 | `d8e10ea7ae2f90f8` | `PUSH(Pcd) END` |
| 4 | StatusCodeHandlerRuntimeDxe | `6C2004EF-4E0E-4BE4-B14C-340EB4AA5891` | 11 | 74,752 | `864bdaa4a55a0a30` | `PUSH(RSC) PUSH(Pcd) AND END` |
| 5 | RuntimeDxe | `B601F8C4-43B7-4784-95B1-F4226CB40CEE` | 4 | 75,776 | `2f77ac15f03073a2` | `PUSH(Pcd) END` |
| 6 | ArmCpuDxe | `B8D9777E-D72A-451F-9BDB-BAFB52A68415` | 3 | 97,280 | `35685d2cc1db5e26` | `PUSH(Pcd) END` |
| 7 | ArmGicDxe | `DE371F7C-DEC4-4D21-ADF1-593ABCC15882` | 25 | 96,768 | `be014e925d43ee6a` | `PUSH(CpuArch) PUSH(Pcd) AND END` |
| 8 | MetronomeDxe | `4C6E0267-C77D-410D-8100-1495911A989D` | 17 | 72,704 | `70c35a1fe7193911` | `PUSH(Pcd) END` |

Full PE sha256 values: `logs/phase-apcensus-census.log` header per
module + harness GUID/idx/PE-size asserts. EnvDxe PE byte-identical to
vendor `.efi` (ENVDXE §2, re-verified prefix here).

## 1. Entry DEBUG prints (exact PE literals, binary-verified)

Level mask FD11 = `0x80000040` (ERROR+INFO visible, DEBUGCAP/DXESEQ).
"Entry" = printed while the entry function (incl. its mandatory
sub-inits) runs, before return. All literals below are substrings
present in the FD11 PE32 (harness `ENTRY_TOKENS`); trailing `\n` in
source is a PE byte not shown in extraction.

### AP1 PcdDxe — entry: none (0)

`PcdDxeInit` (`Pcd.c:121`): `ASSERT_PROTOCOL_ALREADY_INSTALLED`,
`BuildPcdDxeDataBase()` (`Service.c:871`, no DEBUG), installs, protocol
notify, self-PCD reads. **No DEBUG literal in entry path.**
Module literals (post-entry, `DxePcdSetSku` protocol method
`Pcd.c:282` + `Service.c:1657`):

```
DEBUG_INFO  "PcdDxe - SkuId 0x%lx is to be set.\n"                                  (Pcd.c:290)
DEBUG_INFO  "PcdDxe - SkuId is same to current system Sku.\n"                       (Pcd.c:296)
DEBUG_ERROR "PcdDxe - The SKU Id could be changed only once."                      (Pcd.c:301)
DEBUG_ERROR "PcdDxe - The SKU Id was set to 0x%lx already, it could not be set to 0x%lx any more." (Pcd.c:304)
DEBUG_INFO  "PcdDxe - SkuId is found in SkuId table.\n"                             (Pcd.c:315)
DEBUG_INFO  "PcdDxe - Set current SKU Id to 0x%lx.\n"                               (Pcd.c:319)
DEBUG_ERROR "PcdDxe - Invalid input SkuId, the default SKU Id will be still used.\n" (Pcd.c:328)
DEBUG_ERROR "%a: Failed to find PCD with GUID: %g and token number: %d\n"  (__func__, Service.c:1657; then ASSERT(FALSE) :1658)
```

### AP2 EnvDxe — entry: 0 INFO, 8 ERROR-on-fail (cited ENVDXE §1/§4)

No entry INFO literal in PE. Entry-substep failure prints (PE-verified
exact substrings; substep map in ENVDXE §1 spine):

```
"EnvDxe: ERROR, unable to allocate memory for runtime debug table"
"Error: Unable to init runtime debug table"
"Error: Unable to convert memory to runtime"
"Error: Failed DEP registration"
"Error: Unable to install RamPartition protocol"
"Error: Unable to register 32-bit mode switch protocol"
" 32-bit mode switch protocol installation failed, Status =  (0x%x)"   (leading space in PE)
"Error: Unable to install QcomEnv protocol"
```

Plus the entry deadloop assert `InfoBlkPtr != ((void *) 0)`
(`EnvDxe.c(1272)`, ENVDXE §4). All other EnvDxe strings are callbacks
(post-AP6/AP9).

### AP3 ReportStatusCodeRouterRuntimeDxe — entry: none; module: none (0)

`GenericStatusCodeRuntimeDxeEntry` (`ReportStatusCodeRouterRuntimeDxe.c:383`):
installs + `CreateEventEx`, no DEBUG. **PE-verified stronger: the PE32
contains no DEBUG/assert format strings at all** — `.rdata` is GUID
data only; the only module string is the PDB path
`…/ReportStatusCodeRouterRuntimeDxe.pdb`. Source `ASSERT_EFI_ERROR`
(:398/:408) has no string in the shipped PE.

### AP4 StatusCodeHandlerRuntimeDxe — entry: none (0); workers post-entry

Entry (`StatusCodeHandlerRuntimeDxe.c:152`): locate, dispatcher worker,
register, event — no DEBUG. Module worker literals (serial/memory
status-code report, `SerialStatusCodeWorker.c`; fire when a status code
is reported, or during entry only on the conditional replay path
`InitializationDispatcherWorker` + `FeaturePcdGet(PcdStatusCodeReplayIn)`):

```
"PROGRESS CODE: V%08x I%x"
"Undefined: C%08x:V%08x I%x"
"ERROR: C%08x:V%08x I%x"
"\n\rDXE_ASSERT!: %a (%d): %a\n\r"   (PE substring "DXE_ASSERT!: %a (%d): %a")
```

### AP5 RuntimeDxe — entry: none; module: none (0)

`RuntimeDriverInitialize` (`Runtime.c:397`): no DEBUG in entry or
module (only `ASSERT [%a] %a(%d): %a` DebugLib format in PE).

### AP6 ArmCpuDxe — entry: 1 conditional ERROR (cited CPUDXE §4)

```
DEBUG_ERROR "Failed to install Memory Attribute Protocol!\n"   (CpuDxe.c:455)
```

Fires only if the MemoryAttribute sub-install runs and fails; gate is
FALSE on FD10 (protocol not installed, CPUDXE §4 step 4) — dead on the
modelled boot. All other ArmCpuDxe DEBUG/assert strings: CPUDXE §3
(10 Length strings, GCD sync lines), not entry prints.

### AP7 ArmGicDxe — entry: 7 ERROR literals, branch-dependent

Entry `InterruptDxeInitialize` (`ArmGicDxe.c:70`) itself has no DEBUG;
its mandatory sub-inits (V2 / V3 / V5, selected by `GicV3Supported()`
ICC_SRE sysreg probe) print on failure, each followed by
`ASSERT_EFI_ERROR` except RegisterInterruptHandler (print + return):

```
"%a: Failed to map GICv2 distributor MMIO interface: %r\n"        (ArmGicV2Dxe.c:580, __func__)
"%a: Failed to map GICv2 CPU MMIO interface: %r\n"                (ArmGicV2Dxe.c:589)
"%a: Failed to map GICv3 distributor MMIO interface: %r\n"        (ArmGicV3Dxe.c:782)
"%a: Failed to map GICv3 redistributor MMIO interface at 0x%lx: %r\n" (ArmGicV3Dxe.c:78, GicGetCpuRedistributorBase)
"%a: Failed to map GICv5 configuration frame: %r\n"               (ArmGicV5Dxe.c:591)
"%a: Cpu->RegisterInterruptHandler() - %r\n"                      (ArmGicCommonDxe.c:167; common install, all branches)
"&gHardwareInterruptProtocolGuid already installed in database"   (ASSERT_PROTOCOL_ALREADY_INSTALLED, V2/V3 init head)
```

Non-entry module literals: `Spurious GIC interrupt: 0x%x`,
`Spurious invalid GIC interrupt`, `Interrupt 0x%x out of expected range`,
`Invalid interrupt trigger type: %d` (IRQ/protocol methods).

### AP8 MetronomeDxe — entry: none; module: none (0)

`MetronomeInitialize` (`Metronome.c:109`): install only, no DEBUG in
entry or module.

## 2. Non-boilerplate assert census (AP1, AP3–AP5, AP7, AP8)

Method (harness-recomputed, exact): assert-like = ASCII ≥4, no `%`,
comparison op `==|!=|>=|<=|>|<`. Excluded, counted separately:

- **junk**: binary fragments (`<null guid|string|time>`, `@9c<`,
  `` `.text.Ar<` ``, `}<,h`, `wn>Jj`, `@9 <`).
- **macro**: DebugLib expansions `!(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)`
  (= `ASSERT_EFI_ERROR(Status)`) and `((BOOLEAN)(0==1))` (= `ASSERT(FALSE)`),
  incl. the GIC literal-status variant. Entry-relevant (§4) but not
  module-specific expressions.
- **boilerplate** (ASSERTSCAN classes + linked-lib recopies): overflow
  `0xFFFFFFFFFFFFFFFFULL` forms; SafeString/PcdMaximum
  (`_gPcd_FixedAtBuild_PcdMaximum*`, `DestMax`, `CopyLen`); MemLibGuid
  align (`sizeof (*GuidPtr)`, `sizeof (Guid->Data1)`); string-pointer
  align `(UINTN)String|Source|Destination & 0x00000001`; UefiLockLib
  `Lock->Lock ==`; IoLib `(Address & 3|7) == 0`; BaseLib `StrSize(First|SecondString)`;
  LinkedList literals; lib-ctor NULL set (`gBS/gST/gRT/gImageHandle/
  mHobList/HobStart/Buffer/String/Format/Source/TimerFreq/ImageHandle`).

Counts (assertlike, junk, macro, boilerplate, **non-boilerplate**):

| AP | Module | Counts | Non-boilerplate verbatim (each ×1 in PE) |
|---|---|---|---|
| 1 | PcdDxe | 62, 6, 2, 35, **19** | see list below |
| 3 | ReportStatusCodeRouterRuntimeDxe | 2, 2, 0, 0, **0** | — (PE has no assert strings) |
| 4 | StatusCodeHandlerRuntimeDxe | 20, 5, 1, 13, **1** | `CharCount > 0` |
| 5 | RuntimeDxe | 19, 5, 2, 12, **0** | — |
| 7 | ArmGicDxe | 29, 4, 3, 14, **8** | see list below |
| 8 | MetronomeDxe | 16, 4, 1, 11, **0** | — |

AP2/AP6 assert censuses: cited (ENVDXE §2/§4 own asserts
`InfoBlkPtr != NULL`, `0x9FF8C000ULL == MemRegion.MemBase`,
`!EFI_ERROR (Status)`; CPUDXE §4 module asserts incl.
`((RegionStart | RegionEnd) & 0xFFF) == 0`) — not recounted here.

AP1 PcdDxe non-boilerplate (19, verbatim PE literals; source
`Pcd.c`/`Service.c` unless noted):

```
!(CompareGuid (Guid, &gEfiMdeModulePkgTokenSpaceGuid) && (ExTokenNumber == 196612U))
(GetSize == DxePcdGetSize (TokenNumber + 1)) || (GetSize == 0)          Service.c:417
(LocalTokenNumber & ((0x0U << 24) | (0x1U << 24) | (0x2U << 24) | (0x4U << 24) | (0x8U << 24))) == (0x0U << 24)   Service.c:1758 (folded PCD_DATUM_TYPE_ALL_SET)
DistinctTokenSpace != ((void *) 0)                                        Pcd.c:1249
FnTableEntry != ((void *) 0)                                              Service.c:570
Guid != ((void *) 0)                                                      Pcd.c:1316
MatchGuid != ((void *) 0)                                                 Service.c:1645
Name != ((void *) 0)                                                      Service.c:174
PcdDxeDb != ((void *) 0)                                                  Service.c:889 (entry: BuildPcdDxeDataBase)
PcdInfo != ((void *) 0)                                                   Service.c:292
Status == ((RETURN_STATUS)(0x8000000000000000ULL | (14)))                 Service.c:1030 (EFI_NOT_FOUND)
Status == (RETURN_STATUS)(0)                                              Service.c:1022 (EFI_SUCCESS)
TokenNumber + 1 < mPcdTotalTokenCount + 1                                 Pcd.c:494 / Service.c:415
TokenNumber > 0                                                           Service.c:400
TotalSize <= ((UINT16)0xFFFF)
mCallbackFnTable != ((void *) 0)                                          Service.c:956 (entry: BuildPcdDxeDataBase)
mDxePcdDbBinary != ((void *) 0)                                           Service.c:763 (entry path: LocateExPcdBinary)
mPcdDatabase.PeiDb != ((void *) 0)                                        Service.c:927 (entry: BuildPcdDxeDataBase)
mVpdBaseAddress != 0                                                      Service.c:439
```

Entry-path subset (fires during AP1 entry): `PcdDxeDb != NULL`,
`mCallbackFnTable != NULL`, `mDxePcdDbBinary != NULL`,
`mPcdDatabase.PeiDb != NULL`, macro `ASSERT_EFI_ERROR` ×2 (installs,
Pcd.c:149/:163), `ASSERT(FALSE)` via `((BOOLEAN)(0==1))` (DB signature/
version check `Service.c` after :763). Rest are later PCD protocol
calls.

AP7 ArmGicDxe non-boilerplate (8, verbatim; constants folded in PE):

```
!((InterruptType == (1 << 29)) && (InterruptId >= 128))                  GicV5 (SPI+128 fold)
(ArmGicV3GetControlSystemRegisterEnable () & (1 << 0)) != 0             ArmGicV3Dxe.c:792 (entry, V3 branch)
IntId < 128                                                              GicV5
IntId < mGicNumInterrupts
InterruptId < 128                                                        GicV5 (NUM_PPI fold)
InterruptType == (3 << 29) || InterruptType == (1 << 29)                 GicV5
TriggerType == EFI_HARDWARE_INTERRUPT2_TRIGGER_EDGE_RISING || TriggerType == EFI_HARDWARE_INTERRUPT2_TRIGGER_LEVEL_HIGH
Type == (1 << 29) || Type == (3 << 29)
```

Entry-path subset: the ICC_SRE assert (`ArmGicV3Dxe.c:792`, V3 branch
only) + macro asserts (`ASSERT_PROTOCOL_ALREADY_INSTALLED` literal
variant, `ASSERT_EFI_ERROR` on CpuArch locate / MMIO maps). Rest are
protocol-method asserts (Enable/Disable/Register source).

AP4: `CharCount > 0` (`SerialStatusCodeWorker.c:89`, RuntimeDxe copy —
worker, not entry; reachable at entry only via conditional replay).
AP3/AP5/AP8: none (macro asserts only, §1/§3).

## 3. Entry-time external calls (APRIORI bypass per DXEPOST §APRIORI)

DEPEX is bypassed for all 72 APRIORI drivers (DXEPOST Dispatcher.c:1438);
designed deps below still describe entry assumptions.

- **AP1 PcdDxe**: `BuildPcdDxeDataBase` (HOB/DB locate + pool alloc +
  CopyMem) → install Pcd+EfiPcd, GetPcdInfo+EfiGetPcdInfo → VariablePolicy
  notify event → self `DxePcdGet64Ex`/`PcdGet32` VPD base reads.
- **AP2 EnvDxe** (ENVDXE §1): own-GUID HOB read → `AllocatePages` runtime
  debug table → HOB walk + `gDS` descriptor/`SetMemorySpaceAttributes(RUNTIME)`
  → TimerArch/CpuArch notify registrations → RamPartition/QcomEnv/
  mode-switch installs.
- **AP3 ReportStatusCodeRouterRuntimeDxe**: install RscHandler +
  StatusCodeRuntime → `CreateEventEx(VirtualAddressChange)`.
- **AP4 StatusCodeHandlerRuntimeDxe**: `LocateProtocol(RscHandler)` (AP3
  just installed) → serial-port init + memory worker init (PCD-gated) →
  HOB replay (feature-gated) → `Register` workers on RscHandler →
  `CreateEventEx(VirtualAddressChange)`.
- **AP5 RuntimeDxe**: `HandleProtocol(LoadedImage)` → patch
  `gBS->CalculateCrc32`, `gRT->SetVirtualAddressMap/ConvertPointer` →
  install RuntimeArch.
- **AP6 ArmCpuDxe** (CPUDXE §4): exceptions/DMA init → (inert NX remap) →
  install CpuArch — **synchronously fires DxeCore MemProt notify**
  (`:529` window) → `SyncCacheConfig` GCD attribute/capability sets.
- **AP7 ArmGicDxe**: ICC_SRE sysreg probe/write → `LocateProtocol(CpuArch)`
  → `CpuArch->SetMemoryAttributes(UC|XP)` on GIC MMIO frames → distributor
  MMIO init loops → `RegisterInterruptHandler(IRQ)` → install
  HardwareInterrupt+Interrupt2 → ExitBootServices event.
- **AP8 MetronomeDxe**: install MetronomeArch only (`WaitForTick` delay
  is protocol-method time, `Metronome.c:90`).

## 4. Photo-match (hang after GCD-pass: `MemoryBaseAddress` line seen)

Precondition (DXESEQ §2): `DxeMain: MemoryBaseAddress=0x…` visible ⇒
both GCD stages passed; DxeCore Length asserts (`Gcd.c(2518)`) excluded.
Per driver, DxeCore prints in order: `Loading driver <file GUID>`
(Dispatcher.c:455), `Loading driver at 0x… EntryPoint=0x…` (Image.c:869),
then `InstallProtocolInterface: <proto GUID> …` per install (Handle.c:461).
Last line ⇒ window:

| AP | Last visible line(s) → hang window = next step |
|---|---|
| — | `MemoryBaseAddress=…` only → silent D8–D13 middle (DXESEQ row 5), no driver started |
| 1 PcdDxe | `Loading driver 80CF7257-…` (+`Loading driver at…`), no Pcd install (`13A3F0F6-…`) → in `PcdDxeInit`/`BuildPcdDxeDataBase`; `[PcdDxe]` assert there shows §2 entry subset (e.g. `PcdDxeDb != ((void *) 0)`) |
| 2 EnvDxe | `Loading driver 90A49AFD-…`, no QcomEnv install → ENVDXE §4 texts (`[EnvDxe] EnvDxe.c(1272) InfoBlkPtr…` or §1 ERROR strings); silent stop = HOB-walk/corruption class (ENVDXE §3) |
| 3 Router | `Loading driver D93CE3D8-…`, no RscHandler install (`86212936-…`) → inside install/event; **no assert/DEBUG text exists in this PE** — screen silence is the signature |
| 4 StatusHandler | `Loading driver 6C2004EF-…`, no worker registration → `LocateProtocol(RscHandler)` macro assert `[StatusCodeHandlerRuntimeDxe] … !(((RETURN_STATUS)(Status)) >= 0x8000…)` (AP3 failed) or dispatcher-worker init; `PROGRESS CODE…` = replay reached worker |
| 5 Runtime | `Loading driver B601F8C4-…`, no RuntimeArch install (`B7DFB4E1-…`) → `HandleProtocol(LoadedImage)` macro assert `[RuntimeDxe] …` |
| 6 ArmCpuDxe | `Loading driver B8D9777E-…` + CpuArch install (`26BACCB1-…`) then `ASSERT [DxeCore] MemoryProtectionSupport.c(529): (*Length & 0xFFF) == 0` → MemProt notify inside AP6 install (DXESEQ row 9; GCD necessarily passed). `[ArmCpuDxe]` Length-ish line → CPUDXE §3/§4 list, not `:529` |
| 7 ArmGicDxe | `Loading driver DE371F7C-…`, no HardwareInterrupt install (`2890B3EA-…`) → branch line decides: `Failed to map GICv{2,3,5}…` ERROR + macro assert, or `Cpu->RegisterInterruptHandler() - %r`, or ICC_SRE assert `… & (1 << 0)) != 0` |
| 8 Metronome | `Loading driver 4C6E0267-…`, no MetronomeArch install (`26BACCB2-…`) → install macro assert `[MetronomeDxe] … >= 0x8000…` only |

Trap discriminant (DXEASSERT §5): exact `File.c(line): expr` distinguishes
`[DxeCore] …(529)` (AP6-internal notify) from the `[APx]` macro
asserts above and from `((BOOLEAN)(0==1))` `ASSERT(FALSE)` sites
(PcdDxe SKU/DB paths, RuntimeDxe linked code).

## 5. Harness / seed / logs / cleanup

- `scripts/test-apcensus.py` — stdlib only. PASS rc=0, 80 checks
  (`logs/phase-apcensus-harness.log`): FD11 size/sha∈{current,DXEPOST},
  `_FVH`, 97 FFS, `FvLength`, APRIORI AP1–AP8 order, per-module
  GUID/idx/type/PE32-size/DEPEX, protocol-GUID `.data` bytes, entry/
  module token strings (§1), census counts + exact non-boilerplate
  sets for AP4/AP7 (§2; AP1 count 19 via same recomputed classifier),
  AP3 no-assert-string absence. AP2/AP6 census skipped by design
  (cited lanes), entry tokens asserted.
- Seed (harness run at lane time): `python3 scripts/test-apcensus.py --seed`
  flips first byte of `PcdDxe - SkuId 0x%lx is to be set.` at inner-blob
  offset `0x3c308` in `tmp/phase-apcensus/seed.fd`, recompresses
  FORMAT_ALONE, patches GUIDED/FV_IMAGE sizes → FAIL rc=1, exactly
  2 fails (sha256 + that entry-print token):
  `logs/phase-apcensus-seed.log`.
- Logs: `logs/phase-apcensus-census.log` (per-module PE/strings/
  assert-like dumps + cross-module frequency),
  `logs/phase-apcensus-asserts.log` (classifier output: junk/macro/
  boilerplate/keep per module),
  `logs/phase-apcensus-harness.log`, `logs/phase-apcensus-seed.log`,
  `logs/phase-apcensus-harness-postclean.log`,
  `logs/phase-apcensus-cleanup.log`.
- Cleanup: `tmp/phase-apcensus/` removed; harness re-run PASS after
  (postclean log). No other paths written besides this audit, the
  harness, and `logs/phase-apcensus-*.log`.
