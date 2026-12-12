# WINLOADPARSE1 audit — IsWinloadMemory + KepParseAllocatedMemory read (live)

Lane WINLOADPARSE1. LIGHT: no builds, no device/flash, no QEMU/network.
Python stdlib grep/read only, `nice -n 10`, ≤45s/probe. Scratch only
`tmp/phase-winloadparse1/` (seed copy inside, removed by harness; dir
deleted at end, verified absent). Logs: `logs/phase-winloadparse1-*.log`.
LIVE trees read-only (hash spots pinned in harness).

Exact live paths (LIVE = `/home/signalss/a71/uefi`,
`Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/`):
`Winload.c` (223 lines, 6219 B, sha256 `ced29f86…d95d4`),
`KernelErrataPatcherLib.c` (199 lines, 5243 B, sha256 `d493a1a3…68ad841`),
peers `Winload.h` (57 lines), `MemoryAttribute.c` (55 lines) — full
pins in harness, MATCH WINLOADSET1-AUDIT.md / WINLOADBASE1-AUDIT.md.

## Verdict

`WINLOADPARSE-CHAIN-NAMED` — `IsWinloadMemory` spans `Winload.c:81-169`
(`BOOLEAN` :81, name :82, `{` :85, `}` :169) and is called only from
`KepParseAllocatedMemory:52` (`KernelErrataPatcherLib.c:30-58`),
itself gated by `KepAllocatePagesHook:77` before the `:92/:99/:102`
unprotect/patch/reprotect sequence. Image-buffer source is **not** a
protocol/handle lookup: it is the hook's `*Memory` out-param range
saved into static `LoaderBase/LoaderEnd` arrays for `EfiLoaderCode`
allocations (`KernelErrataPatcherLib.c:38-46`), then re-scanned every
hook call (`:50-52`). `Protocol`/`Handle`/`Locate`/`gBS`/`EFI_HANDLE`
tokens ×0 in both `KepParseAllocatedMemory:30-58` and
`IsWinloadMemory:81-169` (harness-asserted). DOS sig check `:100` and
`e_lfanew` NT-header derive `:110` sit in the caller region as stated;
every failure in `IsWinloadMemory` is a silent `return FALSE;` — `DEBUG`
×0 in the function (and ×0 in helper `IsValidString:51-79`).

## Task 1 — KepParse span + image source + winload.sys gate ±10

Span stated: `KernelErrataPatcherLib.c:30 STATIC`, `:31 BOOLEAN`,
`:32 KepParseAllocatedMemory (`, `:33-35` params, `:36 {`, `:58 }`
(29 lines; returns `:53 TRUE`, `:57 FALSE`):

```
30: STATIC
31: BOOLEAN
32: KepParseAllocatedMemory (
33:   IN EFI_PHYSICAL_ADDRESS Base,
34:   IN UINTN                Pages,
35:   IN EFI_MEMORY_TYPE      MemoryType)
36: {
38:   STATIC EFI_PHYSICAL_ADDRESS LoaderBase[MAX_LOADER_RANGES] = {0};
39:   STATIC EFI_PHYSICAL_ADDRESS LoaderEnd[MAX_LOADER_RANGES]  = {0};
40:   STATIC UINT8                LoaderCount                   = 0;
43:   if (MemoryType == EfiLoaderCode && LoaderCount < MAX_LOADER_RANGES) {
44:     LoaderBase[LoaderCount] = Base;
45:     LoaderEnd[LoaderCount]  = Base + EFI_PAGES_TO_SIZE (Pages);
46:     LoaderCount++;
50:   for (UINT8 i = 0; i < LoaderCount; i++) {
52:     if (IsWinloadMemory (LoaderBase[i], LoaderEnd[i])) {
53:       return TRUE;
57:   return FALSE;
58: }
```

Image-buffer source kind: in-memory saved allocation ranges. Hook
passes `(EFI_PHYSICAL_ADDRESS)(*Memory), Pages, MemoryType` at `:77`
after the original `AllocatePages` at `:71`; `KepParse…` saves
`Base`/`Base + EFI_PAGES_TO_SIZE (Pages)` only when
`MemoryType == EfiLoaderCode` (`:43-45`), then loop-scans all saved
ranges via `IsWinloadMemory (LoaderBase[i], LoaderEnd[i])` :52.
No protocol/handle tokens in span (counts above); no file/protocol
read supplies the buffer.

`winload.sys` gate :163 vicinity ±10 (`Winload.c:153-173`) verbatim:

