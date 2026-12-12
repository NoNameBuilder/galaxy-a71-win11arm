# KEPPATCH1 audit — KernelErrataPatcherLib.c patch segment :88-108 (live read)

Lane KEPPATCH1. LIGHT: no builds, no device/flash, no QEMU/network.
Python stdlib grep/read only, `nice -n 10`, ≤30s/probe. Scratch only
`tmp/phase-keppatch1/` (seed copy inside, removed by harness; dir
deleted at end, verified absent). Logs: `logs/phase-keppatch1-*.log`.
LIVE tree read-only (hash spots pinned in harness).

Prior anchors (read first, all in `/home/signalss/galaxy-a71-win11arm/`):
KEPALLOC1-AUDIT.md (hook span `:60-108`, parse `:77`, orig-call `:71`/`:82`,
protect FALSE `:92`/TRUE `:102`, patch `:99`), WINLOADPROT1-AUDIT.md
(same protect lines + `:99` context).

Live path (LIVE = `/home/signalss/a71/uefi`):
`Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/KernelErrataPatcherLib.c`
(199 lines, 5243 B, sha256 `d493a1a3…68ad841`; peers pinned in harness).

## Verdict

`KEPPATCH-SEGMENT-NAMED` — segment `:88-108` live verbatim below;
**no drift** vs KEPALLOC1/WINLOADPROT1: protect FALSE `:92`, patch `:99`,
protect TRUE `:102`. Patch call exactly:
`ApplyPlatformErrataPatches (mWinloadBase, mWinloadEnd);` `:99`
(bare statement, `VOID` fn — no `Status=` capture, no error check).
In KEP dir itself the name has **call only ×1, no def/decl**; def is
external `ErrataPatchesLib`. For a71 chain (`a71.dsc:35` → Moorea →
Qcom) the linked def compiles **empty**: `HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA = 0`
(`MooreaPkg.dsc.inc:20`), so `:99` modifies **×0 bytes** in a71 source
build. Qcom helper source (macro=1) would rewrite matching
`mrs x?, actlr_el1` insns in `[mWinloadBase, mWinloadEnd)` (Task 2).

## Task 1 — segment :88-108 live (MATCH KEPALLOC1 tokens, no drift)

Full segment `:88-108` verbatim (21 lines):

```
88:   // Show Winload .text Memory Range
89:   DEBUG ((EFI_D_WARN, "[KEP] Winload .text Memory Range = 0x%p - 0x%p\n", mWinloadBase, mWinloadEnd));
90:
91:   // Unprotect Winload .text Section
92:   Status = SetWinloadProtection (FALSE);
93:   if (EFI_ERROR (Status)) {
94:     DEBUG ((EFI_D_ERROR, "[KEP] Failed to Unprotect Winload .text Section! Status = %r\n", Status));
95:     return EFI_SUCCESS;
96:   }
97:
98:   // Apply Platform Specific Patches
99:   ApplyPlatformErrataPatches (mWinloadBase, mWinloadEnd);
100:
101:   // Reprotect Winload .text Section
102:   Status = SetWinloadProtection (TRUE);
103:   if (EFI_ERROR (Status)) {
104:     DEBUG ((EFI_D_ERROR, "[KEP] Failed to Reprotect Winload .text Section! Status = %r\n", Status));
105:   }
106:
107:   return EFI_SUCCESS;
108: }
```

| token site | live actual | KEPALLOC1/WINLOADPROT1 stated | drift |
|---|---|---|---|
| unprotect | `:92:   Status = SetWinloadProtection (FALSE);` | `:92` | none |
| patch call | `:99:   ApplyPlatformErrataPatches (mWinloadBase, mWinloadEnd);` | `:99` | none |
| reprotect | `:102:   Status = SetWinloadProtection (TRUE);` | `:102` | none |

Patch is between FALSE/TRUE (unprotect → patch → reprotect), after
parse gate `:77` + restore `:82` (KEPALLOC1); header comment `:98`
`// Apply Platform Specific Patches`. Args are file-scope globals
`mWinloadBase`/`mWinloadEnd` (extern decl `:27-28`), not locals.

## Task 2 — patch function def

### Scoped KEP dir grep: call only, NO-DEF-IN-KEPDIR

