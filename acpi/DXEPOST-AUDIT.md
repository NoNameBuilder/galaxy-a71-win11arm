# DXEPOST audit — first dispatched DXE drivers after DxeCore (FD11)

Host-only static + binary parsing of `out/SILICIUM_UEFI-windows11.fd` (FD11).
No device operations, no build, no flash, no git.
Source tree for entry/DEPEX semantics:
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c` (mu_basecore).

## Artifact identity

| Item | Value |
|---|---|
| FD size | 3,145,728 B |
| FD sha256 | `5989059b2c50f770c6deff5f02b091fe588cfa177bc0598f67d9c99425250da1` |
| Outer FV → GUIDED LZMA (`EE4E5898-3914-4259-9D6E-DC7BD79403CF`) inner FVMAIN | decompressed, `_FVH` intact |
| Inner FV `FvLength` | 9,232,384 B |
| Inner FFS count | 97 (type `0x07` DXE_DRIVER: 82, type `0x02` RAW: 8, type `0x09` APPLICATION: 6, type `0x05` DXE_CORE: 1) |
| DEPEX sections (`0x13`) | 66 of 82 type-`0x07` files; 16 NO_DEPEX (NULL) |

FFS layout: GUID 16 B, type byte at offset `0x12` (`DXE_CORE=0x05`, `DXE_DRIVER=0x07`),
24-bit size at `0x14`. Sections: PE32 `0x10`, DEPEX `0x13`, UI name `0x15` (UTF-16LE), RAW `0x19`.

## FV order is not dispatch order

FFS #0 is the APRIORI RAW file (`FC510EE7-FFDC-11D4-BD41-0080C73C8881`, type `0x02`, 1196 B,
RAW payload 1168 B = 73 GUIDs). FFS #1 is DxeCore (`D6A2CB7F-6A18-4E2F-B43B-9920A733700A`,
type `0x05`, 216,112 B).

First 20 `DXE_DRIVER` (type `0x07`) files in FV order (FFS index 2–21):

1. `PcdDxe` (`80CF7257-87AB-47F9-A3FE-D50B76D89541`, 91,426 B)
2. `ArmCpuDxe` (`B8D9777E-D72A-451F-9BDB-BAFB52A68415`, 97,356 B)
3. `RuntimeDxe` (`B601F8C4-43B7-4784-95B1-F4226CB40CEE`)
4. `SecurityStubDxe` (`F80697E9-7FD6-4665-8646-88E33EF71DFC`)
5. `ScmDxe` (`2D7A83E3-E343-4FFB-9109-631F2EE11694`)
6. `TzDxe` (`6925FAD3-E243-4B69-AD61-3F978C8ABC60`)
7. `WatchdogTimer` (`F099D67F-71AE-4C36-B2A3-DCEB0EB2B7D8`)
8. `CapsuleRuntimeDxe` (`42857F0A-13F2-4B21-8A23-53D3F714B840`)
9. `ReportStatusCodeRouterRuntimeDxe` (`D93CE3D8-A7EB-4730-8C8E-CC466A9ECC3C`)
10. `StatusCodeHandlerRuntimeDxe` (`6C2004EF-4E0E-4BE4-B14C-340EB4AA5891`)
11. `VariableRuntimeDxe` (`CBD2E4D5-7068-4FF5-B462-9822B4AD8D60`)
12. `EmbeddedMonotonicCounter` (`FCABE6A7-7953-4A84-B7EC-D29E89B62E87`)
13. `SimpleTextInOutSerial` (`6696936D-3637-467C-87CB-14EA8248948C`)
14. `ResetSystemRuntimeDxe` (`4B28E4C7-FF36-4E10-93CF-A82159E777C5`)
15. `RealTimeClock` (`B336F62D-4135-4A55-AE4E-4971BBF0885D`)
16. `MetronomeDxe` (`4C6E0267-C77D-410D-8100-1495911A989D`)
17. `PrintDxe` (`79E4A61C-ED73-4312-94FE-E3E7563362A9`)
18. `DevicePathDxe` (`9B680FCE-AD6B-4F3A-B60B-F59899003443`)
19. `ConPlatformDxe` (`51CCF399-4FDF-4E55-A45B-E123F84D456A`)
20. `ConSplitterDxe` (`408EDCEC-CF6D-477C-A5A8-B4844E3DE281`)

Dispatch does **not** follow this list. `MdeModulePkg/Core/Dxe/Dispatcher/Dispatcher.c:1427-1442`
walks the APRIORI GUID array in file order, matches each against the discovered list for the
same FV, and directly enqueues with `Dependent = FALSE; Scheduled = TRUE` plus a
`DEBUG_DISPATCH "Evaluate DXE DEPEX for FFS(%g)" / "RESULT = TRUE (Apriori)"` — DEPEX is
never evaluated for APRIORI drivers (`Dispatcher.c:1438-1439`). Only after the scheduled
queue drains does the dispatcher evaluate non-APRIORI DEPEX in rounds
(`Dispatcher.c` lines 543–569 per DXESEQ audit); NULL DEPEX (`Dependency.c:221-234`)
waits for `CoreAllEfiServicesAvailable()`, TRUE DEPEX is immediately schedulable.

## APRIORI order — the real dispatch queue

73 GUIDs. AP0 = DxeCore itself, AP1–AP72 = 72 drivers queued before any DEPEX evaluation:

| AP | Driver | AP | Driver |
|---|---|---|---|
| 0 | DxeCore | 37 | SecurityStubDxe |
| 1 | PcdDxe | 38 | EmbeddedMonotonicCounter |
| 2 | EnvDxe | 39 | RealTimeClock |
| 3 | ReportStatusCodeRouterRuntimeDxe | 40 | PrintDxe |
| 4 | StatusCodeHandlerRuntimeDxe | 41 | DevicePathDxe |
| 5 | RuntimeDxe | 42 | CapsuleRuntimeDxe |
| **6** | **ArmCpuDxe** | 43 | HiiDatabase |
| 7 | ArmGicDxe | 44 | BdsDxe |
| 8 | MetronomeDxe | 45 | Vib |
| 9 | ArmTimerDxe | 46 | GpiDxe |
| 10 | SmemDxe | 47 | I2CDxe |
| 11 | DALSYSDxe | 48 | AdcDxe |
| 12 | HWIODxe | 49 | UsbPwrCtrlDxe |
| 13 | ChipInfoDxe | 50 | QcomChargerDxeLA |
| 14 | PlatformInfoDxe | 51 | ChargerExDxe |
| 15 | HALIOMMUDxe | 52 | UsbfnDwc3Dxe |
| 16 | ULogDxe | **53** | **XhciPciEmulation** |
| 17 | CmdDbDxe | **54** | **XhciDxe** |
| 18 | NpaDxe | 55 | UsbBusDxe |
| 19 | RpmhDxe | 56 | UsbKbDxe |
| 20 | PdcDxe | 57 | UsbMassStorageDxe |
| 21 | ClockDxe | 58 | UsbMsdDxe |
| 22 | ShmBridgeDxe | 59 | UsbDeviceDxe |
| 23 | ScmDxe | 60 | UsbConfigDxe |
| 24 | DiskIoDxe | 61 | ButtonsDxe |
| 25 | PartitionDxe | 62 | TsensDxe |
| 26 | EnglishDxe | 63 | DisplayDxe |
| 27 | SdccDxe | 64 | LimitsDxe |
| 28 | UFSDxe | 65 | HashDxe |
| 29 | Fat | 66 | CipherDxe |
| 30 | TzDxe | 67 | RngDxe |
| 31 | VariableRuntimeDxe | 68 | DDRInfoDxe |
| 32 | TLMMDxe | 69 | SimpleTextInOutSerial |
| 33 | SPMIDxe | 70 | ConPlatformDxe |
| 34 | ResetSystemRuntimeDxe | 71 | ConSplitterDxe |
| 35 | PmicDxe | 72 | GraphicsConsoleDxe (last) |
| 36 | WatchdogTimer | | |

Notable divergences from FV order: `EnvDxe` is FV #24 but AP2; `ArmGicDxe` FV #25 but AP7;
`ArmTimerDxe` FV #26 but AP9; `SecurityStubDxe` FV #5 but AP37; `VariableRuntimeDxe` FV #12
but AP31; `XhciPciEmulation` FV #63 / `XhciDxe` FV #64 but AP53/AP54.

### CpuDxe position (answer)

Counting dispatched drivers after DxeCore with PcdDxe as 1st: **ArmCpuDxe (`CpuDxeInitialize`)
is 6th** (AP6). Full first-8 APRIORI-dispatched after DxeCore:
PcdDxe (1), EnvDxe (2), ReportStatusCodeRouterRuntimeDxe (3), StatusCodeHandlerRuntimeDxe (4),
RuntimeDxe (5), ArmCpuDxe (6), ArmGicDxe (7), MetronomeDxe (8). ArmTimerDxe is 9th (AP9).

### Non-APRIORI remainder (DEPEX rounds)

82 type-`0x07` − 72 APRIORI drivers = 10 drivers dispatch only via DEPEX evaluation after the
APRIORI queue drains: `CPRDxe` (FV40), `A71KeysDxe` (54), `PILDxe` (76), `RamManagerDxe` (81),
`SmbiosDxe` (82), `SmBiosTableDxe` (83), `AcpiTableDxe` (84), `AcpiPlatform` (85),
`BootGraphicsResourceTableDxe` (87, NO_DEPEX → waits for `CoreAllEfiServicesAvailable()`),
`SetupBrowser` (88). Most carry `PUSH(gEfiPcdProtocolGuid)` DEPEX, already satisfied in
round 1 because PcdDxe ran at AP1.

## DEPEX layers

Format: opcode byte + optional 16-byte GUID (`PiDependency.h`): `0x00 BEFORE`,
`0x01 AFTER`, `0x02 PUSH`, `0x03 AND`, `0x04 OR`, `0x05 NOT`, `0x06 TRUE`, `0x07 FALSE`,
`0x08 END`, `0x09 SOR`. Section type `0x13`. Key PUSH GUIDs resolved in `MdePkg.dec`:
`13A3F0F6-264A-3EF0-F2E0-DEC512342F34` = gEfiPcdProtocolGuid;
`86212936-0E76-41C8-A03A-2AF2FC1C39E2` = gEfiRscHandlerProtocolGuid;
`26BACCB1-6F42-11D4-BCE7-0080C73C8881` = CpuArch; `26BACCB2-…` = MetronomeArch;
`26BACCB3-…` = TimerArch; `1E5668E2-8481-11D4-BCF1-0080C73C8881` = VariableArch;
`6441F818-6362-4E44-B570-7DBA31DD2453` = VariableWriteArch;
`2890B3EA-053D-1643-AD0C-D64808DA3FF1` = HardwareInterrupt;
`964E5B21-6459-11D2-8E39-00A0C969723B` = BlockIo;
`665E3FF6-…` = BdsArch; `665E3FF5-…` = WatchdogTimerArch;
`B7DFB4E1-…` = RuntimeArch; `A46423E3-…` = SecurityArch;
`1DA97072-…` = MonotonicCounterArch; `18A031AB-…` = DriverBinding.

Candidates (all APRIORI in FD11, so DEPEX below is bypassed — it documents designed
dependency layering, and matters only for the non-APRIORI set / rebuilds without APRIORI):

| Driver | AP | DEPEX (FD11 bytes) | Designed layer |
|---|---|---|---|
| PcdDxe | 1 | `PUSH(Pcd) END` | self-referential none; must be first to satisfy all `PUSH(Pcd)` |
| EnvDxe | 2 | `TRUE END` | no deps |
| ReportStatusCodeRouterRuntimeDxe | 3 | `PUSH(Pcd) END` | after Pcd |
| StatusCodeHandlerRuntimeDxe | 4 | `PUSH(RSC) PUSH(Pcd) AND END` | after RSC handler + Pcd |
| RuntimeDxe | 5 | `PUSH(Pcd) END` | after Pcd |
| ArmCpuDxe | 6 | `PUSH(Pcd) END` | after Pcd (installs CpuArch) |
| ArmGicDxe | 7 | `PUSH(CpuArch) PUSH(Pcd) AND END` | after CpuArch |
| MetronomeDxe | 8 | `PUSH(Pcd) END` | after Pcd (installs MetronomeArch) |
| ArmTimerDxe | 9 | `PUSH(HardwareInterrupt) PUSH(Pcd) AND END` | after GIC + Pcd (installs TimerArch) |
| VariableRuntimeDxe | 31 | `PUSH(Pcd) END` | after Pcd (installs VariableArch) |
| SecurityStubDxe | 37 | `PUSH(Pcd) END` | after Pcd |
| XhciPciEmulation | 53 | 13 PUSH ANDed: DriverBinding, BdsArch, CpuArch, MetronomeArch, MonotonicCounterArch, 27CFAC87, 27CFAC88, RuntimeArch, SecurityArch, TimerArch, VariableWriteArch, VariableArch, WatchdogTimerArch | full arch stack (binary/vendor module, no Basecore `.inf`) |
| XhciDxe | 54 | NO_DEPEX (NULL) | waits for `CoreAllEfiServicesAvailable()` if DEPEX evaluated; APRIORI bypass makes it AP54 |
| ConSplitterDxe | 71 | NO_DEPEX (NULL) | same; APRIORI bypass |
| GraphicsConsoleDxe | 72 | NO_DEPEX (NULL) | same; APRIORI bypass, last in queue |

Crude rounds without APRIORI would be: round 1 — TRUE DEPEX (EnvDxe, SmemDxe, ULogDxe,
NpaDxe, CmdDbDxe, PdcDxe, ShmBridgeDxe, ChargerExDxe, QcomChargerDxeLA, UsbPwrCtrlDxe,
UsbMsdDxe, UsbDeviceDxe, DDRInfoDxe) + NULL-DEPEX deferred; round 2 — `PUSH(Pcd)` set once
PcdDxe installs; round 3 — CpuArch consumers (ArmGicDxe), TimerArch/HardwareInterrupt
consumers (ArmTimerDxe, WatchdogTimer), VariableArch consumers (RealTimeClock),
RSC consumers (StatusCodeHandlerRuntimeDxe); later — full-arch-stack drivers
(XhciPciEmulation, HALIOMMUDxe, GpiDxe, UsbfnDwc3Dxe) and BdsDxe (`PUSH(Pcd)+4 others`).
In FD11 none of this ordering is exercised for the 72 APRIORI drivers.

## Entry-point DEBUG / install prints

Most first-8 entries emit **no DEBUG literal of their own** — the visible dispatch markers
come from DxeCore itself:

- `Dispatcher.c:455` `DEBUG ((DEBUG_INFO, "Loading driver %g\n", &DriverEntry->FileName))`
- `Image.c:869` `"Loading driver at 0x%11p EntryPoint=0x%11p "`
- `Handle.c:461` `DEBUG ((DEBUG_INFO, "InstallProtocolInterface: %g %p\n", Protocol, Interface))`
- APRIORI path only: `Dispatcher.c:1438-1439` `DEBUG_DISPATCH "Evaluate DXE DEPEX for FFS(%g)"` / `"RESULT = TRUE (Apriori)"`

Per-entry (Basecore source; `.inf` FILE_GUID → entry mapping in `logs/phase-dxepost-guided.log`):

| Driver (AP) | Entry | File:line | DEBUG in entry body | Protocol installed |
|---|---|---|---|---|
| PcdDxe (1) | `PcdDxeInit` | `MdeModulePkg/Universal/PCD/Dxe/Pcd.c:121` | none | Pcd + EfiPcd (`InstallMultipleProtocolInterfaces:141`), then GetPcdInfo |
| EnvDxe (2) | `EfiEntry` (binary/vendor, `QcomPkg/Drivers/EnvDxe/EnvDxe.inf` under `/home/signalss/a71/uefi/Binaries/a71/`, no Basecore source) | PE32 strings only | no entry INFO literal in PE32; error strings present: `EnvDxe: ERROR, unable to allocate memory for runtime debug table`, `Error: Unable to install QcomEnv protocol`, `EnvDxeLPMCb: …` | QcomEnv protocol |
| ReportStatusCodeRouterRuntimeDxe (3) | `GenericStatusCodeRuntimeDxeEntry` | `…/ReportStatusCodeRouter/RuntimeDxe/…c:383` | none | RscHandler |
| StatusCodeHandlerRuntimeDxe (4) | `StatusCodeHandlerRuntimeDxeEntry` | `…/StatusCodeHandler/RuntimeDxe/…c:152` | none | (none in entry body extract) |
| RuntimeDxe (5) | `RuntimeDriverInitialize` | `MdeModulePkg/Core/RuntimeDxe/Runtime.c:397` | none | RuntimeArch |
| ArmCpuDxe (6) | `CpuDxeInitialize` | `ArmPkg/Drivers/CpuDxe/CpuDxe.c:403` | **only conditional** `DEBUG_ERROR "Failed to install Memory Attribute Protocol!\n"` at `:455`, after successful CpuArch install at `:433-440`; pre-install calls `InitializeExceptions():413`, `InitializeDma(&mCpu):415`, optional `RemapUnusedMemoryNx():428` — silent on success path | CpuArch (+ MemoryAttribute only if `gDxeMps.InstallMemoryAttributeProtocol`) |
| ArmGicDxe (7) | `InterruptDxeInitialize` | `ArmPkg/Drivers/ArmGicDxe/ArmGicDxe.c:70` | none in entry (one `DEBUG_ERROR "%a: Cpu->RegisterInterruptHandler() - %r\n"` exists at `ArmGicCommonDxe.c:167`, not in entry body) | via `gHardwareInterruptProtocolGuid` install in GIC common code |
| MetronomeDxe (8) | `MetronomeInitialize` | `EmbeddedPkg/MetronomeDxe/Metronome.c:109` | none | MetronomeArch |
| ArmTimerDxe (9) | `TimerInitialize` | `ArmPkg/Drivers/TimerDxe/TimerDxe.c:355` | **visible conditional** `DEBUG_ERROR "ARM Architectural Timer is not available in the CPU, hence can't use this Driver \n"` at `:369` + `ASSERT(0)` — fires only if arch timer absent; silent otherwise | TimerArch |
| VariableRuntimeDxe (31) | `VariableServiceInitialize` | `…/Variable/RuntimeDxe/VariableDxe.c:580` | none | VariableLock, VarCheck, VariablePolicy, VariableArch |
| SecurityStubDxe (37) | `SecurityStubInitialize` | `MdeModulePkg/Universal/SecurityStubDxe/SecurityStub.c:182` (not `SecurityStubDxe.c`) | none | Security2Arch + SecurityArch |
| XhciPciEmulation (53) | binary/vendor (no Basecore `.inf`) | PE32 strings | `%a:%d …` style only (`PciIoGetBarAttributes …`); no entry INFO literal found | PCI emulation |
| XhciDxe (54) | `XhcDriverEntryPoint` | `MdeModulePkg/Bus/Pci/XhciDxe/Xhci.c:1700` | none in entry | (DriverBinding installed in entry; `DEBUG_INFO` strings exist deeper, e.g. `XhcGetCapability` at `:129`) |
| ConSplitterDxe (71) | `ConSplitterDriverEntry` | `…/Console/ConSplitterDxe/ConSplitter.c:405` | none | SimpleTextIn/Out (+ StdErr) on virtual handles |
| GraphicsConsoleDxe (72) | `InitializeGraphicsConsole` | `…/Console/GraphicsConsoleDxe/GraphicsConsole.c:212` | none | (connects on GOP; entry installs nothing directly in extract) |

Non-entry Pcd DEBUG strings (`Pcd.c:290/296/315/319`, `DEBUG_INFO` in database-build
subfunctions) are not in `PcdDxeInit` body and were not counted as entry prints.

## Length-risk scan (candidate PE32 only)

Method: extract each candidate's PE32 section (`0x10`) from the FD11 inner FV, scan ASCII
`[ -~]{4,}` strings containing `length` (case-insensitive); **assert-like** = comparison
operator `==|!=|>=|<=` present and no `%` format (ASSERTSCAN definition). Full per-string
list: `logs/phase-dxepost-length.log`. This is a per-module scan, **not** the whole-FV
ASSERTSCAN numbers.

| Rank | Module | PE32 | assert-like Length count | Character |
|---|---|---|---|---|
| 1 | **EnvDxe** | 65,536 | **23** | all BaseLib string/memory boilerplate guards (`StrnLenS`, `Length <= _gPcd_FixedAtBuild_PcdMaximum*`, signedness/alignment) |
| 2 | **XhciDxe** | 98,304 | **22** | same boilerplate set; plus distinct non-assert DEBUG string `%a:%d ASSERT: (Xhc->CapLength != 0)` (see below) |
| 3 | XhciPciEmulation | 40,960 | 16 | same boilerplate set, smaller copy |
| 4 | VariableRuntimeDxe | 117,248 | 9 | boilerplate |
| 5 | SecurityStubDxe | 93,184 | 7 | boilerplate |
| 6 | PcdDxe | 91,136 | 6 | boilerplate (incl. `(Length & (sizeof (*GuidPtr) - 1)) == 0`) |
| 7 | ConSplitterDxe | 93,696 | 5 | boilerplate |
| 8= | ArmCpuDxe | 97,280 | 4 assert-like, but 10 non-assert Length DEBUG strings | **most diagnostically interesting**: `%a - failed to update GCD attributes/capabilities: … length: 0x%llx`, `%a RegionStart/RegionLength are not page aligned!`, `%a: BaseAddress … Length … is zero or Attributes … invalid`, `Warning: We do not support smaller granularity than 4KB … (passed length: 0x%lX)` — GCD/MMU-region messages from `CpuMmuCommon.c`, invisible to assert-like count because they contain `%` |
| 8= | GraphicsConsoleDxe | 88,064 | 4 | boilerplate |
| 10= | RuntimeDxe, StatusCodeHandlerRuntimeDxe | 75,776 / 74,752 | 3 each | boilerplate |
| 12= | ArmGicDxe, MetronomeDxe, ArmTimerDxe | 96,768 / 72,704 / 73,728 | 2 each | boilerplate only |
| 15 | ReportStatusCodeRouterRuntimeDxe | 61,440 | 0 | no Length strings at all |

Key negatives (asserted structurally by harness): **no candidate PE32 contains either
DxeCore GCD literal** `Length >= MinimalMemorySizeNeeded` or `(*Length & 0xFFF) == 0`.
The DxeCore Length set from ASSERTSCAN does not leak into these drivers. Top raw counts
(EnvDxe 23, XhciDxe 22) are linked-in BaseLib/PCD-string-length boilerplate copies,
not memory-map logic — risk ranking by count alone is misleading; ArmCpuDxe's
GCD-region DEBUG strings are the only semantically Length-bearing strings in the set,
and XhciDxe's `(Xhc->CapLength != 0)` (`%a:%d ASSERT:` prefixed, contains `%` so excluded
from assert-like count) is the only other module-specific Length check, at
`Xhci.c` capability parsing (string present in FD11 PE32, verified by harness).

## Photo-match stage table

Expected serial markers per dispatch stage (DEBUG_INFO dispatch lines are DxeCore's own;
driver entries are silent unless noted). Use to bisect a hang by last visible stage.

| Stage | Expected marker (in order) | Source | Discriminates |
|---|---|---|---|
| S0 FV processed, APRIORI read | `Evaluate DXE DEPEX for FFS(<guid>)` + `RESULT = TRUE (Apriori)` ×72 (DEBUG_DISPATCH only) | Dispatcher.c:1438-1439 (APRIORI loop :1427-1442) | APRIORI file parsed; FV match by FvHandle |
| S1 PcdDxe loads | `Loading driver <PcdDxe GUID>` then `InstallProtocolInterface: <PcdProtocolGuid> …` | Dispatcher.c:455; Handle.c:461 | Dispatcher alive, first entry runs, PCD DB built |
| S2 EnvDxe | next `Loading driver …` (+ error strings only on failure) | Dispatcher.c:455; EnvDxe PE32 | Vendor EnvDxe entry; QcomEnv install failure shows `Error: Unable to install QcomEnv protocol` |
| S3–S5 RSC / StatusHandler / Runtime | three more `Loading driver …` lines, `InstallProtocolInterface` ×RuntimeArch etc. | Dispatcher.c:455; Handle.c:461 | Early runtime/status plumbing |
| **S6 ArmCpuDxe** | `Loading driver B8D9777E-…` + `InstallProtocolInterface: <CpuArchGuid> …`; **silence** = success (no entry DEBUG); `Failed to install Memory Attribute Protocol!` = only the conditional MemoryAttribute sub-install failed, CpuArch already in | Dispatcher.c:455; CpuDxe.c:433-455 | CPU arch up; MMU/GCD region DEBUG (`%a … length: 0x%llx`, `Warning: … smaller granularity than 4KB`) appearing here implicates `CpuMmuCommon.c` region handling, not dispatch |
| S7 ArmGicDxe | `Loading driver …` + HardwareInterrupt install | ArmGicDxe.c:70 entry silent | Interrupt controller (feeds ArmTimerDxe DEPEX) |
| S8 MetronomeDxe | `Loading driver …` + MetronomeArch install | Metronome.c:109 silent | Timer tick source |
| S9 ArmTimerDxe | `Loading driver …`; `ARM Architectural Timer is not available …` + ASSERT = timer absent (fatal); silence = TimerArch in | TimerDxe.c:369 | Arch-timer presence vs GIC wiring |
| S10 Variable (AP31) | `Loading driver …` + VariableArch/VariableLock installs | VariableDxe.c:580 silent | Variable services; before SecurityStub in queue despite FV order |
| S11 SecurityStub (AP37) | `Loading driver …` + SecurityArch installs | SecurityStub.c:182 silent | Security2/Arch stubs |
| S12 Xhci pair (AP53/54) | `Loading driver BEB12BEE-…` then `Loading driver B7F50E91-…`; both APRIORI-bypassed (XhciDxe is NULL-DEPEX); `CapLength != 0` ASSERT string = XHCI cap parse issue, distinct from GCD Length | Xhci.c:1700 entry silent | USB host controller bring-up; PCI emulation must precede XhciDxe (AP order guarantees) |
| S13 ConSplitter/GraphicsConsole (AP71/72) | last two `Loading driver …` of APRIORI queue; both NULL-DEPEX, bypassed | ConSplitter.c:405, GraphicsConsole.c:212 silent | Console split + GOP console; absence after S12 = hang in USB stack (AP49–AP70) |
| S14 DEPEX rounds (non-APRIORI) | `Loading driver …` for CPRDxe/A71KeysDxe/PILDxe/RamManager/Smbios/Acpi*/SetupBrowser; BootGraphicsResourceTableDxe only after `CoreAllEfiServicesAvailable()` | Dispatcher DEPEX rounds; Dependency.c:221-234 | Post-APRIORI tail; NULL-DEPEX waiter visible only at end |

## Harness

`scripts/test-dxepost.py` (Python stdlib only, host-only). Parses FD11 → GUIDED LZMA
inner FV → FFS walk (GUID, type, UI name, DEPEX PK), APRIORI RAW payload,
candidate PE32 Length scan. Asserts: FD11 size/sha256, inner `_FVH`, 97 FFS,
`FvLength` 9,232,384, APRIORI @FFS0 type `0x02`, DxeCore @FFS1 type `0x05`,
first-20 DXE_DRIVER FV-order names, ArmCpuDxe GUID @idx3, Xhci/ConSplitter/
GraphicsConsole GUIDs+idx, APRIORI count 73 + first-8 names + ArmCpuDxe@AP6 +
Xhci@AP53/54 + ConSplitter@AP71/GraphicsConsole@AP72, DEPEX token checks
(Pcd/ArmCpu/Runtime/Variable `PUSH(Pcd)`, EnvDxe `TRUE`, StatusCodeHandler
`PUSH(RSC) PUSH(Pcd) AND`, ConSplitter/GraphicsConsole/XhciDxe NO_DEPEX),
exact per-module assert-like Length counts for all 15 candidates, absence of both
DxeCore Length literals in every candidate PE32, XhciDxe `CapLength` string present.
Exit 0 PASS / 1 FAIL / 2 BLOCKED.

Seed: `--seed` (or `DXEPOST_SEED=1`) copies FD to `tmp/phase-dxepost/seed.fd`, flips
first byte of ArmCpuDxe **FFS-header** GUID at inner-blob offset `0x4b688` (not the
earlier APRIORI-payload copy), recompresses `FORMAT_ALONE`, patches GUIDED +
FV_IMAGE FFS sizes and outer FV length on delta. Checks on seeded copy must FAIL.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-dxepost.py` | **PASS** (all checks, exit 0) | `logs/phase-dxepost-harness.log` |
| `python3 scripts/test-dxepost.py --seed` | **FAIL as required** (exit 1; sha256 + ArmCpuDxe GUID `B8D97781-…` + APRIORI AP6 `?` mismatches, 4 failed) | `logs/phase-dxepost-seed.log` |
| post-cleanup rerun (after `tmp/phase-dxepost/` deletion) | **PASS** (exit 0) | `logs/phase-dxepost-harness-postclean.log` |

## Evidence logs

- `logs/phase-dxepost-fvorder.log` — FFS order, first 30, first-20 DXE list, APRIORI 73
- `logs/phase-dxepost-depex.log` — correct DEPEX parse for all 82 DXE_DRIVER + candidates detailed
- `logs/phase-dxepost-guided.log` — GUID → `.inf` FILE_GUID/ENTRY_POINT mapping
- `logs/phase-dxepost-entry.log` — entry-body DEBUG/install extraction (ArmCpuDxe/SecurityStub corrected in text above)
- `logs/phase-dxepost-length.log` — per-module Length string scan (candidate PE32 only)
- `logs/phase-dxepost-harness.log`, `logs/phase-dxepost-seed.log`, `logs/phase-dxepost-harness-postclean.log`, `logs/phase-dxepost-cleanup.log`

## Cleanup

Scratch lived only under `tmp/phase-dxepost/` (15 extracted candidate `.efi` PE32 blobs +
`seed.fd`). Deleted before finish; harness re-run PASSes without scratch present
(see postclean log). No other paths written besides this audit, the harness, and
`logs/phase-dxepost-*.log`.