```
154:   // Get Export Directory Name
155:   CHAR8 *EntryExportName = (CHAR8 *)(Base + ImgDirExport->Name);
157:   // Verify Entry Export Name
158:   if (!IsValidString (EntryExportName, (CONST VOID *)End)) {
159:     return FALSE;
160:   }
162:   // Compare Export Directory Name
163:   if (AsciiStriCmp (EntryExportName, "winload.sys") == 0) {
164:     // Get Winload .text Memory
165:     return GetTextMemory (Base, NtHeader) == EFI_SUCCESS ? TRUE : FALSE;
166:   }
168:   return FALSE;
169: }
171: VOID
172: PatchWinloadTransferToKernel (
173:   IN UINT8 *ShellCode,
```

`winload.sys` occurs exactly once in `Winload.c`, at :163
(harness-asserted). Gate is case-insensitive `AsciiStriCmp` against
the export-directory name string at `Base + ImgDirExport->Name` :155,
pre-validated by `IsValidString (EntryExportName, (CONST VOID *)End)`
:158 (helper `Winload.c:51-79`: `STATIC` :51, returns `FALSE` :63 on
range overflow, else `ValidString` :78).

## Task 2 — IsWinloadMemory span, DOS/NT validation, failure returns

Span stated: `:81 BOOLEAN`, `:82 IsWinloadMemory (`, `:83-84` params
(`Base`, `End`), `:85 {`, `:169 }` (89 lines). Definitions
`Winload.c:22-23` (WINLOADBASE1): `mWinloadBase = 0` / `mWinloadEnd = 0`.

DOS vicinity :100 ±8 (`Winload.c:92-108`) verbatim:

```
92:   if (sizeof (EFI_IMAGE_DOS_HEADER) > (End - Base)) {
93:     return FALSE;
94:   }
97:   EFI_IMAGE_DOS_HEADER *DosHeader = (EFI_IMAGE_DOS_HEADER *)Base;
99:   // Verify DOS Signature
100:   if (DosHeader->e_magic != EFI_IMAGE_DOS_SIGNATURE) {
101:     return FALSE;
102:   }
104:   // Verify Memory Size
105:   if ((DosHeader->e_lfanew + sizeof (EFI_IMAGE_NT_HEADERS64)) > (End - Base)) {
106:     return FALSE;
107:   }
```

NT vicinity :110 ±8 (`Winload.c:102-118`) verbatim:

```
102:   }
104:   // Verify Memory Size
105:   if ((DosHeader->e_lfanew + sizeof (EFI_IMAGE_NT_HEADERS64)) > (End - Base)) {
106:     return FALSE;
107:   }
109:   // Populate NT Header
110:   EFI_IMAGE_NT_HEADERS64 *NtHeader = (EFI_IMAGE_NT_HEADERS64 *)(Base + DosHeader->e_lfanew);
112:   // Verify NT Signature
113:   if (NtHeader->Signature != EFI_IMAGE_NT_SIGNATURE) {
114:     return FALSE;
115:   }
117:   // Verify Optional Header Magic
118:   if (NtHeader->OptionalHeader.Magic != EFI_IMAGE_NT_OPTIONAL_HDR64_MAGIC) {
```

Failure returns (all silent, no `DEBUG` — `DEBUG` ×0 in `:81-169`
and ×0 in `IsValidString:51-79`):

| lines | token | guard |
|---|---|---|
| `:88` | `return FALSE;` | `Base == 0` :87 |
| `:93` | `return FALSE;` | `sizeof (EFI_IMAGE_DOS_HEADER) > (End - Base)` :92 |
| `:101` | `return FALSE;` | `e_magic != EFI_IMAGE_DOS_SIGNATURE` :100 |
| `:106` | `return FALSE;` | `e_lfanew + sizeof (EFI_IMAGE_NT_HEADERS64) > (End - Base)` :105 |
| `:114` | `return FALSE;` | NT `Signature` :113 |
| `:119` | `return FALSE;` | `OptionalHeader.Magic` :118 |
| `:124` | `return FALSE;` | `NumberOfRvaAndSizes == 0` :123 |
| `:133` | `return FALSE;` | export RVA/size zero :132 |
| `:138` | `return FALSE;` | `ExportDirRva + ExportDirSize > (End - Base)` :137 |
| `:146` | `return FALSE;` | `ImgDirExport->Name == 0` :145 |
| `:151` | `return FALSE;` | `ImgDirExport->Name > (End - Base)` :150 |
| `:159` | `return FALSE;` | `!IsValidString (…)` :158 |
| `:165` | `return GetTextMemory (…) == EFI_SUCCESS ? TRUE : FALSE;` | gate match, setter result mapped |
| `:168` | `return FALSE;` | fallthrough (name ≠ `winload.sys`) |

Count: 13 plain `return FALSE;` (:88/:93/:101/:106/:114/:119/:124/
:133/:138/:146/:151/:159/:168) + 1 ternary :165 = 14 returns; no
`TRUE` literal return except via the :165 ternary.

## Task 3 — hook order: KepAllocatePagesHook :77 ±6, parse-before-protect

