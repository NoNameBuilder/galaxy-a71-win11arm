# WINLOADSET1 audit — Winload.c setter function read (live)

Lane WINLOADSET1. LIGHT: no builds, no device/flash, no QEMU/network.
Python stdlib grep/read only, `nice -n 10`, ≤45s/probe. Scratch only
`tmp/phase-winloadset1/` (seed copy inside, removed by harness; dir
deleted at end, verified absent). Logs: `logs/phase-winloadset1-*.log`.
LIVE trees read-only (hash spots pinned in harness).

Exact live path (LIVE = `/home/signalss/a71/uefi`):
`Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/Winload.c`
(223 lines, 6219 B, sha256 `ced29f86…d95d4`, pinned full in harness).
Peers pinned: `KernelErrataPatcherLib.c` (199 lines), `Winload.h`
(57 lines), `MemoryAttribute.c` (55 lines).

## Verdict

`WINLOADSET-SETTER-NAMED` — setter containing `:42-43` is
`STATIC EFI_STATUS GetTextMemory(Base, NtHeader)` spanning
`Winload.c:25-49` (`STATIC` :25, `{` :30, `}` :49). Single caller
`IsWinloadMemory:165` (gate: export-name `"winload.sys"` :163), itself
called only via `KepParseAllocatedMemory:52` from
`KepAllocatePagesHook:77` before the `:92/:99/:102` unprotect/patch/
reprotect sequence. Setter does NT-section walk only (no DOS parse,
`winload.sys` ×0 in function ±40 lines); guard is the `.text`
name-mismatch `continue` :37-38, fallthrough `:48 return
EFI_NOT_FOUND` leaves both globals at `0` (`:22-23`), no `DEBUG` in
function. MATCHes WINLOADBASE1-AUDIT.md lines 40-56 quotes, no drift.

## Task 1 — setter function full span :25-49 + PE-parse lines

Span stated: `:25 STATIC`, `:26 EFI_STATUS`, `:27 GetTextMemory (`,
`:28-29` params, `:30 {`, `:49 }` (25 lines). Definitions `:22-23`:

```
22: EFI_PHYSICAL_ADDRESS mWinloadBase = 0;
23: EFI_PHYSICAL_ADDRESS mWinloadEnd  = 0;
25: STATIC
26: EFI_STATUS
27: GetTextMemory (
28:   IN EFI_PHYSICAL_ADDRESS    Base,
29:   IN EFI_IMAGE_NT_HEADERS64 *NtHeader)
30: {
32:   EFI_IMAGE_SECTION_HEADER *SectionHeader = (EFI_IMAGE_SECTION_HEADER *)((UINTN)&NtHeader->OptionalHeader + NtHeader->FileHeader.SizeOfOptionalHeader);
35:   for (UINT16 i = 0; i < NtHeader->FileHeader.NumberOfSections; i++) {
37:     if (AsciiStrnCmp ((CHAR8 *)SectionHeader[i].Name, ".text", EFI_IMAGE_SIZEOF_SHORT_NAME) != 0) {
38:       continue;
42:     mWinloadBase = Base + SectionHeader[i].VirtualAddress;
43:     mWinloadEnd  = mWinloadBase + SectionHeader[i].SizeOfRawData;
45:     return EFI_SUCCESS;
48:   return EFI_NOT_FOUND;
49: }
```

PE-parse quoted (≤20 lines): setter itself takes pre-parsed `NtHeader`
param — section table only (`&OptionalHeader + SizeOfOptionalHeader`
:32, `NumberOfSections` loop :35, `.text` `AsciiStrnCmp` :37).
DOS→NT tokens live in caller `IsWinloadMemory` (see Task 2), not in
setter: `DosHeader = (EFI_IMAGE_DOS_HEADER *)Base` :97,
`e_magic != EFI_IMAGE_DOS_SIGNATURE` :100,
`NtHeader = (EFI_IMAGE_NT_HEADERS64 *)(Base + DosHeader->e_lfanew)` :110,
`NtHeader->Signature != EFI_IMAGE_NT_SIGNATURE` :113,
`OptionalHeader.Magic != EFI_IMAGE_NT_OPTIONAL_HDR64_MAGIC` :118.

Image-path/name token: `"winload.sys"` ×0 in function `:25-49` and ×0
in function±40 window (`:1-89` capped; also ×0 in `:2-83` around
`:42-43`). `winload` (case-insensitive) hit lines in `:1-89` == 7:
`:17 #include "Winload.h"`, `:20 // Winload Memory`, `:22-23`
`mWinloadBase/End = 0`, `:42-43` assignments, `:82 IsWinloadMemory (`.
Nearest `winload.sys` literal is caller gate `:163` (120 lines after
`:43`), outside ±40. Section-name token in setter is `".text"` :37.

## Task 2 — caller(s), scopes/counts, boot order (line-context only)

Grep `GetTextMemory` (harness re-runs all three scopes):

| scope | files scanned | hits |
|---|---|---|
| KEP lib dir (`.c/.h/.inf/.dec/.dsc/.fdf`) | 6 | 2 |
| `Silicon/Silicium` (`.c/.h/.inf/.dec`) | 2511 | 2 |
| Bds vicinity `Mu_Basecore/MdeModulePkg/Universal/BdsDxe` (`.c/.h`) | 6 | 0 |

