# R01TRACE audit — HAKIOSDIFF R01 early-capable delta deep trace

Host-only static + binary. No device ops, no Mu edits, no git ops.
Scratch only `tmp/phase-r01trace/` (deleted at end). Live tree
`/home/signalss/a71/uefi` read-only. Artifacts read-only:
`out/SILICIUM_UEFI-windows2.fd` (FD2, sha256 `0c30ac8a…82f`, 3145728 B;
the FD named by `FD2-REPORT.md` — bisect image
`out/Mu-a71-boot-bisect.img` is the ANDROID!-packaged form, sha
`c4ff708b…5c82`, 1517568 B, no raw FV in it, so the token layer is
read from `windows2.fd`) and `out/SILICIUM_UEFI-windows10.fd` (FD10,
sha256 `11e99730…1dd`, 3145728 B).
Inputs: `HAKIOSDIFF-AUDIT.md` row R01 + FD2-fails-same section,
`BISECT-PROTOCOL.md` classes A/B/C, `acpi/GAP529-AUDIT.md` (all three
Length asserts modelled-dead on FD10; hang ≠ Length leading),
`acpi/DXESEQ-AUDIT.md` §1–§2, `acpi/DXEPOST-AUDIT.md` AP1–AP8,
`acpi/R0911TRACE-AUDIT.md` (sibling path-B lane).
Logs: `logs/phase-r01trace-*.log`.

## 1. R01 verbatim — pristine vs our FD2-era token

| | Verbatim |
|---|---|
| Pristine | `Platforms/Samsung/a71Pkg/a71.dsc:133` (live tree, byte-identical to clone per HAKIOSDIFF): `  SerialPortLib\|a71Pkg/Library/SecLogSerialPortLib/SecLogSerialPortLib.inf`, under comment `:130–132` `# Debug output: append the EDK2 log to Samsung's sec_log (read /proc/last_kmsg).` |
| Our FD2 token | `patches/a71pkg-windows-acpi.patch:7–14`: that DSC line (and its comment) deleted, replaced by `  # Windows variant (phase 3): SecLogSerialPortLib and DeviceBootManagerLib` / `  # overrides removed — SecLog is the UniXNU/sec_log debug channel and` / `  # DeviceBootManagerLib only registered HakiShim first. Defaults from` / `  # SiliciumPkg.dsc.inc apply, as on a52q/surya.` (patch also carries R02–R05 in the same file) |
| Effective build token | DSC library-class resolution falls through to `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:161–167`: `!if $(TARGET) == DEBUG` → `SerialPortLib\|SiliciumPkg/Library/FrameBufferSerialPortLib/FrameBufferSerialPortLib.inf` + `DebugLib\|MdePkg/Library/BaseDebugLibSerialPort/BaseDebugLibSerialPort.inf`; `!else` → `BaseSerialPortLibNull` + `BaseDebugLibNull`. FD builds are DEBUG (`scripts/fd-build-windows10.sh:214` `-b "${FD_BUILD_TYPE:-DEBUG}"`; FD2 script same), so the DEBUG branch is the shipped one. |

Class in plain words: **a library override dropped** (HAKIOSDIFF row
R01) — not an FFS module dropped/added, no descriptor, no PCD value
change. One [LibraryClasses] token removed in `a71.dsc`; every module
that consumes `SerialPortLib`/`DebugLib` silently re-links against a
different implementation in every FD from FD2 on.

What the swap changes (both `LIBRARY_CLASS = SerialPortLib`, `MODULE_TYPE = BASE`):

- Pristine `SecLogSerialPortLib.c`: `SerialPortWrite` appends to
  Samsung sec_log buffer `0xA1600000` (+2 MiB, header 0x10) **only if**
  magic at +4 equals `0x4D474F4CU` (`"LOGM"`); otherwise returns 0
  silently. `SerialPortInitialize` returns SUCCESS. No screen output.
