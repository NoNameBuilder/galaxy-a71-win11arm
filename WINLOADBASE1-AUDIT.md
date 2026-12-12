# WINLOADBASE1 audit — mWinloadBase/mWinloadEnd globals source (live read)

Lane WINLOADBASE1. LIGHT: no builds, no device/flash, no QEMU/network.
Python stdlib grep/read only, `nice -n 10`, ≤45s/probe. Scratch only
`tmp/phase-winloadbase1/` (seed copy inside, removed by harness; dir
deleted at end, verified absent). Logs: `logs/phase-winloadbase1-*.log`.
LIVE trees read-only (hash spots pinned in harness).

Exact live path (LIVE = `/home/signalss/a71/uefi`):
`Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/Winload.c`
(223 lines, 6219 B, sha256 `ced29f86…d95d4`, pinned full in harness).
Lib peers: `MemoryAttribute.c` (55 lines) externs :24-25,
`KernelErrataPatcherLib.c` (199 lines) externs :27-28.

## Verdict

`WINLOADBASE-SOURCE-NAMED` — MATCH on WINLOADPROT1 quotes. Definitions
`Winload.c:22-23` initialize both globals to literal `0`; the only
non-zero assignment sites in any scoped tree are `Winload.c:42-43`
inside `GetTextMemory`, reached only via `IsWinloadMemory` PE-header
parse + export-name `winload.sys` match. Derivation is allocation-base
plus PE section fields (`Base + VirtualAddress`, `+ SizeOfRawData`),
**not** `SEC_FV_REBASE` and not the PE `ImageBase` field (both tokens
×0 in lib `.c`/`.h`, harness-asserted). Zero-default is guarded at
every consumer (MemoryAttribute.c:36, KernelErrataPatcherLib.c:128,
Winload.c:177); setter call order precedes the AllocatePages-hook
FALSE/TRUE sites by source call chain, while the ExitBootServices hook
has no setter and skips patching when the range is still zero.

## Task 1 — Winload.c lines 1-60 (MATCH)

`:22-23` declarations/definitions verbatim (not forward decls; no
`extern` in Winload.c):

```
22: EFI_PHYSICAL_ADDRESS mWinloadBase = 0;
23: EFI_PHYSICAL_ADDRESS mWinloadEnd  = 0;
```

Setter function head + PE section walk (:25-49):

```
27: GetTextMemory (
28:   IN EFI_PHYSICAL_ADDRESS    Base,
29:   IN EFI_IMAGE_NT_HEADERS64 *NtHeader)
32:   EFI_IMAGE_SECTION_HEADER *SectionHeader = (EFI_IMAGE_SECTION_HEADER *)((UINTN)&NtHeader->OptionalHeader + NtHeader->FileHeader.SizeOfOptionalHeader);
35:   for (UINT16 i = 0; i < NtHeader->FileHeader.NumberOfSections; i++) {
37:     if (AsciiStrnCmp ((CHAR8 *)SectionHeader[i].Name, ".text", EFI_IMAGE_SIZEOF_SHORT_NAME) != 0) {
42:     mWinloadBase = Base + SectionHeader[i].VirtualAddress;
43:     mWinloadEnd  = mWinloadBase + SectionHeader[i].SizeOfRawData;
45:     return EFI_SUCCESS;
48:   return EFI_NOT_FOUND;
```

MATCH vs WINLOADPROT1-AUDIT.md lines 82-86 quotes (`:22-23`, `:37`,
`:42-43` identical). No drift headline.

## Task 2 — setters: scoped grep + derivation

Scopes (harness re-runs lib scope; wide scope counted in probe,
same 3 hit files):

| scope | files scanned | `mWinloadBase` | `mWinloadEnd` | hit lines/files |
|---|---|---|---|---|
| KEP lib dir (`.c/.h/.inf/.dec/.dsc/.fdf`) | 6 | 14 | 11 | 18 lines |
| `/home/signalss/a71/uefi/Silicon/Silicium` (same exts) | 2513 | 14 | 11 | 18 lines |
| LIVE `/home/signalss/a71/uefi` (`.c/.h/.inf/.dec`) | 11001 | 14 | 11 | 3 files only |

