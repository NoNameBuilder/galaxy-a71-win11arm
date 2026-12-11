# ASSERTSCAN-AUDIT — binary Length-assert scan FD10/FD11 (ASSERTSCAN lane)

Host-only binary parsing. No device ops, no build, no git. Scratch was
`tmp/phase-assertscan/` only, deleted at lane end (harness re-PASSes
post-cleanup, see `logs/phase-assertscan-harness.log`).

## Verdict

Binary evidence **corroborates GCD-AUDIT ranking exactly**. Of 1377
inner-FV Length strings in FD10, exactly **two** are non-boilerplate
DxeCore assert expressions, and both are the GCD lane's #1/#4:

1. `(*Length & 0xFFF) == 0` — `MemoryProtectionSupport.c:529` (prime
   candidate by elimination; MEMPROT lane owns the source deep-dive).
2. `Length >= MinimalMemorySizeNeeded` — `Gcd.c:2791` (FD10 tree).

Neither is reachable on modelled FD10 inputs (GCD numbers cited in
§5, not recomputed). `Length != 0` (GCD #2/#3) has **zero**
word-boundary occurrences in the FD10 `DxeCore` image — it cannot be
the screen text. FD11 adds **no** new DxeCore Length asserts (only
XhciDxe/XhciPciEmulation BaseLib boilerplate + one XhciDxe DEBUG line).

## 1. Method (two layers — raw scan alone is blind)

`out/SILICIUM_UEFI-windows10.fd` (3145728 B, sha256 `11e99730...dd`,
per FD10-REPORT.md) outer FV holds 2 FFS: SEC `9AFFB503-...` (499640 B,
uncompressed) and FV_IMAGE `9E21FD93-...` (1107423 B) whose GUIDED
section (EE4E5898, FORMAT_ALONE LZMA) compresses the whole inner
FVMAIN (9093128 B blob, 95 FFS). A raw `.fd` scan therefore sees SEC
strings only; every DxeCore string lives in the decompressed blob.
Both layers scanned byte-wise (stdlib `re` over bytes: ASCII runs
`[ -~]{4,}` + UTF-16LE runs `(?:[ -~]\x00){4,}`, case-insensitive
`length`), FV/FFS parsing reusing the `scripts/test-fd10fv.py`
patterns read-only (`decompress_inner`, `walk_ffs`, UI section 0x15
names). Offsets below are absolute **blob** offsets (FD10); FFS-relative
in parentheses. Full hit dump: `logs/phase-assertscan-scan.log` (pass 1),
classification + diff: `logs/phase-assertscan-scan2.log` (pass 2).

Layer counts (FD10 / FD11): RAW 12 / 12 ASCII hits, 0 UTF-16, **all
inside the SEC FFS**; INNER 1377 / 1420 ASCII hits, **0 UTF-16 hits on
either layer in either FD** (EDK2 ASSERT literals are CHAR8; UTF-16
Length strings do not exist in these images). Inner unique
(module,string) assert-like pairs (comparison op present, no `%`
format): 1145 — dominated by ~15 BaseLib expressions recopied into
nearly every driver.

## 2. Hit table

### RAW layer (FD10 = FD11): 12 hits, SEC FFS only (`9AFFB503-E643-4141-8B90-17E8588B1D35`, fd offset 72, 499640 B)

| fd off | string | class |
|---|---|---|
| 0xa840 | `Length < _gPcd_FixedAtBuild_PcdMaximumAsciiStringLength` | SafeString boilerplate |
| 0xac50 | `SectionLength != 0` | FwVol boilerplate (not word `Length`) |
| 0xac68 | `(Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)SourceBuffer)` | overflow boilerplate |
| 0xaca8 | `(Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)Buffer)` | overflow boilerplate |
| 0xad38 | `(((Length) & ((sizeof (Value)) - 1U)) == 0U)` | align boilerplate |
| 0xadf0 | `Length <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)Buffer + 1)` | overflow boilerplate |
| 0xb050 | `(DestMax <= (_gPcd_FixedAtBuild_PcdMaximumAsciiStringLength))` | SafeString boilerplate |
| 0xb590 | `(Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)DestinationBuffer)` | overflow boilerplate |
| 0xb5e0 | `(((MemoryAllocationModule) & ((0x00001000) - 1U)) == 0U) && (((ModuleLength) & ((0x00001000) - 1U)) == 0U)` | PrePi boilerplate |
| 0xb650 | `(((BaseAddress) & ((0x00001000) - 1U)) == 0U) && (((Length) & ((0x00001000) - 1U)) == 0U)` | PrePi boilerplate |
| 0xb710 | `(AsciiStrnLenS (Format, (_gPcd_FixedAtBuild_PcdMaximumAsciiStringLength) + 1) <= (_gPcd_FixedAtBuild_PcdMaximumAsciiStringLength))` | SafeString boilerplate |
| 0xb840 | `%a RegionStart: 0x%llx or RegionLength: 0x%llx are not page aligned!` | **DEBUG format, not ASSERT** (ArmMmuLib via SEC) |

SEC phase + non-DxeCore module token: all 12 ruled out for the
"DxeCore + Length after DXE Heap" paraphrase.

### INNER layer, DxeCore FFS (`D6A2CB7F-6A18-4E2F-B43B-9920A733700A`, blob 0x510, 216112 B) — complete assert-like Length set (10)

| blob off (FFS+) | string | class |
|---|---|---|
| 0x1dbc4 (+0x1d6b4) | `Length >= MinimalMemorySizeNeeded` | **candidate #2** (§3) |
| 0x1e314 (+0x1de04) | `(*Length & 0xFFF) == 0` | **candidate #1** (§3) |
| 0x1e36c (+0x1de5c) | `(Length & 0x1) == 0` | candidate #3, BaseLib (§3) |
| 0x1e4f4 | `(Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)SourceBuffer)` | overflow boilerplate |
| 0x1e534 | `(Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)Buffer)` | overflow boilerplate |
| 0x1e5d4 | `(((Length) & ((sizeof (Value)) - 1U)) == 0U)` | align boilerplate |
| 0x1e6e4 | `Length <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)Buffer + 1)` | overflow boilerplate |
| 0x1e75c | `Length <= (0xFFFFFFFFFFFFFFFFULL - ((UINTN)Buffer) + 1)` | overflow boilerplate |
| 0x218ac | `(Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)DestinationBuffer)` | overflow boilerplate |
| 0x21b5c | `(AsciiStrnLenS (Format, (_gPcd_FixedAtBuild_PcdMaximumAsciiStringLength) + 1) <= (_gPcd_FixedAtBuild_PcdMaximumAsciiStringLength))` | SafeString boilerplate |

Contexts (±80 B, from scan log): #2 sits between
`&gProtocolDatabaseLock not locked` and RedBlackTree asserts; #1 sits
in the GCD page-align cluster `(Start & 0xFFF) == 0` …
`(MergeGcdMapEntry.BaseAddress & 0xFFF) == 0` … `(*Length & 0xFFF) == 0`
… `(StackBase & 0xFFF) == 0`, with #3 immediately after
`((UINTN)Buffer & 0x1) == 0` (BaseLib cluster). Twin :528 literal
`(*PhysicalStart & 0xFFF) == 0` also present (blob 0x1e2ac).
All other 94 modules: assert-like Length strings are the same BaseLib
boilerplate set only (e.g. UiApp, CpuDxe/ArmCpuDxe, ConSplitterDxe —
zero module-specific Length asserts).

### `Length != 0` — dead in binary (harness-asserted)

Word-boundary count in DxeCore region = **0** (FD10 and FD11). Whole
FD10 blob substring count = 2, both false friends:
`MaxLength != 0` (UiApp) and `(NameLength != 0) && (NameLength <= 4)`
(AcpiTableDxe). GCD #2/#3 (`Gcd.c:463/:633`) cannot be screen text.
CpuDxe `RegionLength != NULL` (ArmPkg `CpuDxe/AArch64/Mmu.c:544`):
substring count **0 in the whole FD11/FD10 blob** (optimized out) —
also ruled out, and its module token would be `ArmCpuDxe`, not DxeCore.

## 3. Top-3 candidates + photo-descriptor (exact screen text)

Line numbers are compile-time immediates, **not** in the binary;
recovered from source (basecore feed
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c`, and FD10
build tree `tmp/phase-fd10/uefi/Mu_Basecore/...` read-only). Module
token is `gEfiCallerBaseName` = UI name `DxeCore` (blob literal
`DxeCore\0` @0x1d9c4); file tokens are `__FILE_NAME__` literals present
in the DxeCore region (`Gcd.c` @0x1d1b0, `MemoryProtectionSupport.c`
@0x1dcc4, `CheckSum.c` @0x1de6c, each ×1). Match the photo's bottom
ASSERT line against these verbatim:

**#1 — prime by elimination (GCD lane).**
Source: `MdeModulePkg/Core/Dxe/Misc/MemoryProtectionSupport.c:529`
`ASSERT ((*Length & EFI_PAGE_MASK) == 0);` (binary folds mask to
`0xFFF`). Screen text:

```
ASSERT [DxeCore] MemoryProtectionSupport.c(529): (*Length & 0xFFF) == 0
```

**#2 — GCD size assert.**
Source: `MdeModulePkg/Core/Dxe/Gcd/Gcd.c:2791` (FD10 tree; pristine
2518) `ASSERT (Length >= MinimalMemorySizeNeeded);`, preceded by
DEBUG_INFO @FD10 :2785-2786. Screen text (last 3 lines; leading
spaces are dropped by the FB console per DEBUGCAP-AUDIT):

```
CoreInitializeMemoryServices:
BaseAddress - 0x<BASE> Length - 0x<LENGTH> MinimalMemorySizeNeeded - 0x<MINNEEDED>
ASSERT [DxeCore] Gcd.c(2791): Length >= MinimalMemorySizeNeeded
```

The two photographed hex values settle the lane (§5).

**#3 — only remaining DxeCore Length literal (textual completeness).**
Sole source match in basecore MdePkg+Core grep:
`MdePkg/Library/BaseLib/CheckSum.c:118` `ASSERT ((Length & 0x1) == 0);`
(`CalculateCheckSum16` even-length check; binary form drops one paren
pair). Screen text would be:

```
ASSERT [DxeCore] CheckSum.c(118): (Length & 0x1) == 0
```

## 4. FD10 vs FD11 diff

Same method, both layers. FD11 (3145728 B, outer 2 FFS, inner blob
9232392 B, **97** inner FFS; only in `logs/phase-assertscan-scan.log`
windows11 section + harness checks):

- Modules: FD11-only = {**XhciDxe, XhciPciEmulation**} (DWC3-host pair
  as XHCI); FD10-only = {} — none removed (`UsbfnDwc3Dxe` pre-exists
  in FD10). DxeCore FFS identical size 216112 B (blob off shifts
  0x510→0x530); DxeCore assert-like Length set **identical (10==10)**,
  top-3 literals + file literals each ×1, `Length != 0` word count 0.
- Inner ASCII Length hits 1377 → 1420 (**+43 strings**), UTF-16 still
  0; RAW still 12 (SEC). All 43 new strings live in the two new
  modules: 37 assert-like, every one BaseLib boilerplate recopied
  (overflow / SafeString / align forms), plus the single non-boilerplate
  new string — an XhciDxe **DEBUG print**, not an ASSERT macro:
  `%a:%d ASSERT: (Xhc->CapLength != 0)\n`. It fires, if ever, in a
  post-BDS USB host driver; it cannot explain an FD10 DxeCore hang.
- **No new DxeCore/DxeCore-adjacent early-init Length asserts in FD11.**

## 5. Reachability verdicts (GCD/SECPHIT numbers cited, not recomputed)

- **#1 `:529`** — NOT reachable on modelled FD10 inputs: GCD lane
  modelled all GCD/EFI boundaries page-aligned (89 descriptors
  page-aligned per HOBZERO via GCD lane split; SEC HOB/top-down
  allocations page-multiple), so every `*Length` reaching
  `GetOverlappingMemorySpaceRegion` is page-aligned. String present
  ×1 — the only candidate a photo can still prove; values/source
  hunt belong to MEMPROT lane (not duplicated here).
- **#2 `Gcd.c:2791`** — CANNOT fire on size grounds modelled:
  `Length 0x966000` vs `MinimalMemorySizeNeeded 0x1D2000`, margin
  `0x794000` (GCD-AUDIT sim; BINSIZE/SECPHIT cross-checks give
  available `0x9C5730` / length `0x9F5000` pre-MMU — all clear).
  A photographed `Length < 0x1D2000` would falsify the model, not
  revive a heap patch.
- **#3 `CheckSum.c:118`** — no modelled path: `Length` there is a
  caller buffer byte-count in `CalculateCheckSum16`, unrelated to GCD
  lengths, and DxeCore early memory-init (the hang phase) makes no
  such call on modelled inputs. Textual #3 only.

## 6. Deliverables / harness

- `scripts/test-assertscan.py` — stdlib-only, live-reads windows10.fd
  (+ windows11.fd when present): layer hit counts (12 / 1377 / 1420,
  UTF16 0), FD sha/size, DxeCore GUID/size, top-3 + file-literal
  counts and FD10 blob offsets, DEBUG_FMT/ASSERT_FMT tokens,
  word-boundary `Length != 0` == 0, FD11 diff tokens. **PASS**
  post-cleanup (`logs/phase-assertscan-harness.log`, regenerated
  after scratch deletion). Seed `--seed`: zeroes the
  `Length >= MinimalMemorySizeNeeded` region (blob 0x1dbc4, 33 B) in
  `tmp/phase-assertscan/seed.fd` inner blob, recompresses
  FORMAT_ALONE (1107375→1101247 B), splices back patching GUIDED +
  FV_IMAGE FFS sizes → count/sha asserts FAIL exit 1
  (`logs/phase-assertscan-seed.log`).
- `logs/phase-assertscan-scan.log`, `logs/phase-assertscan-scan2.log`
  — pass-1 full hit dump with ±80 B contexts, pass-2 classification +
  FD10/FD11 diff. Scratch `tmp/phase-assertscan/` deleted at end.
