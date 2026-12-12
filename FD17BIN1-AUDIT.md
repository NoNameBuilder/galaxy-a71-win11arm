# FD17BIN1 audit — FV/FFS module diff FD17 FD vs FD16 FD (Step3 presort)

Lane FD17BIN1. LIGHT: no builds, no device/flash, no QEMU. Python stdlib
only. Scratch only `tmp/phase-fd17bin1/` (deleted at end; see Cleanup).
Logs: `logs/phase-fd17bin1-*.log`. Read-only on `out/`; img shas
spot-checked before/after harness runs (identical,
`logs/phase-fd17bin1-hash.log`).

## Verdict

`FD17BIN-DELTA-NAMED` — FDs differ (expected). Descriptor tables proven
identical (FD17DESC1: 89 desc, table sha `71271130…945e7eb` both), module
sets/orders identical (97 inner GUIDs), and the only non-build-path code
delta is one named tree delta: DisplayDxe DEPEX (FD17 hakios 7-GUID vs
FD16 feed 9-GUID, PE byte-identical). Every other changed module is
build-path/date/RSDS only (normalized strings equal, `UNKNOWN=0`).
Boot-priority order: SEC TE same size/path-only diff; DxeCore .text
identical; DisplayDxe dispatch gate differs in FD17's favour (see below).

## Task 1 — identities (MATCH vs audit tokens, no mismatch headline)

Extraction method (quoted from MEMMAP1/MEMMAPFD2/FD17DESC1):
Android boot header v1, kernel size at img+8, kernel at offset 2048,
gzip via `zlib.decompressobj(31)` stopping at gzip EOF; plain =
464 B BootShim + 3145728 B FD; unused tail 388050 B (DTB) both sides.

| side | img size | img sha256 | FD size | FD sha256 |
|---|---|---|---|---|
| FD17 `out/Mu-hakios-fd17.img` | 1564672 | `f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56` | 3145728 | `1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c` |
| FD16 `out/Mu-a71-boot16-fd16.img` | 1564672 | `daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a` | 3145728 | `1b12a6d27987ad483dff83df5a90605fbdcc35f3ae3d22e5251b506e6e6fe36d` |

BootShim sha256 both `3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd`.
Both match FD17HAKIOS1/FD16BUILD/FD17DESC1 tokens exactly. No mismatch.

## Task 2 — method actually used (FD2BIN1 reused, quoted)

Primary: FV/FFS header parse (stdlib), structures quoted from tree
headers in FD2BIN1-AUDIT.md: `PiFirmwareVolume.h:87-150`
(`EFI_FIRMWARE_VOLUME_HEADER`: FvLength@+0x20, Signature@+0x28=`_FVH`,
HeaderLength@+0x30, ExtHeaderOffset@+0x34; ext-header size @+16) and
`PiFirmwareFile.h:108-133` (`EFI_FFS_FILE_HEADER` 24 B: GUID,
Type@+0x12, Size[3]@+0x14; types SEC=0x03, DXE_CORE=0x05, DRIVER=0x07,
APPLICATION=0x09, FV_IMAGE=0x0B, FREEFORM=0x02) plus section types
(PE32=0x10, TE=0x12, DXE_DEPEX=0x13, USER_INTERFACE=0x15, RAW=0x19;
GUID_DEFINED DataOffset@+20). Walk follows FD2BIN1 harness
(`scripts/test-fd2bin1.py`: outer FV at FD+0, inner FV LZMA
`FORMAT_ALONE` decompress of the FV_IMAGE GUID_DEFINED section, inner
walk base 8, UI-name from 0x15 sections). Corroboration: PE section
parse (`.text`/`.rdata`/`.pdata`/debug RVA), printable strings
>=8 (ascii) and >=4 UTF-16, descriptor-table parse (72 B stride from
`SEC DEBUG/LOG\x00`, FD17DESC1 method), 4 KiB raw census.