- Replacement `FrameBufferSerialPortLib.c`: `SerialPortWrite` locates
  `"Display Reserved"` (`0x9C000000+0x01800000`, Reserv,
  `MemoryMapLib.c:50`) via `LocateMemoryRegionByName`, draws glyphs
  (`Font.h` `GLYPH_FONT`, 5×12) at a cursor stored in the last 8 bytes
  of that region (`GetFbPositions`), `MicroSecondDelay(10000)` per
  newline (`PcdFrameBufferDelay|10000`, `SiliciumPkg.dsc.inc:97`;
  `PcdFrameBufferWidth|1080`/`Height|2400`/`ColorDepth|32`,
  `a71.dsc:88–90`), whole-region `ZeroMem` on wrap, and
  `WriteBackInvalidateDataCacheRange(FbBase, FbLength)` on every call.
  `SerialPortInitialize` also returns SUCCESS immediately (no HW init).

## 2. Execution timing — first execution vs SEC heap → GCD → AP1–8

R01 is linkage-wide, not a driver: `SerialPortLib` is a BASE library
class resolved per-module at build time. It is present in SEC
(`Sec.inf` [LibraryClasses] lists `DebugLib` and `SerialPortLib`
explicitly), in DxeCore, and in every DXE module using the DSC-default
`BaseDebugLibSerialPort`. `DebugPrintMarker` gates on
`PcdDebugPrintErrorLevel|0x80000040` (ERROR+INFO only, `a71.dsc:43`)
before calling `SerialPortWrite` — suppressed levels never reach it.

Ordered chain (Sec.c live lines; DxeMain/Gcd.c FD10 lines per DXESEQ):

| # | Step | R01 executes? |
|---|---|---|
| S2 | `SecMain`: `PlatformInitialize()` Sec.c:100 → `Status = SerialPortInitialize()` :104 | Linked in SEC; constructor/write are no-ops returning SUCCESS/0 for both impls — nothing observable |
| S3 | `PrintFirmwareVersion()` :110 (Sec.c:46–49, WARN) | **No write**: WARN & mask 0x80000040 → `DebugPrintMarker` returns before `SerialPortWrite`. (Its `ClearFrameBuffer` zeroing of Display Reserved does run — cursor starts zeroed, §4) |
| S5 | `InitializeMemory()` :118 → heap lookup Sec.c:62–63 `LocateMemoryRegionByName ("DXE Heap", …)`; success silent, miss → ERROR Sec.c:71 + return :119–121 | On FD2/FD10 the lookup succeeds (pristine name present FD2; R18-restored FD10) → no DEBUG line, no write. Only an ERROR/ASSERT here would execute R01 code — and that print is itself via R01 |
| S6–S9 | `MemoryPeim` :80, `BuildCpuHob` :124, `ProcessLibraryConstructorList` :136, `DecompressFirstFv` :145, `LoadDxeCoreFromFv` :152 | Library constructors run (`BaseDebugLibSerialPortConstructor` → `SerialPortInitialize`, SUCCESS); success path prints nothing visible |
| D3 | `DxeMain:275 CoreInitializeMemoryServices` → Gcd.c prints :2785–2786 (FD10 numbering; binary `:2512–2513` asserts at `:2518`) | **First visible executions on the success path**: the two INFO lines `CoreInitializeMemoryServices:` and `  BaseAddress - 0x… Length - 0x… MinimalMemorySizeNeeded - 0x…` are written character-by-character through FrameBuffer `SerialPortWrite` — before the following `ASSERT (Length >= …)` is evaluated/printed |
| D4–D7 | `MemoryProfileInit` :277 → `CoreInitializeGcdServices` priming :297 (silent) → `DxeMain: MemoryBaseAddress=…` :329–335 | Every INFO/ERROR `DEBUG()` in DxeCore routes through R01 code |
| D11→AP1–8 | `CoreInitializeMemoryProtection` :475 register → `CoreDispatcher` :550 → AP1 PcdDxe, AP2 EnvDxe, AP3 ReportStatusCodeRouterRuntimeDxe, AP4 StatusCodeHandlerRuntimeDxe, AP5 RuntimeDxe, AP6 ArmCpuDxe, AP7 ArmGicDxe, AP8 MetronomeDxe (DXEPOST) | R01 code is linked into DxeCore (pre-AP1) and into each AP driver; the MemProt `:529` notify fires inside AP6's install — its ASSERT line, if any, is also printed via R01 |

