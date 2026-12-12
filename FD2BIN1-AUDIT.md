# FD2BIN1 audit — binary/module diff, original-Hakios FD vs FD2-bisect FD

Lane FD2BIN1. LIGHT: no builds, no device/flash, no QEMU. Python stdlib only.
Scratch only `tmp/phase-fd2bin1/` (deleted at end; see Cleanup). Logs:
`logs/phase-fd2bin1-*.log`. Read-only on `out/`; img shas spot-checked
before/after harness runs (identical).

## Verdict

`FD2BIN-DELTA-NAMED` — FDs differ. Descriptor tables identical (MEMMAPFD2),
so every FD2-era boot difference is code/data delta named below. Top
boot-relevant delta: outer SEC TE code grew 360104->495272 B (R01:
FrameBufferSerialPortLib default pulls TimerLib+MemoryMapHelperLib into SEC);
DxeCore (type 0x05) likewise gained a MemoryMapLib descriptor-table copy +
TimerLib (R01). Only non-R01..R07 code delta: DisplayDxe FFS DEPEX gained
2 publisher-less GUIDs (PE byte-identical) — DisplayDxe dispatch gate.

## Task 1 — identities (MATCH vs audit tokens, no mismatch)

Extraction method (quoted from MEMMAP1/MEMMAPFD2 audits): Android boot
header v1, kernel size at img+8, kernel at offset 2048, gzip via
`zlib.decompressobj(31)` stopping at gzip EOF; plain = 464 B BootShim +
3145728 B FD; unused tail 388050 B (DTB) both sides.

| side | img size | img sha256 | FD size | FD sha256 |
|---|---|---|---|---|
| orig `out/Mu-hakios-orig.img` | 1488896 | `82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188` | 3145728 | `b908c66581218b2f500acc383b9b5a4d24cb557e60a9db745a8bd97f1ceec721` |
| FD2 `out/Mu-a71-boot-bisect.img` | 1517568 | `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` | 3145728 | `0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f` |

BootShim sha256 both `3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd`.
Both match MEMMAPFD2/MEMMAP1 tokens exactly. No headline mismatch.

## Task 2 — method actually used

Primary: FV/FFS header parse (stdlib), structures quoted from tree headers:
`PiFirmwareVolume.h:87-150` (`EFI_FIRMWARE_VOLUME_HEADER`: FvLength@+0x20,
Signature@+0x28=`_FVH`, HeaderLength@+0x30, ExtHeaderOffset@+0x34; ext-header
size @+16) and `PiFirmwareFile.h:108-133` (`EFI_FFS_FILE_HEADER` 24 B: GUID,
Type@+0x12, Size[3]@+0x14; types SEC=0x03, DXE_CORE=0x05, DRIVER=0x07,
APPLICATION=0x09, FV_IMAGE=0x0B, FREEFORM=0x02) plus section types
(PE32=0x10, TE=0x12, DXE_DEPEX=0x13, USER_INTERFACE=0x15, RAW=0x19;
GUID_DEFINED DataOffset@+20, lines 363-380). Walk pattern follows prior
project scripts `test-rtc513uefi.py` (inner-FV walk + LZMA `FORMAT_ALONE`
decompress) and `test-secassert.py` (outer-FV first-FFS/SEC-TE walk).
No invented parsers. Corroboration censuses (fallback method, also run):
printable strings >=8 chars (raw FD + decompressed inner FV), 4 KiB
differing-block census on raw FDs.

Raw 4 KiB census: 768 blocks, **388 diff / 380 same, 1269813 diff bytes**.
Raw-FD strings (mostly LZMA garbage, weak evidence): orig 504, FD2 516,
common 267, only-orig 237, only-FD2 249. Inner-FV strings (meaningful):
orig 10370, FD2 10586, common 10268, only-orig 102, only-FD2 318.

Outer FV (both sides, walk from FV header at FD+0): 2 FFS each, both changed.
SEC `9AFFB503-E643-4141-8B90-17E8588B1D35` type 0x03, 360376->495544 B;
sections [0x18 240 B identical, 0x12 TE 360104->495272 B changed].
FV_IMAGE `9E21FD93-9C72-4C15-8C4B-E77F1DB2D792` type 0x0B,
1064438->1091471 B @0x58000->0x79000; one GUID_DEFINED LZMA section.
TE sha256: orig `1338b760ce238630626eeec5a069950c8a3d776842cdf18ceb3d648425124b42`,
FD2 `451d762c609ccec8b4b2564012723c7025723c7ce4d047331d349f5853eea5f7`.

Inner FV (LZMA-decompressed): orig len 6664200 sha
`665ba6c76afb058b9873327ed6807b12a854fe709ed69b763b651ae4e0b1d8a6` (92 FFS);
FD2 len 8896520 sha `3e985b629a2aff01d41cb6fcb30763cd94b0eced5303856bf83137314f517c9c`
(94 FFS). Type counts orig {0x02:7, 0x05:1, 0x07:78, 0x09:6};
FD2 {0x02:8, 0x05:1, 0x07:80, 0x09:5}. **No PEI/PEIM (0x04/0x06) modules
either side**: boot chain is SEC TE -> DxeCore -> DXE drivers/apps.
"SecMain"/"PrePi" are not separate FFS modules (no UI names; `SecMain`
token 0x both FDs, `PrePiLib` string 1x both, inside SEC TE).

