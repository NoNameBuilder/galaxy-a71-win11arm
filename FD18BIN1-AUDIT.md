# FD18BIN1 audit — FV/FFS module diff FD18 FD vs FD17 FD

Lane FD18BIN1. LIGHT: no builds, no device/flash, no QEMU. Python stdlib
only, `nice -n 10`, ≤45 s/run. Scratch only `tmp/phase-fd18bin1/`
(deleted at end; see Cleanup). Logs: `logs/phase-fd18bin1-*.log`.
Read-only on `out/`; img shas spot-checked before/after (identical,
hash re-asserted inside harness incl. after seed).

## Verdict

`FD18BIN-DELTA-NAMED` — FDs differ (expected: D1-D5 + gpu-v2 on FD17
base). Module sets/orders identical (97 inner GUIDs, 0 only-in either
side), 45 changed / 52 identical. Inner PE `.text` differs in **0**
modules: the 44 changed PE modules are `.text`-identical (43 carry an
11-byte D3/D4 descriptor-copy delta in `.data` plus build-path
`.rdata`/`.pdata` delta; 1 is pure build-path). The only code-different
item is the outer SEC TE (+84 B `.text` insertion, named D1/D2/D5 Sec.c
+ D3/D4 MemoryMapLib target), and the only no-PE delta is AcpiTables'
DSDT payload (gpu-v2, +95 B). DisplayDxe is byte-identical.
`UNKNOWN=0` under the criteria in Task 3.

Boot priority: SEC TE code delta first (named D-patch target, same
size), DxeCore `.text` unchanged (descriptor data only), DisplayDxe
unchanged (no DEPEX regression vs FD17).

## Task 1 — identities (MATCH vs audit tokens, no mismatch headline)

Extraction method (quoted from FD17BIN1-AUDIT.md, Task 1):
Android boot header v1, kernel size at img+8, kernel at offset 2048,
gzip via `zlib.decompressobj(31)` stopping at gzip EOF; plain =
464 B BootShim + 3145728 B FD; unused tail 388050 B (DTB) both sides.

| side | img size | img sha256 | kernel | FD size | FD sha256 |
|---|---|---|---|---|---|
| FD18 `out/Mu-hakios-fd18.img` | 1564672 | `981321046441cc57396c9d7c8743e624c9aba139efef1b8a871b74a6b46e4a41` | 1559353 | 3145728 | `e272a56637199fcdaab01320cd7f1da1f3d298661721479dcbcf9b95d83f97d4` |
| FD17 `out/Mu-hakios-fd17.img` | 1564672 | `f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56` | 1559184 | 3145728 | `1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c` |

BootShim sha256 both `3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd`.
FD18 img/FD match FD18BUILD1-AUDIT.md pins exactly; FD17 matches
FD17BIN1/FD17DESC1 pins. No mismatch. Same-size imgs (1564672 B
pad-class, both).

Inner FV (LZMA-decompressed): both len 9232392 B; FD18 sha
`accec0de1f46785cc652fda531397f90b9529f945c6e6eec382e5482eabeaf1b`,
FD17 sha `060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc`.
97 FFS both, types {0x02:8, 0x05:1, 0x07:82, 0x09:6} both, no PEI/PEIM
either side. GUID sets identical, GUID+name sequence order identical.

## Task 2 — method (FD17BIN1 reused, quoted)

Primary: FV/FFS header parse (stdlib), structures quoted in
FD17BIN1-AUDIT.md Task 2 from `PiFirmwareVolume.h` / `PiFirmwareFile.h`
(FV header FvLength@+0x20, Signature@+0x28=`_FVH`, HeaderLength@+0x30;
FFS header 24 B GUID, Type@+0x12, Size[3]@+0x14; SEC=0x03, DXE_CORE=0x05,
DRIVER=0x07, APPLICATION=0x09, FV_IMAGE=0x0B; section types PE32=0x10,
TE=0x12, DXE_DEPEX=0x13, USER_INTERFACE=0x15, RAW=0x19). Walk follows
FD17BIN1 harness (`scripts/test-fd17bin1.py`: outer FV at FD+0, inner FV
LZMA `FORMAT_ALONE` decompress of the FV_IMAGE GUID_DEFINED section,
inner walk base 8, UI-name from 0x15 sections). Corroboration: PE
section parse (`.text`/`.rdata`/`.data`/`.pdata`), printable strings
>=8 (ascii) and >=4 UTF-16, descriptor-table parse (72 B stride from
`SEC DEBUG/LOG\x00`), 4 KiB raw census.

