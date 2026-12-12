# KEPALLOC1 audit — KepAllocatePagesHook full span (live read)

Lane KEPALLOC1. LIGHT: no builds, no device/flash, no QEMU/network.
Python stdlib grep/read only, `nice -n 10`, ≤45s/probe. Scratch only
`tmp/phase-kepalloc1/` (seed copy inside, removed by harness; dir
deleted at end, verified absent). Logs: `logs/phase-kepalloc1-*.log`.
LIVE tree read-only (hash spots pinned in harness).

Prior anchors (read first, all in `/home/signalss/galaxy-a71-win11arm/`):
LOADERBASE1-AUDIT.md (hook def `KernelErrataPatcherLib.c:32 STATIC`
helper, sole caller `:77`, `LoaderBase` set `:44-45`),
WINLOADPROT1-AUDIT.md (`SetWinloadProtection FALSE:92/TRUE:102` in this
hook, span `:60-108`), KEPHAND1-AUDIT.md (hook table `:62`).

Live path (LIVE = `/home/signalss/a71/uefi`):
`Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/KernelErrataPatcherLib.c`
(199 lines, 5243 B, sha256 `d493a1a3…68ad841`; peers `.h`/`Winload.c`/
`Winload.h`/`MemoryAttribute.c` — full pins in harness).

## Verdict

`KEPALLOC-HOOK-NAMED` — `KepAllocatePagesHook` spans `:60-108`
(49 lines: `EFI_STATUS` :60, `EFIAPI` :61, name :62, `{` :67, `}` :108),
intercepting `AllocatePages (Type, MemoryType, Pages, *Memory)` :63-66.
The hook itself is **NO-FILTER**: every error-free allocation reaches
`KepParseAllocatedMemory` :77 regardless of `MemoryType`.
`EfiLoaderCode` ×0 in span `:60-108`; the filter lives in the callee
helper (`MemoryType == EfiLoaderCode` :43), gating only range-*saving*
(`LoaderBase/End` :44-45), not the call. `SetWinloadProtection` actuals
`:92 FALSE` / `:102 TRUE` — **no drift** vs WINLOADPROT1.

## Task 1 — span table + signature/first-15 (live, verbatim)

| span | lines verbatim | role |
|---|---|---|
| `:60-67` | `EFI_STATUS` / `EFIAPI` / `KepAllocatePagesHook (` / `Type` :63 / `MemoryType` :64 / `Pages` :65 / `*Memory` :66 / `{` :67 | signature + open |
| `:68` | `EFI_STATUS Status;` | local decl |
| `:70-74` | `// Allocate Specified Pages` :70, orig call :71, `EFI_ERROR` :72, `return Status;` :73, `}` :74 | original AllocatePages first |
| `:76-79` | `// Parse Allocated Memory` :76, parse gate :77, `return EFI_SUCCESS;` :78, `}` :79 | parse gate |
| `:81-86` | restore :82, `gBS->Hdr.CRC32 = 0;` :85, `CalculateCrc32` :86 | unhook + CRC fixup |
| `:88-96` | DEBUG range :89, `SetWinloadProtection (FALSE)` :92, error DEBUG :94, `return EFI_SUCCESS;` :95 | unprotect |
| `:98-99` | `// Apply Platform Specific Patches` :98, patch :99 | patch (between FALSE/TRUE) |
| `:101-108` | `SetWinloadProtection (TRUE)` :102, error DEBUG :104, `return EFI_SUCCESS;` :107, `}` :108 | reprotect + close |

First 15 lines of span (`:60-74` verbatim; `Type`/`MemoryType` tokens):

```
60: EFI_STATUS
61: EFIAPI
62: KepAllocatePagesHook (
63:   IN     EFI_ALLOCATE_TYPE     Type,
64:   IN     EFI_MEMORY_TYPE       MemoryType,
65:   IN     UINTN                 Pages,
66:   IN OUT EFI_PHYSICAL_ADDRESS *Memory)
67: {
68:   EFI_STATUS Status;
69:
70:   // Allocate Specified Pages
71:   Status = mOrigAllocatePages (Type, MemoryType, Pages, Memory);
72:   if (EFI_ERROR (Status)) {
73:     return Status;
74:   }
```

Intercept params are the verbatim UEFI `AllocatePages` shape: `Type`
(`EFI_ALLOCATE_TYPE`), `MemoryType` (`EFI_MEMORY_TYPE`), `Pages`
(`UINTN`), `*Memory` (`EFI_PHYSICAL_ADDRESS *`, `IN OUT`) — all four
forwarded unchanged to the original call :71.

## Task 2 — flow lines (live)

### Parse gate `:77` ±8 (`:69-85` verbatim)

```
69:
70:   // Allocate Specified Pages
71:   Status = mOrigAllocatePages (Type, MemoryType, Pages, Memory);
72:   if (EFI_ERROR (Status)) {
73:     return Status;
74:   }
75:
76:   // Parse Allocated Memory
77:   if (!KepParseAllocatedMemory ((EFI_PHYSICAL_ADDRESS)(*Memory), Pages, MemoryType)) {
78:     return EFI_SUCCESS;
79:   }
80:
81:   // Restore Original AllocatePages
82:   gBS->AllocatePages = mOrigAllocatePages;
83:
84:   // Calculate new CRC32
85:   gBS->Hdr.CRC32 = 0;
```

FALSE parse → early `return EFI_SUCCESS;` :78 (`:82/:92/:99/:102`
unreachable that call); TRUE parse → restore original pointer :82
before any patching.