Guid sets: orig-only 1 (`64478724-56DA-44F8-A2D8-0ADCE48D4F4D` HakiShim);
FD2-only 3 (`7E374E25-8E01-4FEE-87F2-390C23C606CD` AcpiTables,
`9622E42C-8E38-4A08-9E8F-54F784652F6B` AcpiTableDxe,
`CB933912-DF8F-4305-B1F9-7B44FA11395C` AcpiPlatform); common 91:
**42 changed, 49 unchanged**. Unchanged 49 = prebuilt Qualcomm binaries
(41 PE with peoff 0xe58/3 sections, e.g. ScmDxe/TzDxe byte-identical),
7 RAW (cfg/bmp), 1 other. Changed 42 = source-built modules (orig PE
peoff 0x78) except DisplayDxe (prebuilt PE, DEPEX-only change).

## Task 4 — verdict table by boot priority (SEC/PEI/DXE-core first)

| # | item | side | delta | boot relevance |
|---|---|---|---|---|
| 1 | Outer SEC TE (type 0x03) | common-changed | 360104->495272 B; descriptor table byte-identical (71 rec, sha `74304252...9c1e` both, array off 0xB070->0xC070); FD2-only strings `ArmArchTimerLib.c`, `TimerFreq != 0` | earliest code; table proven identical, code growth is lib linkage (R01) |
| 2 | DxeCore (type 0x05, only core) | common-changed | FFS 189488->214576 B; PE .data +5120, gains `DXE Heap` descriptor record + `ArmArchTimerLib.c` strings | DXE dispatcher itself relinked (R01) |
| 3 | DisplayDxe (type 0x07) | common-changed | PE byte-identical (323584 B); DEPEX 126->162 B, +2 PUSH GUIDs `A966CC4F-EE6C-424D-A762-8ED3B5A4A501`, `47861DFF-556F-4269-9B28-062EC3ECB30D` | dispatch gate: publisher-less ordering deps => never dispatched in FD2 (UNKNOWN, see Task 3) |
| 4 | Early DXE drivers (PcdDxe, ArmCpuDxe, RuntimeDxe, SecurityStubDxe, WatchdogTimer, CapsuleRuntimeDxe, StatusCodeHandlerRuntimeDxe, VariableRuntimeDxe, EmbeddedMonotonicCounter, SimpleTextInOutSerial, ResetSystemRuntimeDxe, RealTimeClock, MetronomeDxe, PrintDxe, DevicePathDxe, ConPlatformDxe, ConSplitterDxe, GraphicsConsoleDxe, HiiDatabase, ArmGicDxe, ArmTimerDxe, DiskIoDxe, PartitionDxe, Fat, EnglishDxe) | common-changed (25) | PE grew ~+52..62 KB each; .data +~5120; `DXE Heap\x00` record 0->1; PE sections ->~105 | core DXE services relinked (R01); DEPEXes unchanged |
| 5 | BdsDxe (type 0x07) | common-changed | 415886->435342 B; loses hakios DeviceBootManager/HakiShim strings, gains Qcom PlatformBootManager/RFS strings; timer-lib strings gained | boot-option behavior swapped (R02+R01) |
| 6 | AcpiPlatform + AcpiTableDxe (type 0x07) | FD2-only | 71778 B / 96338 B; both also carry `DXE Heap` record (R01-linked) | install ACPI tables post-DxeCore (R05) |
| 7 | AcpiTables payload (type 0x02 FFS, 15310 B) | FD2-only | 9 RAW tables: SSDT 61, DSDT 11250, APIC 724, DBG2 348, FACP 276, FACS 64, GTDT 156, IORT 1921, PPTT 414; no CSRT/MCFG | data only (R03/R06/R07) |
| 8 | HakiShim (type 0x09 APPLICATION, 55348 B) | orig-only | absent in FD2; BdsDxe reference also gone (row 5) | BDS-launched app; no FD2 dispatch (R03/R04) |
| 9 | Remaining changed DXE/apps (UsbBusDxe, UsbKbDxe, UsbMassStorageDxe, A71KeysDxe, RamManagerDxe, SmbiosDxe, SmBiosTableDxe, BootGraphicsResourceTableDxe, SetupBrowser, BootManagerMenuApp, MsBootPolicy, UFPLoader, MassStorage, ReportStatusCodeRouterRuntimeDxe) | common-changed (14) | same R01 signature (.data +~5120, section count ->~105); BootManagerMenuApp also 24 B RAW section differs in 2 size-derived bytes | late DXE / apps (R01) |

## Task 3 — attribution (R01–R07 rows from HAKIOSDIFF-AUDIT; UNKNOWN counted)