Outer FV (both): 2 FFS. SEC `9AFFB503-E643-4141-8B90-17E8588B1D35`
type 0x03, 499640 B both @0x48; sections [0x18 VERSION_INFO 240 B
byte-identical, 0x12 TE 499368 B both]. FV_IMAGE
`9E21FD93-9C72-4C15-8C4B-E77F1DB2D792` type 0x0B (499712): FD18
1137564 B -> FD17 1137460 B (compressed-size consequence of AcpiTables
+96 B FFS, +104 B compressed).

Common 97: **45 changed, 52 identical**, 0 only-in-FD18, 0 only-in-FD17.
Changed = 44 PE modules (`.text` all identical) + AcpiTables (no-PE).
Identical 52 (45 PE incl. DisplayDxe, XhciDxe 98352 B, XhciPciEmulation
41266 B, ScmDxe/TzDxe; 7 type-0x02 no-PE; `ufpdevicefw`): AdcDxe,
BootLogo.bmp, ButtonsDxe, CPRDxe, ChargerExDxe, ChipInfoDxe, CipherDxe,
ClockDxe, CmdDbDxe, DALSYSDxe, DDRInfoDxe, DisplayDxe, EnvDxe,
FC510EE7-FFDC-11D4-BD41-0080C73C8881, GpiDxe, HALIOMMUDxe, HWIODxe,
HashDxe, I2CDxe, LimitsDxe, MassStorage.bmp, NoBootOS.bmp, NpaDxe,
PILDxe, PdcDxe, PlatformInfoDxe, PmicDxe, QcomChargerCfg.cfg,
QcomChargerDxeLA, RngDxe, RpmhDxe, SPMIDxe, ScmDxe, SdccDxe,
SecParti.cfg, ShmBridgeDxe, SmemDxe, TLMMDxe, TsensDxe, TzDxe, UFSDxe,
ULogDxe, UsbConfigDxe, UsbDeviceDxe, UsbMsdDxe, UsbPwrCtrlDxe,
UsbfnDwc3Dxe, Vib, XhciDxe, XhciPciEmulation, uefipil.cfg, ufpdevicefw.

Raw 4 KiB census (secondary): 768 blocks, **280 diff / 488 same,
1101611 diff bytes**. Inner strings >=8: FD18 10899, FD17 10896,
common 10836, only-FD18 63, only-FD17 60.

## Task 2 — changed-module grouping (boot priority)

| # | item | class | delta FD18 -> FD17 |
|---|---|---|---|
| 1 | Outer SEC TE (type 0x03, `9AFFB503…`, no UI name) | **code-different, named D-target** | FFS 499640->499640 B; TE 499368->499368 B, sha `7fbe1957…983153` -> `bf6aa25d…bc33c`; 29109 diff B; TE `.text` vsize 0x7bfc -> 0x7ba8 (**+84 B** insertion; FD17 bytes at TE+0x3000/0x5000/0x8000/0x9000 found in FD18 at +84, realigned at +0xa000); VERSION_INFO 240 B identical; normalized strings equal after D3-name mapping, delta w/o mapping = exactly the 5 D3 names FD18-only |
| 2 | DxeCore (`D6A2CB7F-…`, type 0x05, only core) | `.text`-identical, D3/D4-data + build-path | FFS 216112->216112 B; PE 216064->216064 B, sha `41f4fe3e…` -> `2b697399…`; `.text` identical, `.data` 11 diff B, `.rdata` 105 diff B |
| 3 | DisplayDxe (`4138022F-…`, type 0x07) | **identical** | FFS 323770->323770 B raw sha `337189074d181b2f…19e286` both; PE 323584 B sha `d4c6d9b0…c1dde6` both; DEPEX 126->126 B, same 7 GUIDs both sides (see row below) |
| 4 | AcpiTables (type 0x02, no PE, `7E374E25-…`) | **no-PE changed, named gpu-v2** | FFS 20482->20386 B (+96); only RAW DSDT section differs: 16422 B sha `b1ba38cf…82e19b7` -> 16327 B `801873ca…a23dc` (+95 B); other 8 payloads sha-identical both sides (SSDT 61 `b388c764…68079`, APIC 724, DBG2 348, FACP 276, FACS 64, GTDT 156, IORT 1921, PPTT 414) |
| 5 | Other 43 PE modules with descriptor copy (Group A1 below) | `.text`-identical, D3/D4-data + build-path | FFS+PE sizes all equal both sides; `.text` identical all; `.data` exactly 11 diff B each; `.rdata` 105..3112 diff B (RSDS/path; see Task 3), `.pdata` 0..178 where present |

