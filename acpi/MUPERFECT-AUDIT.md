# Mu-Silicium perfection audit — a71Pkg vs suryaPkg (lane DI)
Host-only, no device, no build. Original Mu tree `/home/signalss/a71/uefi`
READ-ONLY (copies to `tmp/phase-muperfect/` only; harness re-hashes copies'
sources and asserts unchanged). Deliverables only:
`patches/a71pkg-perfect-mu.patch`, `scripts/test-muperfect.py`, this audit,
`logs/phase-muperfect-*.log`.

Canonical counts (harness re-parse must match): total=69 BENIGN-DIFF=57 A71-REQUIRED=9 SURYA-SYNC=2 DARWIN-LEFTOVER=1

## Method / scope
- Chain (both boards, include-expansion order): plat `.dsc` -> `MooreaPkg.dsc.inc`
  -> `QcomPkg.dsc.inc` -> `SiliciumPkg/SiliciumPkg.dsc.inc` ->
  `SiliciumPkg/SecureBoot-Keys.inc` + `MdePkg/MdeLibs.dsc.inc` (no PCDs in MdeLibs).
  Plat PCD sections come AFTER the include, so plat assignments override the chain.
- Assumptions matching the project build: `TARGET=DEBUG`
  (`scripts/fd-build-windows8.sh:155` `FD_BUILD_TYPE:-DEBUG`),
  `ENABLE_SECUREBOOT=0` (fd-build `:157`; `build_uefi.py:227` sister default 0).
  Under these, SecureBoot-Keys PCDs (`PcdDefaultPk/Db/Dbx/Kek`, shared file) are
  inactive on BOTH boards and excluded; had they been on they'd be identical-shared.
  RELEASE branch differs only in the Silicium debug trio (SiliciumPkg.dsc.inc:68-76)
  and changes no verdict (surya DebugPrint would read 0 instead of 0x8007EE0F).
- Conditionals evaluated: `SOC_TYPE` (a71=0 `a71.dsc:33`, surya=2 `surya.dsc:33`),
  `TARGET`, `ENABLE_SECUREBOOT`. A DSC-absent side falls back to the `.dec` default
  (only `PcdImageLargeAddressLoad` needs this).
- Verdicts: A71-REQUIRED = effective values differ, a71 value is board-correct.
  DARWIN-LEFTOVER = a71 differing value is a hakios/Darwin hack with no boot-path
  sync case. SURYA-SYNC = differs, surya value is the correct Windows default,
  boot-path relevant (patch-eligible). BENIGN-DIFF = effective values identical
  (50 shared assignments at the same file:line + 7 plat-duplicated assignments
  at different file:line). Any differing PCD outside the named sets would be
  UNCLASSIFIED=0 in this parse — none.
- Out of scope by lane order: DisplayReEnablerDxe/FV modules (DG lane, do not
  re-adjudicate; `acpi/FVINV-AUDIT.md` untouched), GIC/timer PCDs (fd stack owns
  `patches/a71pkg-gic-timer-fix.patch`; Virt/Hyp values are not in either DSC chain
  — MooreaPkg sets only Sec/Intr, see §4 note), XHCI/UiApp additions (CX lane).

## 1. Full PCD diff (69 PCDs compared)
Effective values after include expansion + conditional evaluation. DEC = `.dec`
default (no DSC assignment on that side).