Outer FV (both): 2 FFS. SEC `9AFFB503-E643-4141-8B90-17E8588B1D35`
type 0x03, 499640 B both @0x48; sections [0x18 VERSION_INFO 240 B
byte-identical, 0x12 TE 499368 B both]. FV_IMAGE
`9E21FD93-9C72-4C15-8C4B-E77F1DB2D792` type 0x0B @0x79000-ish
(499712): FD17 1137460 B -> FD16 1137365 B (compressed-size consequence
of inner size deltas below, +95 B).

Inner FV (LZMA-decompressed): both len 9232392 B; FD17 sha
`060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc`,
FD16 sha `a6a29c24b164fa028cc16e9bc598d7b296e624acda6e93ffc7ac6842f12bc270`.
**97 FFS both**, types {0x02:8, 0x05:1, 0x07:82, 0x09:6} both, no
PEI/PEIM either side. GUID sets identical, GUID+name sequence order
identical. Common 97: **45 changed, 52 identical**, 0 only-in-FD17,
0 only-in-FD16. Identical 52 = 43 prebuilt PE (peoff 0xe58; incl.
XhciDxe 98352 B, XhciPciEmulation 41266 B, ScmDxe/TzDxe byte-identical),
8 type-0x02 no-PE (incl. AcpiTables 20386 B, cfg/bmp payloads),
1 type-0x09 `ufpdevicefw` 443974 B (peoff 0x78, byte-identical).

Raw 4 KiB census (secondary cross-check): 768 blocks,
**287 diff / 481 same, 1133716 diff bytes**. Inner strings >=8:
FD17 10896, FD16 10903, common 10839, only-FD17 57, only-FD16 64
(only strings are PDB/SafeString paths + RSDS-fragment garbage).

## Task 2/3 — boot-priority rows (exact sizes both sides)

| # | item | class | delta FD17 -> FD16 |
|---|---|---|---|
| 1 | Outer SEC TE (type 0x03, `9AFFB503…`) | build-path-only | FFS 499640->499640 B; TE 499368->499368 B, sha `bf6aa25d…ec6bc33c` -> `c0dc86a0…4535e5`; 2105 diff bytes, normalized >=8 strings equal (287/287 sets); TE u32@+32 0xb8b8->0xb888 (+48 path shift); VERSION_INFO 240 B identical; descriptor table identical (89 rec, sha `71271130f2f56ee962eda908b85a7e7ec4c9ffcf9ea7e44e0229181da945e7eb` @FD 0xC070 both) |
| 2 | DxeCore (`D6A2CB7F-6A18-4E2F-B43B-9920A733700A`, type 0x05, only core) | build-path-only | FFS 216112->216112 B; PE 216064->216064 B; `.text` identical, `.data` identical, `.rdata` 3925 diff B + `.pdata` 275 diff B = PDB/RSDS/SafeString paths only (normalized strings equal) |
| 3 | DisplayDxe (`4138022F-06C7-4F79-9C94-7E33B511A4E7`, type 0x07) | hakios-tree DEPEX delta | FFS 323770->323806 B; PE 323584 B **byte-identical** (peoff 0xe58 prebuilt); DEPEX 126->162 B: FD16 adds 2 PUSH GUIDs `A966CC4F-EE6C-424D-A762-8ED3B5A4A501`, `47861DFF-556F-4269-9B28-062EC3ECB30D` (FD17 7 GUIDs, FD16 9) |
| 4 | 43 other source-built PE modules (A71KeysDxe, AcpiPlatform, AcpiTableDxe, ArmCpuDxe, ArmGicDxe, ArmTimerDxe, BdsDxe, BootGraphicsResourceTableDxe, BootManagerMenuApp, CapsuleRuntimeDxe, ConPlatformDxe, ConSplitterDxe, DevicePathDxe, DiskIoDxe, EmbeddedMonotonicCounter, EnglishDxe, Fat, GraphicsConsoleDxe, HiiDatabase, MassStorage, MetronomeDxe, MsBootPolicy, PartitionDxe, PcdDxe, PrintDxe, RamManagerDxe, RealTimeClock, ReportStatusCodeRouterRuntimeDxe, ResetSystemRuntimeDxe, RuntimeDxe, SecurityStubDxe, SetupBrowser, SimpleTextInOutSerial, SmBiosTableDxe, SmbiosDxe, StatusCodeHandlerRuntimeDxe, UFPLoader, UiApp, UsbBusDxe, UsbKbDxe, UsbMassStorageDxe, VariableRuntimeDxe, WatchdogTimer) | build-path-only (44 incl. row 2) | FFS sizes equal except SetupBrowser 162950->162438 B (row 5); DEPEX/UI/RAW sections all byte-identical, only PE32 section differs; normalized ascii>=8 + UTF-16 strings equal per module (harness-asserted) |
| 5 | SetupBrowser (in row 4) | build-path-only, size-crossing | PE 162816->162304 B; `.rdata` vsize 13328->13280 (+48 SafeString path, see Task 3) crosses 512 B raw alignment (13824 vs 13312 raw) => FFS +512 B in FD17; SizeOfImage unchanged 536576 both; `.text` 62 diff B (address operands) |