Assignment sites (all in scoped trees, ≤10; only 4 exist):

| site | line | RHS |
|---|---|---|
| `Winload.c:22` | `EFI_PHYSICAL_ADDRESS mWinloadBase = 0;` | literal `0` (init) |
| `Winload.c:23` | `EFI_PHYSICAL_ADDRESS mWinloadEnd  = 0;` | literal `0` (init) |
| `Winload.c:42` | `mWinloadBase = Base + SectionHeader[i].VirtualAddress;` | allocation `Base` + `.text` VA |
| `Winload.c:43` | `mWinloadEnd  = mWinloadBase + SectionHeader[i].SizeOfRawData;` | new base + `.text` raw size |

All other lib hits are reads/guards: extern decls
MemoryAttribute.c:24-25 + KernelErrataPatcherLib.c:27-28, DEBUG
KernelErrataPatcherLib.c:89, patch arg :99, zero guards
MemoryAttribute.c:36 / KernelErrataPatcherLib.c:128 / Winload.c:177,
length MemoryAttribute.c:41, RO args :44-45, transfer offsets
Winload.c:184/:188. No other setter in LIVE `.c/.h/.inf/.dec`.

Derivation chain (PE-header parse from allocation base, ≤10 lines):

```
KernelErrataPatcherLib.c:44:     LoaderBase[LoaderCount] = Base;
KernelErrataPatcherLib.c:45:     LoaderEnd[LoaderCount]  = Base + EFI_PAGES_TO_SIZE (Pages);
KernelErrataPatcherLib.c:52:     if (IsWinloadMemory (LoaderBase[i], LoaderEnd[i])) {
Winload.c:97:   EFI_IMAGE_DOS_HEADER *DosHeader = (EFI_IMAGE_DOS_HEADER *)Base;
Winload.c:110:   EFI_IMAGE_NT_HEADERS64 *NtHeader = (EFI_IMAGE_NT_HEADERS64 *)(Base + DosHeader->e_lfanew);
Winload.c:155:   CHAR8 *EntryExportName = (CHAR8 *)(Base + ImgDirExport->Name);
Winload.c:163:   if (AsciiStriCmp (EntryExportName, "winload.sys") == 0) {
Winload.c:165:     return GetTextMemory (Base, NtHeader) == EFI_SUCCESS ? TRUE : FALSE;
Winload.c:42:     mWinloadBase = Base + SectionHeader[i].VirtualAddress;
Winload.c:43:     mWinloadEnd  = mWinloadBase + SectionHeader[i].SizeOfRawData;
```

So: `Base` param = saved `EfiLoaderCode` allocation start
(KernelErrataPatcherLib.c:43-45, passed from hook `*Memory` :77);
DOS→NT via `e_lfanew` :110; export-name gate :163 (`winload.sys`,
case-insensitive); section table via
`&OptionalHeader + SizeOfOptionalHeader` :32 over
`NumberOfSections` :35; `.text` name gate :37. Tokens
`SEC_FV_REBASE` ×0 and `ImageBase` ×0 in lib `.c`/`.h` — neither is
the derivation. `GetTextMemory` occurrences in Winload.c == 2
(def :27, call :165); `STATIC` :25, so no external caller in lib.

## Task 3 — zero-default risk + call order (lines only)

Initial values: both literal `0` at Winload.c:22-23 (no IMAGE_BASE
literal, no Pcd). If never set, consumers guard:

```
MemoryAttribute.c:36:   if (mWinloadBase == 0 || mWinloadEnd == 0) {
MemoryAttribute.c:37:     return EFI_INVALID_PARAMETER;
KernelErrataPatcherLib.c:128:   if (mWinloadBase == 0 || mWinloadEnd == 0) {
KernelErrataPatcherLib.c:129:     goto exit;
Winload.c:177:   if (mWinloadBase == 0 || mWinloadEnd == 0) {
Winload.c:178:     return;
```