Scoped dir `Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/`
(6 files: `.c/.h/.inf`, `MemoryAttribute.c`, `Winload.c/.h`):
`ApplyPlatformErrataPatches` hits = **×1**, only the call
`KernelErrataPatcherLib.c:99`. No definition, no decl in that dir.
Decl is external: `Silicon/Silicium/SiliciumPkg/Include/Library/ErrataPatchesLib.h:10-14`
(`VOID` / `ApplyPlatformErrataPatches (` / `IN EFI_PHYSICAL_ADDRESS Base,` /
`IN EFI_PHYSICAL_ADDRESS End`), included at KEP.c:13
`#include <Library/ErrataPatchesLib.h>`.

Widened tree grep (same fn, `.c/.h` only) finds exactly:

| impl | path | def line |
|---|---|---|
| Qcom (a71 chain, below) | `Silicon/Qualcomm/QcomPkg/Library/ErrataPatchesLib/ErrataPatchesLib.c` | `:45` |
| Samsung (contrast, not a71 chain) | `Silicon/Samsung/SamsungPkg/Library/ErrataPatchesLib/ErrataPatchesLib.c` | `:45` |
| Null stub (Silicium default) | `Silicon/Silicium/SiliciumNullPkg/Library/ErrataPatchesLibNull/ErrataPatchesNull.c` | `:11` (`return;` `:15`) |
| decl | `Silicon/Silicium/SiliciumPkg/Include/Library/ErrataPatchesLib.h` | `:11` |

### a71 link chain (which def compiles)

```
35: !include MooreaPkg/MooreaPkg.dsc.inc                                   (Platforms/Samsung/a71Pkg/a71.dsc)
20:   HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA         = 0                        (Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc)
25: !include QcomPkg/QcomPkg.dsc.inc                                        (MooreaPkg.dsc.inc)
37:   ErrataPatchesLib|QcomPkg/Library/ErrataPatchesLib/ErrataPatchesLib.inf (Silicon/Qualcomm/QcomPkg/QcomPkg.dsc.inc)
```

No `HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA` override in `a71.dsc` (×0,
harness-asserted). Contrast defaults: SiliciumPkg.dsc.inc:244 maps
`ErrataPatchesLib` → Null; SamsungPkg.dsc.inc:59 → Samsung impl —
neither on a71 chain.

### Definition (Qcom impl) first 20 lines from def start, verbatim `:44-63`

```
44: VOID
45: ApplyPlatformErrataPatches (
46:   IN EFI_PHYSICAL_ADDRESS Base,
47:   IN EFI_PHYSICAL_ADDRESS End)
48: {
49: #if HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA == 1
50:   // Apply ACTLR_EL1 Errata Patch
51:   ApplyReadActlrEl1Patch (Base, End);
52: #endif
53: }
54:
55: VOID
56: GetPlatformShellCode (
57:   OUT UINT8 **ShellCode,
58:   OUT UINTN  *ShellCodeSize)
59: {
60:   // Pass Shell Code Data
61:   *ShellCode     = TransferToKernelShellCode;
62:   *ShellCodeSize = sizeof (TransferToKernelShellCode);
63: }
```

### What it modifies (helper tokens ≤10, Qcom `ApplyReadActlrEl1Patch`)

```
15: #if HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA == 1
22:   for (EFI_PHYSICAL_ADDRESS Current = Base; Current < End; Current += ARM64_INSTRUCTION_LENGTH) {
24:     UINT32 Instruction = ARM64_INSTRUCTION (Current);
27:     if ((Instruction & ~0x1F) != 0xD5381020) {
32:     ARM64_INSTRUCTION (Current) = 0xD2800000 | (Instruction & 0x1F);
35:     WriteBackInvalidateDataCacheRange ((VOID *)Current, ARM64_INSTRUCTION_LENGTH);
36:     InvalidateInstructionCacheRange   ((VOID *)Current, ARM64_INSTRUCTION_LENGTH);
39:     DEBUG ((EFI_D_WARN, "[WINLOAD] Patched ACTLR_EL1 Instruction at 0x%p\n", Current));
49: #if HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA == 1
```

- Region: `[Base, End)` stepped by `ARM64_INSTRUCTION_LENGTH` :22;
  at `:99` those are `mWinloadBase..mWinloadEnd` (Winload `.text`,
  WINLOADPROT1 Tasks 1-2). Size var at call site: none explicit —
  end-minus-base only in callee loop bound.