### SetWinloadProtection FALSE/TRUE — drift headline: NONE

| site | actual (live) | WINLOADPROT1 stated | drift |
|---|---|---|---|
| unprotect | `:92:   Status = SetWinloadProtection (FALSE);` | `:92` | none |
| patch between | `:99:   ApplyPlatformErrataPatches (mWinloadBase, mWinloadEnd);` | `:99` | none |
| reprotect | `:102:   Status = SetWinloadProtection (TRUE);` | `:102` | none |

Live context `:89-104` (verbatim):

```
89:   DEBUG ((EFI_D_WARN, "[KEP] Winload .text Memory Range = 0x%p - 0x%p\n", mWinloadBase, mWinloadEnd));
91:   // Unprotect Winload .text Section
92:   Status = SetWinloadProtection (FALSE);
94:     DEBUG ((EFI_D_ERROR, "[KEP] Failed to Unprotect Winload .text Section! Status = %r\n", Status));
99:   ApplyPlatformErrataPatches (mWinloadBase, mWinloadEnd);
101:   // Reprotect Winload .text Section
102:   Status = SetWinloadProtection (TRUE);
104:     DEBUG ((EFI_D_ERROR, "[KEP] Failed to Reprotect Winload .text Section! Status = %r\n", Status));
```

Token literals `FALSE`/`TRUE` direct (no variable); Δ from parse :77 is
+15/+22/+25 for :92/:99/:102 (MATCH LOADERBASE1 order table).

### Original-function call tokens (`mOrigAllocatePages`, ≤10 quoted)

In-span quoted lines: **2** (`:71` call, `:82` restore — both above).
File-wide occurrences (harness-asserted): :21 `STATIC EFI_ALLOCATE_PAGES mOrigAllocatePages = NULL;` (backup decl), :71 call, :82 restore assignment, :167 save in `ReadyToBootHandler` (`mOrigAllocatePages = gBS->AllocatePages;`, outside span).

## Task 3 — MemoryType filter (lines only)

```
64:   IN     EFI_MEMORY_TYPE       MemoryType,
43:   if (MemoryType == EfiLoaderCode && LoaderCount < MAX_LOADER_RANGES) {
```

- `EfiLoaderCode` in hook span `:60-108`: **×0** (harness-asserted).
  `MemoryType` in span: lines `[64, 71, 77]` only (param, forwarded to
  orig :71, forwarded to parse :77) — never compared (`==` ×0 in span).
- `EfiLoaderCode` in file: **×1**, at helper :43 (outside hook span,
  inside callee `KepParseAllocatedMemory:30-58`, `STATIC` :30):
  `if (MemoryType == EfiLoaderCode && LoaderCount < MAX_LOADER_RANGES) {`
- Token verdict: **NO-FILTER in hook; FILTER in callee-save**:
  - *Parse-call trigger*: every `AllocatePages` that survives the
    `EFI_ERROR` check :72-74 reaches :77 — any `Type`, any
    `MemoryType`, any `Pages` (lines :71→:77, no intervening guard).
  - *Range-save trigger*: only `MemoryType == EfiLoaderCode` (and
    `LoaderCount < 64`) at :43 appends `LoaderBase/End` :44-45.
  - *Patch-path trigger*: parse returns TRUE only if a saved range
    passes `IsWinloadMemory (LoaderBase[i], LoaderEnd[i])` :52
    (LOADERBASE1 chain); then :82/:92/:99/:102 run. Non-`EfiLoaderCode`
    allocations still append nothing and re-scan previously saved ranges.

## UNRESOLVED / gaps

- Runtime: whether any saved `EfiLoaderCode` range ever matches
  `IsWinloadMemory` on hardware — no device log in scope. Source only.
- Hook reach from ReadyToBoot arming (`:170-171`) is prior-lane
  (LOADERBASE1/KEPHAND1); not re-proven here beyond span/call tokens.
- `IsWinloadMemory`/`ApplyPlatformErrataPatches` bodies not chased;
  only hook call/flow lines quoted.

## Harness

`scripts/test-kepalloc1.py` (stdlib): pinned sha+len+lines for
KernelErrataPatcherLib.c/.h, Winload.c/.h, MemoryAttribute.c; live
asserts span `:60-108` (49 lines) + sig opens/closes, first-15
`:60-74` tokens (`Type`/`MemoryType`/`Pages`/`*Memory`/orig call),
parse gate :77 ±8 (`:69-85`), `SetWinloadProtection` :92/:102 + patch
:99 actuals vs WINLOADPROT1 (drift none, Δ[+15,+22,+25] vs :77),
`mOrigAllocatePages` file lines [21,71,82,167] / span [71,82],
`MemoryType` span [64,71,77] + `EfiLoaderCode` span ×0 / file [43],
audit tokens. `--seed` flips `K` of `KepAllocatePagesHook` in tmp
copy (`tmp/phase-kepalloc1/seed-kep.c`, removed by harness) → pinned
sha FAIL rc1, production untouched. Exit 0/1/2. Runs:
`logs/phase-kepalloc1-harness.log` (PASS rc0),
`logs/phase-kepalloc1-seed.log` (FAIL rc1), plus post-cleanup pair.

## Cleanup

Scratch `tmp/phase-kepalloc1/` deleted after runs and verified absent
(`logs/phase-kepalloc1-cleanup.log`); post-cleanup harness PASS
(`logs/phase-kepalloc1-harness-postclean.log`) + `--seed` FAIL rc1
(`logs/phase-kepalloc1-seed-postclean.log`); LIVE tree shas unchanged
(harness pins).