| PCD | a71 value | a71 file:line | surya value | surya file:line | Verdict | Notes |
|---|---|---|---|---|---|---|
| `gArmPlatformTokenSpaceGuid.PcdCPUCorePrimaryStackSize` | `0x40000` | `Platforms/Samsung/a71Pkg/a71.dsc:74` | `0x40000` | `Platforms/Xiaomi/suryaPkg/surya.dsc:47` | BENIGN-DIFF | Identical effective value. |
| `gArmPlatformTokenSpaceGuid.PcdCPUCoresStackBase` | `0x9FF90000` | `Platforms/Samsung/a71Pkg/a71.dsc:73` | `0x9FF90000` | `Platforms/Xiaomi/suryaPkg/surya.dsc:46` | BENIGN-DIFF | Identical effective value. |
| `gArmPlatformTokenSpaceGuid.PcdClusterCount` | `2` | `Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc:41` | `2` | `Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc:41` | BENIGN-DIFF | Identical effective value. |
| `gArmPlatformTokenSpaceGuid.PcdCoreCount` | `8` | `Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc:40` | `8` | `Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc:40` | BENIGN-DIFF | Identical effective value. |
| `gArmTokenSpaceGuid.PcdArmArchTimerIntrNum` | `18` | `Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc:53` | `18` | `Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc:53` | BENIGN-DIFF | Identical effective value. |
| `gArmTokenSpaceGuid.PcdArmArchTimerSecIntrNum` | `17` | `Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc:52` | `17` | `Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc:52` | BENIGN-DIFF | Identical effective value. |
| `gArmTokenSpaceGuid.PcdGicDistributorBase` | `0x17A00000` | `Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc:46` | `0x17A00000` | `Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc:46` | BENIGN-DIFF | Identical effective value. |
| `gArmTokenSpaceGuid.PcdGicRedistributorsBase` | `0x17A60000` | `Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc:47` | `0x17A60000` | `Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc:47` | BENIGN-DIFF | Identical effective value. |
| `gArmTokenSpaceGuid.PcdSystemMemoryBase` | `0x80000000` | `Platforms/Samsung/a71Pkg/a71.dsc:68` | `0x80000000` | `Platforms/Xiaomi/suryaPkg/surya.dsc:41` | BENIGN-DIFF | Identical effective value. |
| `gEfiMdeModulePkgTokenSpaceGuid.PcdAcpiDefaultCreatorId` | `0x4C495350` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:32` | `0x4C495350` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:32` | BENIGN-DIFF | Identical effective value. |
| `gEfiMdeModulePkgTokenSpaceGuid.PcdAcpiDefaultCreatorRevision` | `0x00000042` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:33` | `0x00000042` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:33` | BENIGN-DIFF | Identical effective value. |
| `gEfiMdeModulePkgTokenSpaceGuid.PcdAcpiDefaultOemId` | `"QCOM  "` | `Silicon/Qualcomm/QcomPkg/QcomPkg.dsc.inc:19` | `"QCOM  "` | `Silicon/Qualcomm/QcomPkg/QcomPkg.dsc.inc:19` | BENIGN-DIFF | Identical effective value. |
| `gEfiMdeModulePkgTokenSpaceGuid.PcdAcpiDefaultOemRevision` | `0x7150` | `Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc:35` | `0x7150` | `Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc:35` | BENIGN-DIFF | Identical effective value. |
| `gEfiMdeModulePkgTokenSpaceGuid.PcdAcpiDefaultOemTableId` | `0x20204145524F4F4D` | `Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc:34` | `0x20204145524F4F4D` | `Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc:34` | BENIGN-DIFF | Identical effective value. |
| `gEfiMdeModulePkgTokenSpaceGuid.PcdBootManagerInBootOrder` | `FALSE` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:91` | `FALSE` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:91` | BENIGN-DIFF | Identical effective value. |
| `gEfiMdeModulePkgTokenSpaceGuid.PcdBootManagerMenuFile` | `{ 0xDC, 0x5B, 0xC2, 0xEE, 0xF2, 0x67, 0x95, 0x4D, 0xB1, 0xD5, 0xF8, 0x1B, 0x20, 0x39, 0xD1, 0x1D }` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:90` | `{ 0xDC, 0x5B, 0xC2, 0xEE, 0xF2, 0x67, 0x95, 0x4D, 0xB1, 0xD5, 0xF8, 0x1B, 0x20, 0x39, 0xD1, 0x1D }` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:90` | BENIGN-DIFF | Identical effective value. |
| `gEfiMdeModulePkgTokenSpaceGuid.PcdConInConnectOnDemand` | `TRUE` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:102` | `TRUE` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:102` | BENIGN-DIFF | Identical effective value. |
| `gEfiMdeModulePkgTokenSpaceGuid.PcdConOutGopSupport` | `TRUE` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:117` | `TRUE` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:117` | BENIGN-DIFF | Identical effective value. |
| `gEfiMdeModulePkgTokenSpaceGuid.PcdEmuVariableNvModeEnable` | `TRUE` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:83` | `TRUE` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:83` | BENIGN-DIFF | Identical effective value. |
| `gEfiMdeModulePkgTokenSpaceGuid.PcdFirmwareVendor` | `L"Project Silicium"` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:39` | `L"Project Silicium"` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:39` | BENIGN-DIFF | Identical effective value. |
| `gEfiMdeModulePkgTokenSpaceGuid.PcdFirmwareVersionString` | `L"4.2"` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:38` | `L"4.2"` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:38` | BENIGN-DIFF | Identical effective value. |
| `gEfiMdeModulePkgTokenSpaceGuid.PcdImageLargeAddressLoad` | `FALSE` | `Platforms/Samsung/a71Pkg/a71.dsc:63` | `TRUE` (DEC) | `Mu_Basecore/MdeModulePkg/MdeModulePkg.dec:1366` | SURYA-SYNC | SURYA-SYNC: hakios FALSE for HakiOS loader@0xA1000000; surya=no DSC override, dec TRUE. Boot-path (DxeCore relocate fallback). In perfect-mu. |
| `gEfiMdeModulePkgTokenSpaceGuid.PcdInstallAcpiSdtProtocol` | `TRUE` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:119` | `TRUE` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:119` | BENIGN-DIFF | Identical effective value. |
| `gEfiMdeModulePkgTokenSpaceGuid.PcdMaxVariableSize` | `0x2000` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:84` | `0x2000` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:84` | BENIGN-DIFF | Identical effective value. |
| `gEfiMdeModulePkgTokenSpaceGuid.PcdPlatformRecoverySupport` | `FALSE` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:92` | `FALSE` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:92` | BENIGN-DIFF | Identical effective value. |
| `gEfiMdeModulePkgTokenSpaceGuid.PcdResetOnMemoryTypeInformationChange` | `FALSE` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:44` | `FALSE` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:44` | BENIGN-DIFF | Identical effective value. |
| `gEfiMdeModulePkgTokenSpaceGuid.PcdSupportUpdateCapsuleReset` | `TRUE` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:118` | `TRUE` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:118` | BENIGN-DIFF | Identical effective value. |
| `gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution` | `4096` | `Platforms/Samsung/a71Pkg/a71.dsc:116` | `0` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:108` | A71-REQUIRED | A71-REQUIRED: 4096=stock DisplayDxe QueryMode(0) HRes; 0 triggers MaxMode=0xFFFFFFFF loop hang (a71.dsc:99-114). Keep. |
| `gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution` | `1080` | `Platforms/Samsung/a71Pkg/a71.dsc:117` | `0` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:109` | A71-REQUIRED | A71-REQUIRED: 1080=QueryMode(0) VRes companion pin. Keep. |
| `gEfiMdePkgTokenSpaceGuid.PcdComponentName2Disable` | `TRUE` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:114` | `TRUE` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:114` | BENIGN-DIFF | Identical effective value. |
| `gEfiMdePkgTokenSpaceGuid.PcdComponentNameDisable` | `TRUE` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:112` | `TRUE` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:112` | BENIGN-DIFF | Identical effective value. |
| `gEfiMdePkgTokenSpaceGuid.PcdDebugClearMemoryValue` | `0xAF` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:70` | `0xAF` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:70` | BENIGN-DIFF | Identical effective value. |
| `gEfiMdePkgTokenSpaceGuid.PcdDebugPrintErrorLevel` | `0x80000040` | `Platforms/Samsung/a71Pkg/a71.dsc:43` | `0x8007EE0F` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:71` | DARWIN-LEFTOVER | DARWIN-LEFTOVER: sec_log INFO hakios override (a71.dsc:38-43); logging only, CO row8 rejects sync. Not patched. |
| `gEfiMdePkgTokenSpaceGuid.PcdDebugPropertyMask` | `0x2F` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:69` | `0x2F` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:69` | BENIGN-DIFF | Identical effective value. |
| `gEfiMdePkgTokenSpaceGuid.PcdDriverDiagnostics2Disable` | `TRUE` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:115` | `TRUE` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:115` | BENIGN-DIFF | Identical effective value. |
| `gEfiMdePkgTokenSpaceGuid.PcdDriverDiagnosticsDisable` | `TRUE` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:113` | `TRUE` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:113` | BENIGN-DIFF | Identical effective value. |
| `gEfiMdePkgTokenSpaceGuid.PcdMaximumAsciiStringLength` | `1000000` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:59` | `1000000` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:59` | BENIGN-DIFF | Identical effective value. |
| `gEfiMdePkgTokenSpaceGuid.PcdMaximumLinkedListLength` | `1000000` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:60` | `1000000` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:60` | BENIGN-DIFF | Identical effective value. |
| `gEfiMdePkgTokenSpaceGuid.PcdMaximumUnicodeStringLength` | `1000000` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:58` | `1000000` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:58` | BENIGN-DIFF | Identical effective value. |
| `gEfiMdePkgTokenSpaceGuid.PcdPerformanceLibraryPropertyMask` | `0` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:67` | `0` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:67` | BENIGN-DIFF | Identical effective value. |
| `gEfiMdePkgTokenSpaceGuid.PcdPlatformBootTimeOut` | `0` | `Platforms/Samsung/a71Pkg/a71.dsc:52` | `3` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:89` | SURYA-SYNC | SURYA-SYNC: hakios 0 for HakiShim instant boot; surya inherits Silicium 3. Boot-path (BootManager.c:189 WaitCallback/BdsWait prompt). In perfect-mu. |
| `gEfiMdePkgTokenSpaceGuid.PcdPostCodePropertyMask` | `0` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:77` | `0` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:77` | BENIGN-DIFF | Identical effective value. |
| `gEfiMdePkgTokenSpaceGuid.PcdReportStatusCodePropertyMask` | `0x00` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:66` | `0x00` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:66` | BENIGN-DIFF | Identical effective value. |
| `gEfiMdePkgTokenSpaceGuid.PcdSpinLockTimeout` | `10000000` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:78` | `10000000` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:78` | BENIGN-DIFF | Identical effective value. |
| `gEfiMdePkgTokenSpaceGuid.PcdUefiLibMaxPrintBufferSize` | `320` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:61` | `320` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:61` | BENIGN-DIFF | Identical effective value. |
| `gEmbeddedTokenSpaceGuid.PcdMemoryTypeEfiACPIMemoryNVS` | `0` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:46` | `0` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:46` | BENIGN-DIFF | Identical effective value. |
| `gEmbeddedTokenSpaceGuid.PcdMemoryTypeEfiACPIReclaimMemory` | `0` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:45` | `0` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:45` | BENIGN-DIFF | Identical effective value. |
| `gEmbeddedTokenSpaceGuid.PcdMemoryTypeEfiBootServicesCode` | `1000` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:50` | `1000` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:50` | BENIGN-DIFF | Identical effective value. |
| `gEmbeddedTokenSpaceGuid.PcdMemoryTypeEfiBootServicesData` | `800` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:51` | `800` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:51` | BENIGN-DIFF | Identical effective value. |
| `gEmbeddedTokenSpaceGuid.PcdMemoryTypeEfiLoaderCode` | `10` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:52` | `10` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:52` | BENIGN-DIFF | Identical effective value. |
| `gEmbeddedTokenSpaceGuid.PcdMemoryTypeEfiLoaderData` | `0` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:53` | `0` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:53` | BENIGN-DIFF | Identical effective value. |
| `gEmbeddedTokenSpaceGuid.PcdMemoryTypeEfiReservedMemoryType` | `0` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:47` | `0` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:47` | BENIGN-DIFF | Identical effective value. |
| `gEmbeddedTokenSpaceGuid.PcdMemoryTypeEfiRuntimeServicesCode` | `150` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:49` | `150` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:49` | BENIGN-DIFF | Identical effective value. |
| `gEmbeddedTokenSpaceGuid.PcdMemoryTypeEfiRuntimeServicesData` | `300` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:48` | `300` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:48` | BENIGN-DIFF | Identical effective value. |
| `gEmbeddedTokenSpaceGuid.PcdPrePiProduceMemoryTypeInformationHob` | `TRUE` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:121` | `TRUE` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:121` | BENIGN-DIFF | Identical effective value. |
| `gMsGraphicsPkgTokenSpaceGuid.PcdPostBackgroundColoringSkipCount` | `0` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:105` | `0` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:105` | BENIGN-DIFF | Identical effective value. |
| `gQcomPkgTokenSpaceGuid.PcdDestinationVmCount` | `2` | `Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc:58` | `2` | `Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc:58` | BENIGN-DIFF | Identical effective value. |
| `gQcomPkgTokenSpaceGuid.PcdPlatformType` | `"WP"` | `Platforms/Samsung/a71Pkg/a71.dsc:95` | `"WP"` | `Platforms/Xiaomi/suryaPkg/surya.dsc:68` | BENIGN-DIFF | Identical effective value. |
| `gSiliciumPkgTokenSpaceGuid.PcdFrameBufferColorDepth` | `32` | `Platforms/Samsung/a71Pkg/a71.dsc:90` | `32` | `Platforms/Xiaomi/suryaPkg/surya.dsc:63` | BENIGN-DIFF | Identical effective value. |
| `gSiliciumPkgTokenSpaceGuid.PcdFrameBufferDelay` | `10000` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:97` | `10000` | `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:97` | BENIGN-DIFF | Identical effective value. |
| `gSiliciumPkgTokenSpaceGuid.PcdFrameBufferHeight` | `2400` | `Platforms/Samsung/a71Pkg/a71.dsc:89` | `2400` | `Platforms/Xiaomi/suryaPkg/surya.dsc:62` | BENIGN-DIFF | Identical effective value. |
| `gSiliciumPkgTokenSpaceGuid.PcdFrameBufferWidth` | `1080` | `Platforms/Samsung/a71Pkg/a71.dsc:88` | `1080` | `Platforms/Xiaomi/suryaPkg/surya.dsc:61` | BENIGN-DIFF | Identical effective value. |
| `gSiliciumPkgTokenSpaceGuid.PcdSmbiosProcessorModel` | `"Snapdragon (TM) 730 @ 2.20 GHz"` | `Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc:64` | `"Snapdragon (TM) 732G @ 2.30 GHz"` | `Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc:70` | A71-REQUIRED | A71-REQUIRED: SOC_TYPE=0 SM7150-AA string (MooreaPkg.dsc.inc:63-65) vs surya SOC_TYPE=2. |
| `gSiliciumPkgTokenSpaceGuid.PcdSmbiosProcessorPartNumber` | `"SM7150-AA"` | `Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc:65` | `"SM7150-AC"` | `Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc:71` | A71-REQUIRED | A71-REQUIRED: SM7150-AA vs -AC board SoC. |
| `gSiliciumPkgTokenSpaceGuid.PcdSmbiosSystemBoardModel` | `"SM-A715F"` | `Platforms/Samsung/a71Pkg/a71.dsc:83` | `"J20CG"` | `Platforms/Xiaomi/suryaPkg/surya.dsc:56` | A71-REQUIRED | A71-REQUIRED: board ID SM-A715F vs J20CG. |
| `gSiliciumPkgTokenSpaceGuid.PcdSmbiosSystemManufacturer` | `"Samsung"` | `Platforms/Samsung/a71Pkg/a71.dsc:79` | `"Xiaomi"` | `Platforms/Xiaomi/suryaPkg/surya.dsc:52` | A71-REQUIRED | A71-REQUIRED: Samsung vs Xiaomi. |
| `gSiliciumPkgTokenSpaceGuid.PcdSmbiosSystemModel` | `"Galaxy A71"` | `Platforms/Samsung/a71Pkg/a71.dsc:80` | `"POCO X3 NFC"` | `Platforms/Xiaomi/suryaPkg/surya.dsc:53` | A71-REQUIRED | A71-REQUIRED: Galaxy A71 vs POCO X3 NFC. |
| `gSiliciumPkgTokenSpaceGuid.PcdSmbiosSystemRetailModel` | `"a71"` | `Platforms/Samsung/a71Pkg/a71.dsc:81` | `"surya"` | `Platforms/Xiaomi/suryaPkg/surya.dsc:54` | A71-REQUIRED | A71-REQUIRED: a71 vs surya. |
| `gSiliciumPkgTokenSpaceGuid.PcdSmbiosSystemRetailSku` | `"SM-A715F"` | `Platforms/Samsung/a71Pkg/a71.dsc:82` | `"M2007J20CG"` | `Platforms/Xiaomi/suryaPkg/surya.dsc:55` | A71-REQUIRED | A71-REQUIRED: SM-A715F vs M2007J20CG. |

## Verdict summary (no new SURYA-SYNC beyond CO's 2)
- Differing PCDs: 12. SURYA-SYNC 2 are exactly CO's (`MU-SISTER-AUDIT.md` rows 6-7):
  `PcdPlatformBootTimeOut`, `PcdImageLargeAddressLoad`. No other hakios override
  has a boot-path case: the only remaining darwin-origin differing PCD is
  `PcdDebugPrintErrorLevel` (DARWIN-LEFTOVER, logging only — CO row 8 rejection
  stands, not re-litigated as a sync).
- A71-REQUIRED 9: GOP pins 4096/1080 (panel/DisplayDxe binary diff, hang fix —
  syncing to surya 0/0 reintroduces the ~4B QueryMode loop at `a71.dsc:99-114`),
  SOC processor strings (AA vs AC), and 5 SMBIOS identity strings. DRAM/UFS board
  diffs do not appear as DSC PCDs (they live in per-board `MemoryMapLib.c` /
  stock DXE binaries; see §4 for the MemoryMapLib FD/stack-relevant lines, which match).
- `PcdFlashSize` does not exist in this tree (full-tree grep excluding Build: 0 hits).
  The FD-size PCD is `gArmTokenSpaceGuid.PcdFdSize` (FDF-mapped, §3/§4); the harness
  seed flips that in the tmp surya copy and logs the mapping.

## 2. PlatformBootManagerLib / BootManagerLib diff (a71 chain vs surya chain)
Resolution (DSC LibraryClasses, include order Silicium -> Qcom -> plat):
- `PlatformBootManagerLib` = `SiliciumPkg/Library/BootManagerLib` on BOTH boards
  (`Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:238`). Source identical by construction.
- `DeviceBootManagerLib`: Silicium default Null (`SiliciumPkg.dsc.inc:237`), overridden by
  QcomPkg to `QcomPkg/Library/PlatformBootManagerLib` (`Silicon/Qualcomm/QcomPkg/QcomPkg.dsc.inc:36`)
  — this is the surya-chain implementation (surya.dsc has no override).
  Pristine a71 overrides it to `a71Pkg/Library/DeviceBootManagerLib` (`a71.dsc:143`).
- Pristine behavior diffs (a71 DeviceBootManagerLib.c vs Qcom PlatformBootManager.c): **3**.
  Post-windows-acpi: **0** (override removed by `patches/a71pkg-windows-acpi.patch`;
  harness asserts the patched a71.dsc no longer carries the a71 override).

| # | Hook | surya chain (QcomPkg `PlatformBootManager.c`) | a71 chain pristine (`DeviceBootManagerLib.c`) | Verdict |
|---|---|---|---|---|
| 1 | BeforeConsole | returns NULL, registers nothing (`PlatformBootManager.c:18-23`) | `RegisterHakishimBootOption()` inserts HakiOS at BootOrder[0] (`DeviceBootManagerLib.c:247`, impl `:138-236`) | Darwin-only; already removed by windows-acpi. No new hunk. |
| 2 | AfterConsole | creates+signals SD-card init event (`PlatformBootManager.c:27-44`, `gSdCardInitGuid` :33) | returns NULL no-op (`DeviceBootManagerLib.c:255-262`) | Sister hook lost under pristine a71 override; restored when windows-acpi drops the override. No new hunk. |
| 3 | BdsEntry | `ProtectRfsSharedArea()` + SCM ExitBootServices callback registration (`PlatformBootManager.c:119-126`, handler `:76-98`) | returns empty (`DeviceBootManagerLib.c:300-307`) | Same: restored by override removal. No new hunk. |
| — | OnDemandConIn / ProcessBootCompletion / PriorityBoot / UnableToBoot | all no-op/success (`PlatformBootManager.c:48-72`) | all no-op/success (`DeviceBootManagerLib.c:264-298`) | Match. |

Shared-chain behavior (identical both boards, cited so the diff count is auditable):
- Boot order entries: `BootManager.c:48` `MsBootOptionsLibRegisterDefaultBootOptions()` ->
  `MsBootOptionsLib.c:246-249` registers "Internal Storage" (MsBootPolicy arg SSD),
  "USB Storage" (arg USB), hidden FFU/Mass-Storage modes. No per-board ESP entry either side.
- USB policy: `BootManager.c:52` registers UsbKeyboard ConIn; `:59-60` signals
  `gUsbControllerInitGuid`. No USB-host-controller enable policy in either lib (XHCI is CX-lane, absent both).
- Watchdog: shared `WatchdogTimerDxe` component (`SiliciumPkg.dsc.inc:431`) on both;
  neither BootManager lib calls `SetWatchdogTimer` (harness grep = 0). Only the MassStorage
  app disables it (`SiliciumPkg/Applications/MassStorage/MassStorage.c:198-199`), shared code.
- MsBootPolicy: shared component (`SiliciumPkg.dsc.inc:475` PcBdsPkg/MsBootPolicy) + the
  MsBootOptions registrations above; no per-board delta.
- UiApp hook: absent both chains (0 UiApp hits in either plat .dsc/.fdf and in
  SiliciumPkg.dsc.inc). CX lane owns any UiApp proposal; nothing to sync here.
- PriorityBoot/WaitCallback timing is governed by the SURYA-SYNC PCD in §1
  (`BootManager.c:150-175` PriorityBoot, `:189` `PcdGet16(PcdPlatformBootTimeOut)`).

## 3. BootShim config diff (a71 vs surya) vs scripts/pack-bootimg.py
Single shared BootShim (`BootShim/BootShim.S` + `Makefile`, not per-board). Per-board
geometry comes from `Resources/Configs/<dev>.toml` via `build_uefi.py`
(`compile_boot_shim` build_uefi.py:183-200; FD blocks = size//4096 at :476).

| Param | a71.toml | surya.toml | pack-bootimg.py cross-check | Verdict |
|---|---|---|---|---|
| uefi_fd.base | 0x9FC00000 (`a71.toml:17`) | 0x9FC00000 (`surya.toml:11`) | read from toml copy (`pack-bootimg.py:106`); BootShim kernel-header check `:163` vs (fd_base, fd_size) | Match |
| uefi_fd.size | 0x300000 (`a71.toml:18`) | 0x300000 (`surya.toml:12`) | toml read `:107`; FD-size assert `:130` (size == toml size) | Match |
| boot_shim.requires_kernel_header | true (`a71.toml:11`) | true (`surya.toml:5`) | int-passed to make when building (`:147-148`); BootShim.S quads `:10,13` gated by it | Match |
| boot_image.header_version | 1 (`a71.toml:31`) | 1 (`surya.toml:25`) | gate `!= 1` rejected (`:118`); mkbootimg arg `:195` | Match |
| kernel_compression / append_dtb | gzip / true (`a71.toml:24-25`) | gzip / true (`surya.toml:18-19`) | gate `:118`; gzip+DTB concat `:183-187` | Match |
| status.model_count | 2 (`a71.toml:5`) | absent | validated `:114` (model range-check); output naming follows model | Sole toml diff. Benign, a71-only stanza. |
| DTB file | Resources/DTBs/a71.dtb (path by device in build_uefi.py) | surya.dtb | default a71.dtb `:68` | Device file, benign. |
| mkbootimg pagesize/base/offsets | sister defaults (no pagesize key in toml/argument_map) | same | pack passes only kernel/ramdisk/out/header_version (`:193-195`); no `--pagesize` string anywhere | Match (2048 default via mkbootimg.py) |

BootShim mismatches (pack-bootimg.py constants vs toml/BootShim.S/build_uefi.py): **0**
(harness-asserted, `BOOTSHIM_MISMATCHES=0`). Two non-mismatch notes:
(a) gzip mtime=0 in pack-bootimg (`:183-184`) vs sister Python `gzip.open` defaults in
`build_uefi.py:282` (`gzip.open` defaults) — deliberate reproducibility deviation, documented
in pack-bootimg.py:12; byte content of the payload is identical, only the gzip header mtime differs.
(b) `scripts/fd-build-windows8.sh:144,156-157` hardcodes `FD_BASE=0x9FC00000 FD_SIZE=0x300000
FD_BLOCKS=768` instead of reading the toml — currently equal (harness-asserted), drift risk
if a toml ever changes. pack-bootimg.py additionally prefers a prebuilt BootShim.bin but
catches stale geometry via the kernel-header check (`:160-166`).
Hakios BootShim.S additions (sec_log marker `BootShim.S:71-101,147`, XNUP payload copy to
0xF0000000 `:34-66,121-136`) are shared-file residue on BOTH boards' builds; with HakiShim
removed the payload copy is inert for Windows (CO §5 note c). Not an a71-vs-surya diff; not patched here.

## 4. SEC/PEI core PCDs vs memory map (FD 0x9FC00000 + 0x300000)
- `PcdFdBaseAddress`/`PcdFdSize` are NOT DSC-assigned in either chain (ArmPkg.dec defaults 0:
  `Mu_Basecore/ArmPkg/ArmPkg.dec:243,190`). They are set by the FDF mapping
  `BaseAddress=$(FD_BASE)|gArmTokenSpaceGuid.PcdFdBaseAddress`,
  `Size=$(FD_SIZE)|gArmTokenSpaceGuid.PcdFdSize` — identical lines in both plat FDFs
  (`a71.fdf:22-23`, `surya.fdf:22-23`; BlockSize 0x1000 :27, NumBlocks=$(FD_BLOCKS) :28).
  Values come from the build line: project `fd-build-windows8.sh:156`
  (`-D FD_BASE=0x9fc00000 -D FD_SIZE=0x300000 -D FD_BLOCKS=768`) =
  sister `build_uefi.py:227-232` from toml. FD window: [0x9FC00000, 0x9FF00000).
- Stack PCDs identical both boards: `PcdCPUCoresStackBase=0x9FF90000`
  (a71.dsc:73 / surya.dsc:46), `PcdCPUCorePrimaryStackSize=0x40000` (:74 / :47).
  Stack window [0x9FF90000, 0x9FFD0000) sits 0x90000 above FD end — no overlap.
- a71 MemoryMapLib corroborates the whole ladder (`a71Pkg/Library/MemoryMapLib/MemoryMapLib.c`):
  UEFI FD 0x9FC00000+0x300000 (:53) -> SEC Heap 0x9FF00000+0x8C000 (:54) -> CPU Vectors
  0x9FF8C000 (:55) -> MMU PageTables 0x9FF8D000+0x3000 (:56) -> UEFI Stack 0x9FF90000+0x40000
  (:57) -> DBI Dump 0x9FFD0000 (:58). Surya MemoryMapLib has the same FD/SECHeap/MMU/Stack
  ladder (surya MemoryMapLib.c:24-27); its DXE Heap/FV Region geometry differs (board DRAM) —
  not a DSC PCD, and the FD/stack-relevant ranges match.
- SEC consumption: `Sec.c:86` `BuildStackHob(PcdCPUCoresStackBase, PcdCPUCorePrimaryStackSize)`,
  `:173-174` cache-invalidate of stack + FD via `PcdFdBaseAddress/PcdFdSize`. SEC-phase libs are
  shared PrePi set (`SiliciumPkg.dsc.inc:344-349`); there is no separate PEI FV in either chain
  (SEC does memory-init internally), so no PEI-core PCD delta exists to sync.
- `PcdSystemMemoryBase=0x80000000` both (a71.dsc:68 / surya.dsc:41). Heap sizing is via
  MemoryMapLib regions (`Sec.c:62-80` locates "DXE Heap"), not PCDs — board-correct per board.
- GIC note (excluded lane, recorded for completeness): MooreaPkg sets only
  `PcdArmArchTimerSecIntrNum=17`/`IntrNum=18` (`MooreaPkg.dsc.inc:52-53`, BENIGN row in §1);
  Virt/Hyp are unset in both DSC chains (ArmPkg.dec generic defaults) and are owned by
  `patches/a71pkg-gic-timer-fix.patch` in the fd stack. This lane proposes no GIC hunk.

## 5. Patch: patches/a71pkg-perfect-mu.patch (1 hunk)
Single unified hunk on `Platforms/Samsung/a71Pkg/a71.dsc` removing the two SURYA-SYNC
hakios overrides (BootTimeOut block, ImageLargeAddressLoad block) with per-hunk boot-path
evidence comments. NEGATIVE sections (in patch header): GOP pins kept (A71-REQUIRED),
DebugPrint kept (DARWIN-LEFTOVER logging-only), SMBIOS/SOC kept, GIC excluded (fd stack),
DisplayReEnabler/FV excluded (DG lane), BootManagerLib source excluded (0 diffs remain
after windows-acpi).
Stack position: after `a71pkg-windows-acpi.patch` (harness: windows rc0 -> perfect-mu rc0
on tmp copies; post-apply synced PCDs == surya, non-synced differing PCDs unchanged).
OVERLAP (proven by harness, do not stack blind): these hunks restate
`patches/a71pkg-mu-sister-sync.patch` (CO rows 6-7). windows -> mu-sister rc0 ->
perfect-mu CONFLICTS (expected). Adopt exactly one: perfect-mu supersedes mu-sister-sync
(drop mu-sister-sync from the stack when adopting perfect-mu), or skip perfect-mu hunks
if mu-sister-sync is already in the stack. GIC anchor: `a71pkg-gic-timer-fix.patch`
anchors on the removed `PcdImageLargeAddressLoad|FALSE` line — refresh that anchor if
perfect-mu lands before gic; if gic lands first (current FD8 order) perfect-mu may need
fuzz on trailing context. Not integrated into any fd-build script by this lane; no build run.

## 6. Consolidated Mu patch roadmap (FD9/FD10 stack proposal)
Order proposed for a future FD9/FD10 integrated build stack (each lane owns its verdict;
this lane only sequences them):
1. `patches/a71pkg-windows-acpi.patch` — ACPI enable + removes SecLog/DeviceBootManagerLib/
   HakiShim (prerequisite for everything below; already in FD7/FD8 stack).
2. `patches/a71pkg-perfect-mu.patch` — SURYA-SYNC PCDs (this lane). SUPERSEDES
   `patches/a71pkg-mu-sister-sync.patch` (same two hunks); do not apply both.
   (Alternative: keep mu-sister-sync at step 2 and drop perfect-mu — identical DSC outcome.)
3. `patches/a71pkg-fv-trim.patch` — DisplayReEnablerDxe FDF packaging (DG lane, pending
   adjudication there; disjoint files from steps 1-2, applies pristine or post-windows).
4. xhci-UiApp (CX lane, pending) — no patch exists from this lane; XHCI host + UiApp are
   absent in both sisters (§2), so any such patch is new-device work, not a sister sync.
5. Existing fd-stack patches unchanged (memmap reserved series, gic-timer-fix with the
   anchor refresh noted in §5, moorea-fixed-acpi, merged DSDT).
Net effect if steps 1-2 adopted: a71 DSC chain differs from surya only by A71-REQUIRED
rows (GOP pins, SMBIOS/SOC strings) + DARWIN-LEFTOVER DebugPrint — i.e. perfect modulo
device-required and logging-only residue.

## 7. Harness: scripts/test-muperfect.py
Stdlib. Copies the DSC chain + FDFs + BootManager/BootShim/MemoryMapLib sources + tomls
to `tmp/phase-muperfect/harness/src` (original tree read-only, pre/post sha256 asserted),
re-parses with include expansion + conditional evaluation (TARGET=DEBUG,
ENABLE_SECUREBOOT=0), and asserts: total/verdict counts == fixture (69; 57/9/2/1) and the
canonical summary line in this audit; differing set+values == fixture; BootManager diffs
3 pristine / 0 post-windows; BootShim mismatches == 0 vs pack-bootimg.py + fd-build script;
SEC/FD/stack geometry; windows->perfect patch rc0 + post-apply synced==surya-only +
non-synced unchanged; mu-sister overlap conflict detected (OVERLAP-SKIP note); original
tree shas unchanged. If the Mu tree is absent it falls back to embedded fixture constants
(stated in its docstring/output) for counts and reports BLOCKED for file tests.
Seed: `--seed` flips PcdFdSize in the tmp surya copy (no `PcdFlashSize` symbol exists in
this tree; the FD-size PCD is PcdFdSize — see §1 note) -> table asserts FAIL, exit 1.
Logs: `logs/phase-muperfect-harness.log` (PASS), `logs/phase-muperfect-harness-seed.log`
(expected FAIL), `logs/phase-muperfect-gen.log` (raw parse dump), `logs/phase-muperfect-patch.log`.

## 8. Residuals / NOT proven (device-only unknowns)
- No device boot proof: every verdict above is host-side source evidence. GOP panel init
  on the Samsung DisplayDxe binary (the 4096x1080 QueryMode quirk, `a71.dsc:99-117`) can
  only be settled on hardware; surya's 0/0 is NOT evidence it would work on a71.
- Watchdog behavior under the shared WatchdogTimerDxe (timeout value/policy inside
  BdsDxe/DXE, §2) is untested on device; neither chain disables it in the BootManager libs.
- Timeout=3 and LargeAddressLoad=TRUE take effect only after a rebuild+bootimage pack;
  DxeCore preferred-base failures on a71 (the hakios sec_log anecdote) are unproven either way.
- FV headroom/compressed delta of the combined stack (steps 1-5) is DG/build-lane territory;
  this lane ran no build. FD8 FVMAIN had 1080 B free (FD8-REPORT.md) — any FD9 delta must fit or trim.
- BootShim hakios payload copy (§3) inert-for-Windows is an inference from HakiShim's absence,
  not a device observation.