- Pattern: `(Instruction & ~0x1F) == 0xD5381020` :27 =
  `mrs x?, actlr_el1` (comment :26), low 5 bits = dest reg preserved.
- Write: `ARM64_INSTRUCTION (Current) = 0xD2800000 | (Instruction & 0x1F);` :32
  = `mov x?, #0x0` (comment :31), one instruction per hit, then
  data/instruction cache flush :35-36.
- **a71 compiled effect: ×0 bytes.** Macro `= 0` (Moorea :20) ifdefs
  out both helper `:15-42` and its call `:49-52`; def body `:48-53`
  empty. Samsung impl analogous (`mrs x?, cntfrq_el0` → `mov x?, 25952256`,
  `0xD53BE000`/`0xD2A03180`) but off-chain — not asserted for a71.

## Task 3 — error path after patch call (`:103-108`)

```
103:   if (EFI_ERROR (Status)) {
104:     DEBUG ((EFI_D_ERROR, "[KEP] Failed to Reprotect Winload .text Section! Status = %r\n", Status));
105:   }
106:
107:   return EFI_SUCCESS;
108: }
```

- Reprotect failure: DEBUG token only — `"[KEP] Failed to Reprotect Winload .text Section! Status = %r\n"` :104.
  No `return` inside `:103-105` branch (return tokens in `:103-108` =
  ×1, only unconditional `return EFI_SUCCESS;` :107). Failure still
  returns `EFI_SUCCESS`.
- Patch call itself (`:99`): error tokens **×0** — `VOID` return
  (header :10), no `Status =`, no `EFI_ERROR`/DEBUG guard between
  `:99` and `:102`. Patch failure (if any) unobservable at this site.
- Contrast unprotect `:93-95`: `EFI_ERROR` → DEBUG :94 + early
  `return EFI_SUCCESS;` :95, skipping patch+reprotect entirely.

## UNRESOLVED / gaps

- Linked binary not proven: no build in scope (CAPS); macro=0/empty-body
  is source-level config claim via DSC chain, not disassembly.
- Runtime: whether `:99` is ever reached (parse-TRUE gate :77) and
  whether any `[KEP] Patched` DEBUG fires on hardware with macro=1
  build — no device log in scope. Source only.
- `ARM64_INSTRUCTION`/`ARM64_INSTRUCTION_LENGTH` macro bodies not
  chased (AssemblyUtilsLib); instruction width value not asserted.
- Other platform `ErrataPatchesLib` mappings outside a71 chain
  (Samsung/Null/Qcom-other-SoC macros) enumerated by grep only;
  Samsung body quoted by contrast, not deep-read.

## Harness

`scripts/test-keppatch1.py` (stdlib): pinned sha+len+lines for
KernelErrataPatcherLib.c/.h, ErrataPatchesLib.h, Qcom+Samsung+Null
ErrataPatchesLib.c, MooreaPkg.dsc.inc, QcomPkg.dsc.inc, a71.dsc;
live asserts segment `:88-108` (21 lines) exact tokens
`:92/:99/:102` (drift none), scoped KEP-dir grep ×1 call-only,
decl `:10-14` + include `:13`, Qcom def `:44-53`/`:44-63` + helper
tokens `:15/:22/:24/:27/:32/:35/:36`, a71 chain `:35→:20=0/:25→:37`
+ no a71 override, error path `:103-108` (DEBUG :104 verbatim,
return ×1 at :107, patch-error tokens ×0), audit tokens.
`--seed` flips `A` of `ApplyPlatformErrataPatches` in tmp copy
(`tmp/phase-keppatch1/seed-kep.c`, removed by harness) → pinned
sha FAIL rc1, production untouched. Exit 0/1/2. Runs:
`logs/phase-keppatch1-harness.log` (PASS rc0),
`logs/phase-keppatch1-seed.log` (FAIL rc1), plus post-cleanup pair.

## Cleanup

Scratch `tmp/phase-keppatch1/` deleted after runs and verified absent
(`logs/phase-keppatch1-cleanup.log`); post-cleanup harness PASS
(`logs/phase-keppatch1-harness-postclean.log`) + `--seed` FAIL rc1
(`logs/phase-keppatch1-seed-postclean.log`); LIVE tree shas unchanged
(harness pins).