Timing verdict: **early-capable is exact in linkage, gated in
execution.** R01's code exists in the SEC module before the DXE-Heap
line and could execute there on the first non-suppressed ERROR/ASSERT,
and it executes unconditionally as part of printing the GCD
predecessor lines in DxeCore — i.e. before any AP1–AP8 driver runs.
Unlike R03/R04 (HakiShim, `UEFI_APPLICATION`, BDS-launched
post-DxeCore), R02 (BDS) and R05–R07 (DXE drivers/payloads dispatched
or read only after DxeCore init), R01 is the only ≤FD2 patch row whose
code runs on the SEC→GCD path itself.

## 3. Binary evidence — windows2.fd (FD2) vs windows10.fd (FD10)

Two layers: RAW `.fd` bytes (outer FV; SEC FFS uncompressed) and
INNER FVMAIN blob after FORMAT_ALONE LZMA decompression of the
FV_IMAGE (`9E21FD93-…`) GUIDED section (`EE4E5898-…`). Harness
`scripts/test-r01trace.py` asserts every cell live.

| Token | FD2 `windows2.fd` | FD10 `windows10.fd` | Verdict |
|---|---|---|---|
| Glyph seq `GLYPH_FONT[1..2]` LE64 (`0x0842108000020084`,`0x0005294000000000`) — FrameBuffer-only table | raw 1; inner **42**, first @`0x1c534` | raw 1; inner **43**, first @`0x1c534` | **Present both — identical mechanism**, +1 instance FD10 |
| `Display Reserved` | raw 2 @`0xa8e8`; inner 85, first @`0x1dacc` | raw 2 @`0xa8e8`; inner 87, first @`0x1dacc` | Present both, same first offsets |
| `Display_Reserved` | raw 1; inner 42 @`0x1dab4` | raw 1; inner 43 @`0x1dab4` | Present both, +1 inner FD10 |
| `LOGM` string (SecLog magic `"LOGM"` / `0x4D474F4C`) | raw 0, inner 0 | raw 0, inner 0 | **Absent both** — SecLog impl not linked in either FD |
| `DXE Heap` raw | 3 (lookup lit @`0xa810`, descriptor @`0xc340`, …) | 3 (lookup @`0xa810`, descriptor @`0xc850`, …) | Present both (range diverged by R09/R11/R18 — sibling lane, not R01) |
| `Project Silicium` (SEC banner, raw only) | 1 @`0xb368` | 1 @`0xb368` | Identical |
| `(*Length & 0xFFF) == 0` / `MemoryProtectionSupport.c` | inner 1 @`0x1e314` / @`0x1dcc4` | inner 1 @`0x1e314` / @`0x1dcc4` | Identical (DxeCore assert literals) |
| `Length >= MinimalMemorySizeNeeded` | inner 1 @`0x1dbc4` | inner 1 @`0x1dbc4` | Identical |
| Inner blob size | 8896520 B | 9093128 B | Diverged (FD3+ stack growth; not an R01 token) |