### Group A — PE `.text` identical (44 modules, build-path class per FD17BIN1 criteria)

All 44: `.text` byte-identical, FFS and PE sizes equal both sides,
DEPEX/UI sections byte-identical (only PE32 section differs).
DxeCore (row 2) is in this group. Subclasses by `.data` descriptor
copy (a `SEC DEBUG/LOG\x00` descriptor-table copy linked into the
module):

- **A1 (43)**: `.data` differs by exactly **11 B** = 5 D3 name-suffix
  bytes (2 B per record × idx 5,8,10,12,16) + 1 B QTIMER length
  (idx 84) in the module's descriptor copy — measured, not inferred.
  Names: A71KeysDxe, AcpiPlatform, AcpiTableDxe, ArmCpuDxe, ArmGicDxe,
  ArmTimerDxe, BdsDxe, BootGraphicsResourceTableDxe,
  BootManagerMenuApp, CapsuleRuntimeDxe, ConPlatformDxe, ConSplitterDxe,
  DevicePathDxe, DiskIoDxe, DxeCore, EmbeddedMonotonicCounter,
  EnglishDxe, Fat, GraphicsConsoleDxe, HiiDatabase, MassStorage,
  MetronomeDxe, MsBootPolicy, PartitionDxe, PcdDxe, PrintDxe,
  RamManagerDxe, RealTimeClock, ResetSystemRuntimeDxe, RuntimeDxe,
  SecurityStubDxe, SetupBrowser, SimpleTextInOutSerial, SmBiosTableDxe,
  SmbiosDxe, StatusCodeHandlerRuntimeDxe, UFPLoader, UiApp, UsbBusDxe,
  UsbKbDxe, UsbMassStorageDxe, VariableRuntimeDxe, WatchdogTimer.
  Per-module PE sha prefixes (FD18/FD17) and `.rdata`/`.pdata` diff
  counts: `logs/phase-fd18bin1-probe.log` + `-probe2.log`.
- **A2 (1)**: ReportStatusCodeRouterRuntimeDxe — no descriptor copy;
  `.data` identical, `.rdata` 190 diff B only; normalized strings
  equal even without D3-name mapping (pure build-path).

### Group B — PE-different (`.text` differs)

**Inner PE modules: 0.** No inner module's PE `.text` differs.
The sole code-different item is the outer SEC TE (row 1; TE format,
not PE32): name `9AFFB503…` (SEC), FFS 499640 B both, TE 499368 B
both, TE sha `7fbe1957…` (FD18) vs `bf6aa25d…` (FD17), `.text` vsize
+84 B. AcpiTables (row 4) is no-PE, listed separately, not Group B.

### Expected D1-D5-affected modules flagged from names only

- **SEC** (outer type 0x03): flagged. Actual: code-different (row 1) —
  matches expectation (D1/D2/D5 patch `Sec.c`; D3/D4 patch
  `MemoryMapLib.c`, both linked into SEC).
- **Pei-class** (PEI/PEIM names): none present in either FD (types
  have no 0x01/0x06); nothing to flag.
