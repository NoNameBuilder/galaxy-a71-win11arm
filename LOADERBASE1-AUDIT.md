# LOADERBASE1 audit — LoaderBase/LoaderEnd setters + KepParseAllocatedMemory callers (live)

Lane LOADERBASE1. LIGHT: no builds, no device/flash, no QEMU/network.
Python stdlib grep/read only, `nice -n 10`, ≤45s/probe. Scratch only
`tmp/phase-loaderbase1/` (seed copy inside, removed by harness; dir
deleted at end, verified absent). Logs: `logs/phase-loaderbase1-*.log`.
LIVE trees read-only (hash spots pinned in harness).

Exact live paths (LIVE = `/home/signalss/a71/uefi`,
`Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/`):
`KernelErrataPatcherLib.c` (199 lines, 5243 B, sha256 `d493a1a3…68ad841`),
`KernelErrataPatcherLib.h` (40 lines, 686 B, sha256 `542e4fec…400ad0`),
peers `Winload.c` (223 lines), `Winload.h` (57 lines),
`MemoryAttribute.c` (55 lines) — full pins in harness. MATCH
WINLOADPARSE1-AUDIT.md (`KepParseAllocatedMemory:30-58`, save `:38-46`)
and WINLOADBASE1/WINLOADSET1-AUDIT.md (`mWinloadBase/End` defs
`Winload.c:22-23`, setters `:42-43`) — distinct arrays, see Verdict.

## Verdict

`LOADERBASE-SETTERS-NAMED` — `LoaderBase[]`/`LoaderEnd[]` are function-local
`STATIC` arrays inside `KepParseAllocatedMemory` (`KernelErrataPatcherLib.c:38-39`,
`MAX_LOADER_RANGES 64` at `KernelErrataPatcherLib.h:17`). Exactly one
per-element setter pair exists in any scoped tree: `LoaderBase[LoaderCount] = Base;`
`:44` and `LoaderEnd[LoaderCount] = Base + EFI_PAGES_TO_SIZE (Pages);` `:45`,
guarded by `MemoryType == EfiLoaderCode && LoaderCount < MAX_LOADER_RANGES` `:43`.
Value source is **not** a MemoryMap scan: `Base`/`Pages` are the params
`:33-34` fed at the sole caller `:77` from the `AllocatePages` out-param
`*(Memory)` (filled by the original call `:71`) plus the hook's `Pages` arg.
`KepParseAllocatedMemory` has exactly 1 caller (`KepAllocatePagesHook:77`,
definition `:32`, `STATIC` `:30`, no header decl); parse precedes the
`:82/:92/:99/:102` restore/unprotect/patch/reprotect sequence in the same call.

## Task 1 — LoaderBase/LoaderEnd assignment sites (scoped grep, ≤10)

Scopes (harness re-runs all; exts `.c/.h/.inf/.dec/.dsc/.fdf`):

| scope | files scanned | `LoaderBase` lines/files | `LoaderEnd` lines/files | `KepParseAllocatedMemory` lines/files |
|---|---|---|---|---|
| KEP lib dir | 6 | 3 / 1 | 3 / 1 | 2 / 1 |
| `Silicon/Silicium/SiliciumPkg` (wider) | 93 | 3 / 1 | 3 / 1 | 2 / 1 |
| `Silicon/Silicium` (widest check) | 2513 | 3 / 1 | 3 / 1 | 2 / 1 |

All hits in the single file `KernelErrataPatcherLib.c`. Assignment sites
(only 4 exist; 2 inits + 1 setter pair):

| site | line verbatim | value-source class |
|---|---|---|
| init | `:38:   STATIC EFI_PHYSICAL_ADDRESS LoaderBase[MAX_LOADER_RANGES] = {0};` | literal `{0}` array init |
| init | `:39:   STATIC EFI_PHYSICAL_ADDRESS LoaderEnd[MAX_LOADER_RANGES]  = {0};` | literal `{0}` array init |
| setter | `:44:     LoaderBase[LoaderCount] = Base;` | `Base` param `:33` = AllocatePages out-param token `(EFI_PHYSICAL_ADDRESS)(*Memory)` at caller `:77` |
| setter | `:45:     LoaderEnd[LoaderCount]  = Base + EFI_PAGES_TO_SIZE (Pages);` | `Base` (as above) + page-count→bytes of `Pages` param `:34` (see Task 3) |

Guard + advance (`:40-46` ±0, verbatim):

```
40:   STATIC UINT8                LoaderCount                   = 0;
43:   if (MemoryType == EfiLoaderCode && LoaderCount < MAX_LOADER_RANGES) {
44:     LoaderBase[LoaderCount] = Base;
45:     LoaderEnd[LoaderCount]  = Base + EFI_PAGES_TO_SIZE (Pages);
46:     LoaderCount++;
47:   }
```

No other `LoaderBase`/`LoaderEnd` assignment (incl. `+=`, index varied,
other file) in lib/pkg/Silicium scopes. Only other hits are the read at
`:52:     if (IsWinloadMemory (LoaderBase[i], LoaderEnd[i])) {` (∧ Task 2
chain) and `LoaderCount` uses `:40/:43/:46/:50`. Capacity token:
`KernelErrataPatcherLib.h:17: #define MAX_LOADER_RANGES 64` (harness-pinned);
`KepParseAllocatedMemory` decl ×0 in the header.

## Task 2 — KepParseAllocatedMemory callers (scoped grep, ≤5)