Reading: the glyph table exists only in `FrameBufferSerialPortLib`;
42 (FD2) / 43 (FD10) inner instances = one per inner module linking
the library, DxeCore included (first glyph @`0x1c534` and first
`Display Reserved` @`0x1dacc` sit in the same leading inner region as
the DxeCore assert literals @`0x1dbc4–0x1e314`). The +1 FD10 instance
tracks the extra inner module (UiApp, R17-era growth) — the R01
*mechanism* is byte-identical in kind across FD2→FD10. A single
LE32 `0xA1600000` hit per inner blob (shifted parallel offsets) is a
descriptor-address field coincidence, not SecLog linkage: no `LOGM`
string/magic-compare and the FrameBuffer table is pervasive.

→ **Token same at FD2 and FD10** (FrameBuffer-linked, SecLog absent
in both). R01 entered at FD2 and never changed afterwards; it cannot
discriminate an FD10-only hang by itself.

## 4. Failure mode IF FD2 outcome class A (same hang as FD10)

Class A by definition (BISECT-PROTOCOL): the FD2 photo's last line is
one of the two FD10 Length-assert texts. Exact literals (binary
immediates per GAP529 §5; protocol's `Gcd.c(2791)` is FD10-tree source
numbering — shipped code prints 2518):

| Variant | Last screen line (exact) | Predecessor DEBUG lines (all printed via R01 FrameBuffer writer) |
|---|---|---|
| GCD | `ASSERT [DxeCore] Gcd.c(2518): Length >= MinimalMemorySizeNeeded` | `CoreInitializeMemoryServices:` then `  BaseAddress - 0x<BASE> Length - 0x<LENGTH> MinimalMemorySizeNeeded - 0x<MIN>` (format literal `  BaseAddress - 0x%lx Length - 0x%lx MinimalMemorySizeNeeded - 0x%lx` in inner blob @`0x221bc` both FDs). No AP1–AP8 line can precede (dispatch starts DxeMain:550) |
| MemProt `:529` | `ASSERT [DxeCore] MemoryProtectionSupport.c(529): (*Length & 0xFFF) == 0` | `DxeMain: MemoryBaseAddress=0x… MemoryLength=0x…` above, then AP6: `Loading driver B8D9777E-…`, `Loading driver at 0x… EntryPoint=0x…`, `InstallProtocolInterface: <CpuArch GUID> …` (notify fires inside ArmCpuDxe install) |

Discriminators / honesty constraints:

- An R01-*internal* hang (stuck inside `SerialPortWrite`: glyph loop,
  `MicroSecondDelay(10000)` busy-wait on CNTVCT, 24 MiB cache flush)
  cannot produce either line above — the ASSERT text is itself printed
  through the same writer, so a hang inside it freezes mid-line or
  after the last complete predecessor line with **no** ASSERT:
  that photo is class **C**, last line e.g. `CoreInitializeMemoryServices:`
  / the `BaseAddress …` line, or a partial glyph row. Class A
  therefore does **not** support an R01-internal deadloop.
- For R01 to cause class A it would need a write-side effect on the
  values asserted. Modelled surface is nil: `SerialPortWrite` writes
  only pixels + cursor (last 8 B of Display Reserved) inside the
  Reserv region `0x9C000000+0x01800000`, zeroes at most
  1080×2400×4 = 10368000 B of that 24 MiB region on wrap, flushes the
  same region, and polls the free-running counter. It touches no
  GCD/EFI-map/HOB structure, allocates nothing, and
  `LocateMemoryRegionByName` only reads the static descriptor table.
  The one wild-write sub-case — garbage cursor X/Y at region tail
  making `Pixels` escape the region — is precluded on the boot path:
  SEC `ClearFrameBuffer` zeroes Display Reserved before the first
  gated print, and wrap/newline resets bounds-check X/Y.
- GAP529 §5 stands over both FDs (assert literals/offsets identical
  above): all three Length asserts are modelled-unreachable, so even
  a class-A FD2 photo does not prove a Length value fired. Live
  explanations stay: paraphrase/non-assert deadloop, EnvDxe (AP2,
  binary-only) corrupting live GCD state, arbitrary corruption, or a
  pristine-base/build-environment delta (HAKIOSDIFF FD2-fails-same
  tail; no stage-0 pristine build exists).