- **DxeCore** (type 0x05): flagged. Actual: `.text` identical — its
  D3/D4 exposure is descriptor *data* only (11 B in `.data`), no code
  change. Name-based expectation of a DxeCore code delta is **not**
  borne out; actuals govern.

Evidence-based (not name-only): D3/D4 data exposure extends to
the 43 Group-A1 modules (descriptor copy, 11 B each); gpu-v2 exposure
is AcpiTables DSDT only. No other inner module changed.

### DisplayDxe row (expected unchanged — actuals confirm)

| field | FD18 | FD17 |
|---|---|---|
| FFS size / raw sha256 | 323770 / `337189074d181b2f0b635e7cbc629126efe48d5c77466f1e6b1dcd1ce119e286` | identical |
| PE size / sha256 | 323584 / `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` | identical |
| DEPEX size | 126 B | 126 B |
| DEPEX GUIDs (7) | 157A5C45-21B2-43C5-BA7C-822FEE5FE599, B0760469-970C-487A-A4B5-28DB7B45CEF1, 5BEF7C41-A560-435B-835B-3C3EBF2BD151, C1BFF82D-6C92-48FB-8355-C7FB4218A4EA, AD9AEC18-7BF0-4809-9E96-3012309F3DF7, B27AE8B1-3E10-4D07-AB5C-EB9A6DC6FA8F, 241AFAE6-885F-4F6C-A7EA-C28EAB79C3E5 | identical list |

## Task 3 — attribution (UNKNOWN criteria + count)

Criteria (stated): a changed item is **UNKNOWN** iff, after FD17BIN1
normalization (scratch-root replacement for `phase-fd18build1` /
`phase-fd17hakios1` / `phase-fd16build` / `/home/signalss/a71`,
`__DATE__`/`__TIME__` replacement, RSDS/LLD-PDB strings dropped), its
ascii>=8 + UTF-16>=4 string sets differ beyond the D3-name mapping
(`DRAM Above Kernel 2..5`->`DRAM Above Kernel`,
`DRAM Above Payload 2`->`DRAM Above Payload`); **or** its PE `.text`
differs while it is not the named SEC target; **or** (no-PE) a payload
section other than AcpiTables DSDT differs.

- **Build-path (+D3/D4 data) = 44 inner PE** (Group A). Mechanisms:
  (a) RSDS/PDB path: FD18 `…/tmp/phase-fd18build1/…` vs FD17
  `…/tmp/phase-fd17hakios1/…` (−1 char) + per-module RSDS GUID —
  every changed PE (`.rdata`; `.pdata` debug-RVA shifts where
  present, 0..178 B). (b) `SafeString.c` assert path (same root
  replacement) inside `.rdata` — first `.rdata` diff offset in the
  large-`.rdata`-diff modules (HiiDatabase 3112 B, DevicePathDxe
  2038 B, VariableRuntimeDxe 1712 B) is at that path string; unlike
  FD17-vs-FD16 there is **no** `.text` address-operand shift in any
  of the 44 (`.text` all identical). (c) Descriptor copy (A1 only):
  `.data` 11 B exactly = D3 name suffixes + D4 QTIMER length.
  Harness-asserted: all 44 normalized-equal (ascii8 + UTF-16) after
  D3 mapping; A2 equal without mapping.