| site | line verbatim | role |
|---|---|---|
| `KernelErrataPatcherLib.c:32` | `KepParseAllocatedMemory (` | definition head (`STATIC` :30, `BOOLEAN` :31, `{` :36, `}` :58) — not a caller |
| `KernelErrataPatcherLib.c:77` | `  if (!KepParseAllocatedMemory ((EFI_PHYSICAL_ADDRESS)(*Memory), Pages, MemoryType)) {` | **sole caller**, inside `KepAllocatePagesHook` (name :62, params `Type/MemoryType/Pages/*Memory` :63-66) |

`STATIC` :30 → no external caller possible from another TU; scoped grep
confirms 2 hits total in lib/pkg/widest scopes (both above), 1 file.
Caller context ±6 (`:71-82` verbatim):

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

Call order vs `:77` (line-context class only; within-file arithmetic,
MATCH WINLOADPARSE1 Task 3 / WINLOADSET1 Task 2):

| step | line | Δ from parse gate :77 |
|---|---|---|
| orig `mOrigAllocatePages (Type, MemoryType, Pages, Memory)` | `:71` | −6 (fills `*Memory` before parse) |
| parse gate `KepParseAllocatedMemory (*Memory, Pages, MemoryType)` | `:77` | 0 |
| restore `gBS->AllocatePages = mOrigAllocatePages;` | `:82` | +5 |
| `DEBUG` winload range | `:89` | +12 |
| unprotect `SetWinloadProtection (FALSE)` | `:92` | +15 |
| patch `ApplyPlatformErrataPatches (mWinloadBase, mWinloadEnd)` | `:99` | +22 |
| reprotect `SetWinloadProtection (TRUE)` | `:102` | +25 |

Hook arming precedes any setter: `ReadyToBootHandler:170-171` installs
`gBS->AllocatePages = KepAllocatePagesHook;` (event created by constructor
`:191`); a FALSE parse returns `EFI_SUCCESS` :78 with `:82/:92/:99/:102`
unreachable that call. Nested chain inside `:77`: save `:43-46` →
re-scan `IsWinloadMemory (LoaderBase[i], LoaderEnd[i])` `:52` → `TRUE` :53.

## Task 3 — LoaderEnd derivation

End assignment verbatim (sole site):

```
45:     LoaderEnd[LoaderCount]  = Base + EFI_PAGES_TO_SIZE (Pages);
```

- Arithmetic: `Base + EFI_PAGES_TO_SIZE (Pages)` — allocation base plus
  page-count-to-bytes conversion of the `Pages` param (`:34 IN UINTN Pages`),
  passed unchanged from the hook's `Pages` arg (`:65`, was forwarded to the
  original `AllocatePages` :71, then to parse :77).
- Size-source class: **AllocatePages page count** (hook arg), not PE/image
  size: tokens `IMAGE_SIZE`, `SizeOfImage`, `SizeOfRawData` ×0 in
  `KepParseAllocatedMemory:30-58` (harness-asserted). Contrast the distinct
  `mWinloadEnd` setter `Winload.c:43` (`mWinloadBase + SectionHeader[i].SizeOfRawData`,
  WINLOADSET1) — different array, different derivation.
- `LoaderEnd[i]` is consumed only as the `End` arg at `:52`; range is
  half-open `[Base, Base+EFI_PAGES_TO_SIZE(Pages))` by source arithmetic.

## UNRESOLVED / gaps

- Runtime: whether any saved `EfiLoaderCode` range ever passes
  `IsWinloadMemory` on hardware — no device log in scope. Source lines only.
- Scopes: KEP lib + SiliciumPkg + Silicium (`.c/.h/.inf/.dec/.dsc/.fdf`);
  binary/generated setters outside those exts not enumerated.
- Cross-file line numbers are call-nesting only; arithmetic above is within-file.
- Setter overwrites on re-entry: each parse call appends (guard `:43`) then
  rescans from `i=0` (`:50-52`, first-match `TRUE` :53 returns early).

## Harness

`scripts/test-loaderbase1.py` (stdlib): pinned sha+len+lines for
KernelErrataPatcherLib.c/.h, Winload.c/.h, MemoryAttribute.c; live asserts
inits :38-40, guard :43, setters :44-45, advance :46, read :52,
`MAX_LOADER_RANGES 64` (.h:17), scoped counts (lib 6f / pkg 93f / Silicium
2513f; LoaderBase 3, LoaderEnd 3, KepParse 2, all 1 file), sole caller :77
in `KepAllocatePagesHook` + order 71<77<82<89<92<99<102 Δ[−6,0,+5,+12,+15,+22,+25],
arm :170-171 + constructor :191, End tokens (`SizeOfImage`/`IMAGE_SIZE`/
`SizeOfRawData` ×0 in :30-58), audit tokens. `--seed` flips `L` of
`LoaderBase[LoaderCount]` in tmp copy (`tmp/phase-loaderbase1/seed-kep.c`,
removed by harness) → pinned sha FAIL rc1, production untouched.
Exit 0/1/2. Runs: `logs/phase-loaderbase1-harness.log` (PASS rc0),
`logs/phase-loaderbase1-seed.log` (FAIL rc1), plus post-cleanup pair.

## Cleanup

Scratch `tmp/phase-loaderbase1/` deleted after runs and verified
absent (`logs/phase-loaderbase1-cleanup.log`); post-cleanup harness
PASS (`logs/phase-loaderbase1-harness-postclean.log`) + `--seed`
FAIL rc1 (`logs/phase-loaderbase1-seed-postclean.log`); LIVE tree
shas unchanged (harness pins).