- **R01 (SerialPortLib override dropped, default FrameBufferSerialPortLib)**:
  rows 1, 2, 4, 9 + SEC. Mechanism quoted from tree:
  `FrameBufferSerialPortLib.inf` LibraryClasses = ArmLib, BaseMemoryLib,
  CacheMaintenanceLib, **MemoryMapHelperLib, TimerLib**;
  `MemoryMapHelperLib.inf` requires **MemoryMapLib**; `SiliciumPkg.dsc.inc`
  DEBUG default SerialPortLib = FrameBufferSerialPortLib, and a71.dsc's
  SecLogSerialPortLib override is what R01 removes in FD2. Evidence in
  binaries: every changed source-built PE gains the 71-record descriptor
  table copy (.data +5120 ≈ 71x72=5112+pad; `DXE Heap\x00` count in inner
  FV orig 1 (BdsDxe only) -> FD2 42) and TimerLib objects
  (`ArmArchTimerLib.c` string FD2-only in SEC TE, DxeCore, BdsDxe).
  Sampled PE string diffs (DxeCore/MetronomeDxe): FD2-only = descriptor
  names + `ArmArchTimerLib.c`; orig-only = PDB path only.
  ReportStatusCodeRouterRuntimeDxe shows the section-count signature
  (25->105) without descriptor/timer strings (objects dead-stripped) —
  counted R01-family.
- **R02 (DeviceBootManagerLib swap)**: row 5 only. Orig BdsDxe strings
  `DeviceBootManager: HakiShim boot option: %r`,
  `DeviceBootManager: HakiShim %g not found in any FV` gone in FD2;
  FD2 gains `%a: Failed to Locate SCM Protocol!` + RFS-protection strings
  (Qcom PlatformBootManagerLib linked instead of a71 DeviceBootManagerLib).
- **R03/R04 (HakiShim component+FDF INF removed)**: row 8.
- **R05 (+R03 .dsc enable)**: row 6, FDF ACPI INF lines uncommented.
- **R03/R06/R07**: row 7. Orig has no AcpiTables module at all, so the
  AML/DSDT delta is whole-payload FD2-only (not per-table): DSDT 11250 B
  sha `10b8f8f5c6ffa6466dcc3da9c814fb17e7796a54969b201006d3bdd87b49648b`,
  SSDT 61 B `b388c764...8079`, APIC/DBG2/FACP/FACS/GTDT/IORT/PPTT fixed
  payloads (full shas pinned in harness). CSRT/MCFG absent (R06).
  FD2-REPORT v1-vs-v2 table diffs not attributed here (orig has none).
- **UNKNOWN = 2 groups**: (1) row 3 DisplayDxe DEPEX +2 GUIDs — stock
  9-GUID depex in FD2 tree vs 7-GUID in orig build; GUIDs publisher-less
  (only occurrence in any shipped binary is DisplayDxe DEPEX itself;
  record in `/home/signalss/a71/tmp/hunt43/verif-log.txt:328`). PE
  identical, so no R01 linkage. (2) Build-env strings inside changed
  PEs: PDB/feed paths (`tmp/phase-hakiosorig1/...` vs `tmp/phase-fd2/...`,
  `/home/signalss/a71/UniXNU/...`) and SEC timestamps (orig
  `Dec 10 2026`/`21:24:31` vs FD2 `Jan  1 1970`/`00:00:00`). Non-functional.

MemoryMapLib-adjacent check: SEC-resident descriptor table identical
(MEMMAPFD2: 71 desc, DXE Heap `0x97700000+0x04500000` pristine both);
FD2 additionally embeds a copy of the same table in 42 inner modules
via R01 linkage (row 2/4/6/9). No table *contents* delta anywhere.

## Harness

`scripts/test-fd2bin1.py` (stdlib): live re-extract/re-hash both FDs
read-only from `out/`; asserts pinned img/FD/shim/inner/SEC-TE shas,
outer 2/2, inner 92/94, GUID diffs, 42/49, DxeCore sizes, DisplayDxe
DEPEX 126->162 (+2 GUIDs, PE identical), DXE Heap counts 1/42,
ArmArchTimerLib.c SEC presence, descriptor-table identity, inner
strings census (10370/10586, 102/318, 10268), raw 4 KiB census
(388 blocks, 1269813 bytes), 9 AcpiTables payload shas, orig-no-AcpiTables,
audit tokens. `--seed`: flips DSDT sig byte in a tmp copy of FD2 inner
FV (`tmp/phase-fd2bin1/seed-inner.bin`, deleted by harness), payload-sha
check must FAIL rc1, production img re-hashed untouched. Exit 0/1/2.
Runs: `logs/phase-fd2bin1-harness.log` (PASS rc0),
`logs/phase-fd2bin1-seed.log` (FAIL rc1), cleanup-log section below.

## Cleanup

Scratch `tmp/phase-fd2bin1/` (analyze/probe scripts+logs) deleted after
runs and verified absent (`logs/phase-fd2bin1-cleanup.log`); harness
re-run post-cleanup PASS (`logs/phase-fd2bin1-harness-postclean.log`),
seed post-cleanup FAIL rc1 (`logs/phase-fd2bin1-seed-postclean.log`);
`out/` img shas unchanged throughout.