`KernelErrataPatcherLib.c:71-83` (±6 around :77) verbatim — MATCH
WINLOADSET1-AUDIT.md quotes (`:71`, `:77`, `:82` identical):

```
71:   Status = mOrigAllocatePages (Type, MemoryType, Pages, Memory);
72:   if (EFI_ERROR (Status)) {
73:     return Status;
74:   }
76:   // Parse Allocated Memory
77:   if (!KepParseAllocatedMemory ((EFI_PHYSICAL_ADDRESS)(*Memory), Pages, MemoryType)) {
78:     return EFI_SUCCESS;
79:   }
81:   // Restore Original AllocatePages
82:   gBS->AllocatePages = mOrigAllocatePages;
```

Call chain (nesting, cross-file): `KepAllocatePagesHook:77` →
`KepParseAllocatedMemory:52` (`IsWinloadMemory (LoaderBase[i], LoaderEnd[i])`)
→ `IsWinloadMemory:165` (`GetTextMemory (Base, NtHeader)`) →
`GetTextMemory:42-43` assignments (WINLOADSET1). Line numbers are
only comparable within one file; within-file arithmetic for the hook:

| step | line | Δ from parse gate :77 |
|---|---|---|
| parse gate `KepParseAllocatedMemory` | `:77` | 0 |
| restore `gBS->AllocatePages = mOrigAllocatePages` | `:82` | +5 |
| `DEBUG` winload range | `:89` | +12 |
| unprotect `SetWinloadProtection (FALSE)` | `:92` | +15 |
| patch `ApplyPlatformErrataPatches (mWinloadBase, mWinloadEnd)` | `:99` | +22 |
| reprotect `SetWinloadProtection (TRUE)` | `:102` | +25 |

So `77 < 82 < 89 < 92 < 99 < 102`: parse (incl. the whole nested
DOS/NT/export validation + setter) strictly precedes protect/patch
in the same invocation; a FALSE parse returns `EFI_SUCCESS` :78 with
`:82/:92/:99/:102` unreachable that call.

## Span table

| function | file | span | key lines |
|---|---|---|---|
| `GetTextMemory` (setter, WINLOADSET1) | `Winload.c` | `:25-49` | assign `:42-43`, `EFI_NOT_FOUND` :48 |
| `IsValidString` (helper) | `Winload.c` | `:51-79` | `FALSE` :63, `ValidString` :78 |
| `IsWinloadMemory` | `Winload.c` | `:81-169` | DOS `:100`, `e_lfanew` `:110`, gate `:163`, setter call `:165` |
| `KepParseAllocatedMemory` | `KernelErrataPatcherLib.c` | `:30-58` | save `:43-46`, scan `:52`, `TRUE` :53 |
| `KepAllocatePagesHook` | `KernelErrataPatcherLib.c` | `:60-108` | orig `:71`, parse gate `:77`, protect `:92/:102` |

## UNRESOLVED / gaps

- Runtime: whether any saved `EfiLoaderCode` range ever passes
  `IsWinloadMemory` on hardware — no device log in scope. Source
  lines only, no boot-timing claim beyond the quoted call chain.
- Scopes: live KEP lib files pinned/hashed; other-tree or binary
  parsers with the same function names not enumerated.
- Cross-file line numbers (`:52` vs `:165` vs `:42`) express call
  nesting only, not numeric order; arithmetic above is within-file.
- `MAX_LOADER_RANGES` capacity / wrap behaviour beyond the `:43`
  count guard not chased (constant lives in the lib header).

## Harness

`scripts/test-winloadparse1.py` (stdlib): pinned sha+len+lines for
Winload.c/KernelErrataPatcherLib.c/Winload.h/MemoryAttribute.c; live
asserts KepParse span :30-36/:38-46/:50-58 + image source + protocol/
handle tokens ×0, IsWinloadMemory span :81-85/:169, DOS ±8 :92-108,
NT ±8 :102-118, gate ±10 :153-173 (`winload.sys` ×1 at :163), failure
return line list + `DEBUG` ×0 in both spans, hook ±6 :71-83 with
order 77<82<89<92<99<102, audit tokens. `--seed` flips `e` of
`e_magic` in tmp copy (`tmp/phase-winloadparse1/seed-winload.c`,
removed by harness) → pinned sha FAIL rc1, production untouched.
Exit 0/1/2. Runs: `logs/phase-winloadparse1-harness.log` (PASS rc0),
`logs/phase-winloadparse1-seed.log` (FAIL rc1), plus post-cleanup pair.

## Cleanup

Scratch `tmp/phase-winloadparse1/` deleted after runs and verified
absent (`logs/phase-winloadparse1-cleanup.log`); post-cleanup harness
PASS (`logs/phase-winloadparse1-harness-postclean.log`) + `--seed`
FAIL rc1 (`logs/phase-winloadparse1-seed-postclean.log`); LIVE tree
shas unchanged (harness pins).