Hits (only sites, ≤5): `Winload.c:27` definition,
`Winload.c:165` single call. `STATIC` :25 → no external/Bds caller.
Caller chain quoted:

```
Winload.c:81: BOOLEAN
Winload.c:82: IsWinloadMemory (
Winload.c:87:   if (Base == 0) {
Winload.c:97:   EFI_IMAGE_DOS_HEADER *DosHeader = (EFI_IMAGE_DOS_HEADER *)Base;
Winload.c:110:   EFI_IMAGE_NT_HEADERS64 *NtHeader = (EFI_IMAGE_NT_HEADERS64 *)(Base + DosHeader->e_lfanew);
Winload.c:155:   CHAR8 *EntryExportName = (CHAR8 *)(Base + ImgDirExport->Name);
Winload.c:163:   if (AsciiStriCmp (EntryExportName, "winload.sys") == 0) {
Winload.c:165:     return GetTextMemory (Base, NtHeader) == EFI_SUCCESS ? TRUE : FALSE;
KernelErrataPatcherLib.c:52:     if (IsWinloadMemory (LoaderBase[i], LoaderEnd[i])) {
```

Boot-order class (source lines only, cf WINLOADPROT1 hook order):

| step | site | relative order |
|---|---|---|
| arm hooks | `KernelErrataPatcherLib.c:170-171` in `ReadyToBootHandler` (`:161-179`), event created constructor `:191` | before any setter call |
| Alloc hook entry | `:71` orig `AllocatePages`, then `:77` `KepParseAllocatedMemory` gate | setter reachable here |
| setter chain | `KepParse…:52` → `IsWinloadMemory:165` → `GetTextMemory:42-43` | inside `:77` invocation, before `:82` restore |
| Kep patch sequence | `:89` DEBUG range, `:92 SetWinloadProtection(FALSE)`, `:99 ApplyPlatformErrataPatches`, `:102 …(TRUE)` | strictly after setter in same call |
| EBS hook | `:128-130` zero guard, `:139/:149` FALSE/TRUE, `:156` delegate orig | no setter call; reads globals only |

## Task 3 — guard before assignment (±6) + unset-image path

Lines ±6 around first assignment (`:36-48` shown; no `if (Base==0)`
in setter — that guard is caller `:87`, quoted in Task 2):

```
36:     // Verify Section Name
37:     if (AsciiStrnCmp ((CHAR8 *)SectionHeader[i].Name, ".text", EFI_IMAGE_SIZEOF_SHORT_NAME) != 0) {
38:       continue;
39:     }
40:
41:     // Save .text Memory Range
42:     mWinloadBase = Base + SectionHeader[i].VirtualAddress;
43:     mWinloadEnd  = mWinloadBase + SectionHeader[i].SizeOfRawData;
45:     return EFI_SUCCESS;
48:   return EFI_NOT_FOUND;
```

- Section-found check: implicit — mismatch `continue` :38, match
  falls through to `:42-43` then `:45 return EFI_SUCCESS`. No
  found-boolean, no `Base==0` check in `GetTextMemory`.
- Unset/not-found path: loop exhausts → `:48 return EFI_NOT_FOUND`,
  assignments never execute, globals persist at `0` (`:22-23`);
  caller maps non-SUCCESS to FALSE (`:165 … ? TRUE : FALSE`).
- `DEBUG` ×0 in `:25-49`; only returns are `:45`/`:48`.

## UNRESOLVED / gaps

- Runtime: whether `IsWinloadMemory` ever matches on hardware
  (allocations seen, export name) — no device log in scope. Source
  lines only, no boot-timing claim beyond quoted call chain.
- Scopes: KEP lib + Silicium + BdsDxe vicinity only; other-tree or
  binary setters not enumerated.
- No DOS/NT parse inside setter itself — derivation relies on caller
  `IsWinloadMemory` having validated the same `Base` range.

## Harness

`scripts/test-winloadset1.py` (stdlib): pinned sha+len+lines for
Winload.c/KernelErrataPatcherLib.c/Winload.h/MemoryAttribute.c; live
asserts setter span :25-30/:32/:35/:37-38/:42-43/:45/:48-49, DOS/NT
caller tokens :87/:97/:100/:110/:113/:118/:155/:163/:165,
`winload.sys` ×0 in fn and ±40 window (7 `winload` lines in :1-89),
scoped grep counts (lib 6 files/2 hits, Silicium 2 hits, BdsDxe
6 files/0 hits), caller chain :52/:71/:77/:82/:89/:92/:99/:102 +
arm :170-171/:191, guard ±6 + `DEBUG` ×0 in fn, audit tokens.
`--seed` flips `m` of `mWinloadBase = Base + …` in tmp copy
(`tmp/phase-winloadset1/seed-winload.c`, removed by harness) →
pinned sha FAIL rc1, production untouched. Exit 0/1/2. Runs:
`logs/phase-winloadset1-harness.log` (PASS rc0),
`logs/phase-winloadset1-seed.log` (FAIL rc1), plus post-cleanup pair.

## Cleanup

Scratch `tmp/phase-winloadset1/` deleted after runs and verified
absent (`logs/phase-winloadset1-cleanup.log`); post-cleanup harness
PASS (`logs/phase-winloadset1-harness-postclean.log`) + `--seed`
FAIL rc1 (`logs/phase-winloadset1-seed-postclean.log`); LIVE tree
shas unchanged (harness pins).