## Task 3 — attribution (UNKNOWN counted)

- **Build-path-only = 44 inner modules + outer SEC** (45 changed inner
  minus DisplayDxe; plus SEC TE). Mechanisms, strings-spotted per module:
  (a) PDB path in RSDS debug record: FD17
  `/home/signalss/galaxy-a71-win11arm/tmp/phase-fd17hakios1/uefi/Build/…/*.pdb`
  vs FD16 `/home/signalss/galaxy-a71-win11arm/tmp/phase-fd16build/uefi/Build/…/*.pdb`
  (+2 chars) and the per-module RSDS/LLD-PDB GUID (xxHash of path/content)
  — every changed PE (`.rdata` tail + `.pdata` shifts where present).
  (b) `SafeString.c` assert path: FD17
  `/home/signalss/galaxy-a71-win11arm/tmp/phase-fd17hakios1/UniXNU/out/feeds/mu_basecore-8f10084c/MdePkg/Library/BaseLib/SafeString.c`
  vs FD16 `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/…`
  (+48 B). In the 11 modules that reference strings after it
  (BdsDxe, BootManagerMenuApp, DevicePathDxe, Fat, HiiDatabase,
  MsBootPolicy, PcdDxe, SetupBrowser, SmbiosDxe, UiApp,
  VariableRuntimeDxe) this shifts downstream `.rdata` objects: debug
  RVA +0x30 and `.text` address-operand diffs of 26..180 B (no logic
  change: normalized strings equal, section sizes equal); the other
  33 PE-changed modules have `.text` byte-identical.
  (c) `__DATE__`/`__TIME__`: SEC TE FD17 `Dec 10 2026`/`21:24:31`
  vs FD16 `Dec 12 2026`/`13:12:30`; SmBiosTableDxe UTF-16
  `12/10/2026` vs `12/12/2026` (sole UTF-16 string diff anywhere).
  Evidence: harness asserts per-module normalized (root+date/time
  replaced, RSDS garbage dropped) ascii>=8 **and** UTF-16>=4 string
  sets equal for all 44, and SEC TE sets equal — zero residual
  textual delta.
- **Hakios-tree-base delta = 1** (row 3 DisplayDxe). Not one of the
  18 FD17HAKIOS1 mapping patches (none touches DisplayDxe DEPEX):
  hakios tree's DisplayDxe DEPEX is the 7-GUID form, feed tree's is
  9-GUID — same tree split FD2BIN1 recorded as orig(126 B) vs FD2
  (162 B), where the 2 extra GUIDs were shown publisher-less (only
  occurrence in any shipped binary is the DEPEX itself). Boot
  relevance: FD16's extra publisher-less DEPEX GUIDs gate DisplayDxe
  dispatch; FD17 (7-GUID, orig-identical form) removes that gate.
  PE identical, so this is a dispatch-list delta only, named not UNKNOWN.