Fix sketch (spec only, 1 line — coordinator owns patches): in
`a71.dsc` [LibraryClasses], restore the pristine token verbatim —
`SerialPortLib|a71Pkg/Library/SecLogSerialPortLib/SecLogSerialPortLib.inf`
(re-add exactly the line patch `a71pkg-windows-acpi.patch` deletes;
keep the DEBUG `BaseDebugLibSerialPort` default). Caveat for the
owner: on-screen DEBUG then goes dark (SecLog writes only the
`0xA1600000` sec_log buffer when the `LOGM` magic is present, else
silent) — the photo protocol would need the sec_log readout instead.

## 5. Rank — R01 vs R09/R11, by photo outcome

| Photo outcome | R01 rank | R09/R11 rank | Decision |
|---|---|---|---|
| **A — FD2 fails same** | **#1 patch-stack suspect ≤FD2** (only early-capable row; R03/R04 post-DxeCore BDS app, R02 BDS, R05–R07 post-init) — but mechanism-weak per §4, co-suspects outside the patch stack lead in absolute terms | Exonerated for the FD2 hang (absent at FD2; pristine heap name present) | Test R01-revert build only as a discriminator; a still-class-A result exonerates R01 and points at GAP529 residuals / pristine base |
| **B — FD2 passes** (`DxeMain: MemoryBaseAddress=…` present) | **Excluded** — present and identical-token in passing FD2 (§3); cannot explain an FD10-only hang | **#1** (R09+R11 residual shrink; R09 direct SEC-miss is FD3–FD9-only and dead in FD10 post-R18, sizing residual via R11 tail `0x9A917000+0x12E9000`) — per `acpi/R0911TRACE-AUDIT.md`, then R12, then R14 | Follow R0911TRACE lane; R01 needs no further work on this branch |
| **C — different text** | Live only if last line is a frozen R01-printed predecessor with no ASSERT (§4), or `Failed to Locate "DXE Heap" Memory Region!` (that one is R09-mode, unexpected on FD2 — report verbatim) | Map by last line per BISECT-PROTOCOL Stage 3 | Transcribe verbatim first, rank after |

## 6. Harness

`scripts/test-r01trace.py` (stdlib): FD2/FD10 sha256+size pins,
RAW+INNER token counts/offsets from §3 (glyph seq, Display pair,
`LOGM` absence, assert literals, SEC banner), patch-body tokens,
live-tree tokens (`a71.dsc:133` pristine line,
`SiliciumPkg.dsc.inc` DEBUG/Lib defaults, `Sec.inf` class, SecLog
magic, FrameBuffer locate), Sec.c call order
(`SerialPortInitialize` :104 < `PrintFirmwareVersion` :110 <
`InitializeMemory` :118) and heap-fail literal.
Seed `--seed`: copies `windows10.fd` to
`tmp/phase-r01trace/seed-windows10.fd`, flips the first raw
`Display Reserved` byte (@`0xa8e8`), seeded verify must FAIL rc1
(sha + raw count), production FD untouched, seed copy removed.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-r01trace.py` | PASS (rc0), pre-cleanup | `logs/phase-r01trace-harness.log` |
| `python3 scripts/test-r01trace.py --seed` | FAIL as required (rc1) | `logs/phase-r01trace-seed.log` |
| post-cleanup rerun | PASS (rc0) | `logs/phase-r01trace-harness-postclean.log` |

Evidence: `logs/phase-r01trace-inventory.log` (raw+inner counts,
shas, decompress geometry).

## Cleanup

Scratch only `tmp/phase-r01trace/`; deleted before finish, verified
absent (`logs/phase-r01trace-cleanup.log`), harness re-run PASS
post-cleanup. No other paths written besides this audit,
`scripts/test-r01trace.py`, and `logs/phase-r01trace-*.log`.