Call-order (source lines only, no runtime claim):

| step | site | effect on globals |
|---|---|---|
| hook arm | KernelErrataPatcherLib.c:170-171 `gBS->AllocatePages = KepAllocatePagesHook;` / EBS hook | none (constructor :191 only creates ReadyToBoot event) |
| Alloc hook entry | :71 orig AllocatePages, then :77 `KepParseAllocatedMemory (*Memory, …)` | KepParse saves range (:43-45), loops `IsWinloadMemory` :52 |
| setter (only path) | Winload.c:163-165 → `GetTextMemory` :42-43 | sets base/end iff `.text` found; else :48 `EFI_NOT_FOUND`, assignments never execute |
| Alloc hook gates | :77-79 FALSE → `return EFI_SUCCESS` | FALSE/TRUE protection sites :92/:102 unreachable that invocation |
| Alloc hook use | :89 DEBUG, :92 FALSE, :99 `ApplyPlatformErrataPatches (mWinloadBase, mWinloadEnd)`, :102 TRUE | globals read after setter in same call chain |
| `KepExitBootServicesHook` | :128-130 zero guard → `exit:` :154-156 delegates original EBS | no setter call in EBS hook; if still zero, :139/:149 skipped |

Failure persistence: any `IsWinloadMemory` pre-check FALSE
(Winload.c:87-160, e.g. `Base == 0` :87, DOS sig :100, NT sig :113,
export RVA :132) returns before :165, so `0` persists; `GetTextMemory`
without `.text` match returns NOT_FOUND :48 with no assignment.
Assignments are adjacent lines :42 then :43 (base first, end derived
from new base). Whether a match ever occurs at runtime is not
claimed here (CAPS: no device log).

## UNRESOLVED / gaps

- Runtime: whether `IsWinloadMemory` ever matched on hardware
  (allocations seen, export name, protocol present at :92/:139) —
  no device log in scope. Source lines only.
- Scopes are LIVE `.c/.h/.inf/.dec` (+lib `.dsc/.fdf`); binary/Pcd
  or generated-code setters outside those exts not enumerated.
- Multiple matching ranges: KepParse returns TRUE on first
  `IsWinloadMemory` hit (:52-54); later re-set behaviour across
  invocations not chased beyond the one-shot restore :82.

## Harness

`scripts/test-winloadbase1.py` (stdlib): pinned sha+len+lines for
Winload.c/KernelErrataPatcherLib.c/MemoryAttribute.c/Winload.h; live
asserts Winload.c :22-23 defs, :25-32/:35/:37/:42-43/:48 setter,
IsWinloadMemory gates :87/:97/:100/:110/:113/:155/:163/:165, externs
MemoryAttribute.c:24-25 + KernelErrataPatcherLib.c:27-28, lib-wide
token counts (Base 14 / End 11 / 18 lines), assignment sites exactly
[22,23,42,43] with non-zero setters [42,43], `SEC_FV_REBASE`/`ImageBase`
×0 lib, zero guards :36-37/:128-129/:177-178, hook order
:71/:77/:82/:89/:92/:99/:102 + EBS :128/:139/:146/:149/:156, audit
tokens. `--seed` flips `m` of `mWinloadBase = 0` in tmp copy
(`tmp/phase-winloadbase1/seed-winload.c`, removed by harness) →
pinned sha FAIL rc1, production untouched. Exit 0/1/2. Runs:
`logs/phase-winloadbase1-harness.log` (PASS rc0),
`logs/phase-winloadbase1-seed.log` (FAIL rc1), plus post-cleanup pair.

## Cleanup

Scratch `tmp/phase-winloadbase1/` deleted after runs and verified
absent (`logs/phase-winloadbase1-cleanup.log`); post-cleanup harness
PASS (`logs/phase-winloadbase1-harness-postclean.log`) + `--seed`
FAIL rc1 (`logs/phase-winloadbase1-seed-postclean.log`); LIVE tree
shas unchanged (harness pins).