- **Expected mapping convergence (18 applies, FD17HAKIOS1)**: the
  mapped deltas were applied to *both* trees (canonical stack on feed
  for FD16, same mapping on hakios for FD17), so mapped targets
  converging identical/text-identical is the expected outcome, proven:
  windows-acpi + moorea-fixed-acpi + merged9 DSDT step -> AcpiTables
  module **byte-identical** (20386 B; payloads SSDT 61
  `b388c764…68079`, DSDT 16327 `801873ca…a23dc`, APIC 724, DBG2 348,
  FACP 276, FACS 64, GTDT 156, IORT 1921, PPTT 414 — all 9 sha-equal
  both sides, no CSRT/MCFG); AcpiPlatform/AcpiTableDxe `.text`
  identical. memmap-msa/fwregions/reserved/reserved2 + memmap-heap-fix/
  heap2 -> descriptor table identical (above), DxeCore `.text`/`.data`
  identical, `DXE Heap\x00` inner count 43/43, `ArmArchTimerLib.c` in
  SEC TE 1/1. el3-cnt-enable -> SEC TE same size, normalized-equal
  (compiled in both per FD17HAKIOS1/FD16BUILD). gic-timer-fix ->
  ArmGicDxe/ArmTimerDxe `.text` identical. xhci-input + dwc3-host +
  DWC3 vendor step -> XhciDxe + XhciPciEmulation **byte-identical**.
  fv-trim-fix / mu-sister-sync -> module set (97) and order identical,
  no only-in modules either side. sec-dxe-trace EXCLUDED both:
  T01–T07 absent raw+inner in both FDs (harness-asserted).
- **UNKNOWN=0**: 45 changed inner modules = 44 build-path-only +
  1 named hakios-tree DEPEX delta; outer SEC = build-path/time only.

## Task 4 — raw byte-diff census (secondary)

Raw FDs (3145728 B each): 768 4 KiB blocks, **287 diff / 481 same,
1133716 diff bytes** (LZMA cascade from the 45 changed modules +
SEC TE path shift; per-module census above is the primary evidence —
inner-FV offset-wise byte diff is not used because the two
size-differing modules shift subsequent FFS offsets).

## Harness

`scripts/test-fd17bin1.py` (stdlib): live re-extract/re-hash both FDs
read-only from `out/`; asserts pinned img/FD/shim/inner/SEC-TE shas,
outer 2/2 with SEC 499640 + VERSION_INFO identical, inner 97/97
types/order/GUID-sets, 45 changed / 52 identical / 0 only-in,
size-differ exactly {DisplayDxe 323770->323806, SetupBrowser
162950->162438}, DxeCore 216112 PE 216064 `.text` identical,
DisplayDxe PE identical + DEPEX 126->162 (+2 GUIDs), 44 modules'
normalized ascii8+UTF16 strings equal, `.text`-diff set exactly the
11 SafeString-shift names (33 identical), AcpiTables+Xhci identical,
9 AcpiTables payload shas both sides, descriptor table 89 sha
`71271130…945e7eb` @0xC070 both, T01-T07 absent (raw+inner),
DXE Heap inner 43/43, inner strings census (10896/10903, 57/64,
10839), raw 4 KiB census (287 blocks, 1133716 bytes), audit tokens.
`--seed`: flips DSDT sig byte in a tmp copy of FD17 inner FV
(`tmp/phase-fd17bin1/seed-inner.bin`, removed by harness), payload-sha
check must FAIL rc1, production img re-hashed untouched. Exit 0/1/2.
Runs: `logs/phase-fd17bin1-harness.log` (PASS rc0),
`logs/phase-fd17bin1-seed.log` (FAIL rc1), post-cleanup
`logs/phase-fd17bin1-harness-postcleanup.log` (PASS rc0),
`logs/phase-fd17bin1-seed-postcleanup.log` (FAIL rc1).
Probe evidence: `logs/phase-fd17bin1-probe.log` … `probe4.log`.

## Cleanup

Scratch `tmp/phase-fd17bin1/` (probe scripts/logs) deleted after runs
and verified absent (`logs/phase-fd17bin1-cleanup.log`); harness
post-cleanup PASS and seed FAIL rc1 as tabled above; `out/` img shas
unchanged throughout (`logs/phase-fd17bin1-hash.log`). Probe scripts
were scratch-only and are deleted with the scratch dir; deliverables
are ONLY this audit, `scripts/test-fd17bin1.py`,
`logs/phase-fd17bin1-*.log`.