- **Named D-code delta = outer SEC TE** (row 1). D1
  (`sec-heap-lookup-fix`), D2 (`silicbug1-d2-framebuffer-zero`, with
  FD18BUILD1's scratch `!EFI_ERROR` compile fix), D5
  (`silicbug1-d5-sec-deadloop`) target `Sec.c`; D3/D4 target
  `MemoryMapLib.c` — both linked into SEC. Evidence: `.text` vsize
  +84 B with +84 shift of following TE code realigning at section
  pad; VERSION_INFO identical; normalized strings equal after D3
  mapping. Limitation: byte-level split of the 29109 TE diff bytes
  among D1/D2/D5/D3/D4 is not attempted (insertion-shift cascade
  dominates); attribution is to the named SEC target as a whole.
- **Named gpu-v2 delta = AcpiTables DSDT** (row 4): patched DSDT
  16422 B `b1ba38cf…` (FD18BUILD1 pin) vs FD17 16327 B `801873ca…`;
  other 8 payloads identical. `AcpiPlatform`/`AcpiTableDxe` PE
  `.text` identical (both Group A1) — gpu-v2 touched AML payload
  only, not ACPI driver code.
- **Descriptor table** (in SEC TE `.data`, FD off 0xC070 both):
  89 rec both; FD18 sha `b3c605269ad0fc2710bd5d1d5bfab9cfd66edf80153362e3450997922f31d460`
  vs FD17 `71271130f2f56ee962eda908b85a7e7ec4c9ffcf9ea7e44e0229181da945e7eb`.
  By-index diff is exactly 6 records: idx5/8/10/12
  `DRAM Above Kernel`->`…2/3/4/5` and idx16 `DRAM Above Payload`->
  `…2` (name suffix only; addr/len per index unchanged), idx84
  QTIMER len `0x110000`->`0x100000` (addr `0x17C00000` unchanged).
  83 records byte-identical.
- **UNKNOWN=0**: 45 changed inner = 44 Group-A (build-path, 43 with
  named D3/D4 `.data` delta) + 1 named gpu-v2; outer SEC = named
  D-target code. No changed item meets the UNKNOWN criteria above.

## Task 4 — raw byte-diff census (secondary)

Raw FDs (3145728 B each): 768 4 KiB blocks, **280 diff / 488 same,
1101611 diff bytes** (LZMA cascade from the 45 changed modules + SEC
TE insertion shift; per-module census above is primary).

## Harness

`scripts/test-fd18bin1.py` (stdlib only, `nice -n 10`, ≤45 s): live
re-extract/re-hash both FDs read-only from `out/`; asserts pinned
img/FD/shim/inner/SEC-TE shas + kernel sizes, outer 2/2 with SEC
499640 + VERSION_INFO identical, inner 97/97 types/order/GUID-sets,
45 changed / 52 identical / 0 only-in, changed set exactly
44 PE + AcpiTables, size-differ exactly {AcpiTables 20482->20386},
DisplayDxe raw/PE byte-identical + DEPEX 126/126 same 7 GUIDs,
44 PE `.text` identical + `.data` 11/0 split + normalized
(ascii8+UTF16, D3-mapped) strings equal, DxeCore 216112/216064,
AcpiTables 9 payloads (DSDT per-side pin, other-8 common pins),
SEC TE vsize 0x7bfc/0x7ba8 +84 shift chunks + 29109 diff B +
normalized-equal, descriptor by-index diff exactly
{5,8,10,12,16,84}, T01-T07 absent (raw+inner), DXE Heap inner 43/43,
inner strings census (10899/10896, 63/60, 10836), raw 4 KiB census
(280 blocks, 1101611 bytes), audit tokens. `--seed`: flips DSDT sig
byte in a tmp copy of FD18 inner FV (`tmp/phase-fd18bin1/seed-inner.bin`,
removed by harness), payload-sha check must FAIL rc1, production img
re-hashed untouched. Exit 0/1/2.
Runs: `logs/phase-fd18bin1-harness.log` (PASS rc0),
`logs/phase-fd18bin1-seed.log` (FAIL rc1), post-cleanup
`logs/phase-fd18bin1-harness-postcleanup.log` (PASS rc0),
`logs/phase-fd18bin1-seed-postcleanup.log` (FAIL rc1).
Probe evidence: `logs/phase-fd18bin1-probe.log` … `probe4.log`.

## Cleanup

Scratch `tmp/phase-fd18bin1/` (probe scripts/logs) deleted after runs
and verified absent (`logs/phase-fd18bin1-cleanup.log`); harness
post-cleanup PASS and seed FAIL rc1 as tabled above; `out/` img shas
unchanged throughout. Probe scripts were scratch-only and are deleted
with the scratch dir; deliverables are ONLY this audit,
`scripts/test-fd18bin1.py`, `logs/phase-fd18bin1-*.log`.
