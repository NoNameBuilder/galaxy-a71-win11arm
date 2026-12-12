# ERRATAPATCH1 audit — ApplyPlatformErrataPatches definition (live read)

Lane ERRATAPATCH1. LIGHT: no builds, no device/flash, no QEMU/network.
Python stdlib grep/read only, `nice -n 10`, ≤45s/probe. Scratch only
`tmp/phase-erratapatch1/` (seed copy inside, removed by harness; dir
deleted at end, verified absent). Logs: `logs/phase-erratapatch1-*.log`.
LIVE tree read-only (hash spots pinned in harness).

Prior anchor (read first): KEPPATCH1-AUDIT.md — caller
`KernelErrataPatcherLib.c:99` call-only, external Qcom def
`ErrataPatchesLib.c:44-53` via a71→Moorea→Qcom chain, scan `[Base,End)`
pattern `0xD5381020` write `0xD2800000|reg`,
`HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA=0` macro. All re-read live below,
no drift vs KEPPATCH1 quotes.

Live def path (LIVE = `/home/signalss/a71/uefi`):
`Silicon/Qualcomm/QcomPkg/Library/ErrataPatchesLib/ErrataPatchesLib.c`
(63 lines, 1618 B, sha256 `93abd8ce…fbe37a`; peers pinned in harness).

## Verdict

`ERRATAPATCH-DEF-NAMED` — definition, scan loop, pattern, write and
macro gate all live-named in table below. **Boot priority note:**
a71 chain compiles this def **empty** (macro `= 0`, Moorea `:20`), so
`:99` patch call modifies ×0 bytes in a71 source build; the scan/write
body exists only under `#if HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA == 1`.

| Item | Live site | Verbatim / value |
|---|---|---|
| Def signature | `ErrataPatchesLib.c:44-53` | `VOID` `:44`, `ApplyPlatformErrataPatches (` `:45`, `IN EFI_PHYSICAL_ADDRESS Base,` `:46`, `IN EFI_PHYSICAL_ADDRESS End)` `:47`, `{` `:48`, helper call `:51`, `}` `:53` |
| Def #if guard | `ErrataPatchesLib.c:49` | `#if HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA == 1` (body `:50-51`, `#endif` `:52`) |
| Helper guard | `ErrataPatchesLib.c:15` | `#if HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA == 1` (helper `:15-42`) |
| Scan loop | `ErrataPatchesLib.c:22` | `for (EFI_PHYSICAL_ADDRESS Current = Base; Current < End; Current += ARM64_INSTRUCTION_LENGTH) {` |
| Read insn | `ErrataPatchesLib.c:24` | `UINT32 Instruction = ARM64_INSTRUCTION (Current);` |
| Pattern match | `ErrataPatchesLib.c:27` | `if ((Instruction & ~0x1F) != 0xD5381020) {` (= `mrs x?, actlr_el1`, comment `:26`) |
| Write patched insn | `ErrataPatchesLib.c:32` | `ARM64_INSTRUCTION (Current) = 0xD2800000 \| (Instruction & 0x1F);` (= `mov x?, #0x0`, comment `:31`) |
| Cache flush | `ErrataPatchesLib.c:35-36` | `WriteBackInvalidateDataCacheRange ((VOID *)Current, ARM64_INSTRUCTION_LENGTH);` / `InvalidateInstructionCacheRange   ((VOID *)Current, ARM64_INSTRUCTION_LENGTH);` |
| Progress DEBUG | `ErrataPatchesLib.c:39` | `DEBUG ((EFI_D_WARN, "[WINLOAD] Patched ACTLR_EL1 Instruction at 0x%p\n", Current));` |
| Macro definition (a71 chain value) | `Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc:20` | `  HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA         = 0` |
| Count var/token | `ErrataPatchesLib.c` whole file | `Count` ×0 (loop cursor `Current` only; no patched-count increment) |
| a71 override | `Platforms/Samsung/a71Pkg/a71.dsc` | `HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA` ×0 |

## Task 1 — ApplyPlatformErrataPatches span + scan loop (live verbatim)

Definition span `:44-53` (10 lines):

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
```

Helper that does the scan (def callees the helper; scan-loop lines):

```
15: #if HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA == 1
16: VOID
17: ApplyReadActlrEl1Patch (
18:   IN EFI_PHYSICAL_ADDRESS Base,
19:   IN EFI_PHYSICAL_ADDRESS End)
20: {
21:   // Go thru Winload Memory
22:   for (EFI_PHYSICAL_ADDRESS Current = Base; Current < End; Current += ARM64_INSTRUCTION_LENGTH) {
23:     // Get Current Instruction
24:     UINT32 Instruction = ARM64_INSTRUCTION (Current);
25:
26:     // Verify Instruction | mrs x?, actlr_el1
27:     if ((Instruction & ~0x1F) != 0xD5381020) {
28:       continue;
29:     }
30:
31:     // Replace Instruction | mov x?, #0x0
32:     ARM64_INSTRUCTION (Current) = 0xD2800000 | (Instruction & 0x1F);
33:
34:     // Flush Cache
35:     WriteBackInvalidateDataCacheRange ((VOID *)Current, ARM64_INSTRUCTION_LENGTH);
36:     InvalidateInstructionCacheRange   ((VOID *)Current, ARM64_INSTRUCTION_LENGTH);
37:
38:     // Show Progress
39:     DEBUG ((EFI_D_WARN, "[WINLOAD] Patched ACTLR_EL1 Instruction at 0x%p\n", Current));
40:   }
41: }
42: #endif
```

- Region `[Base, End)` :22, stepped `ARM64_INSTRUCTION_LENGTH`.
- Pattern constant `:27` verbatim `0xD5381020` masked `~0x1F`
  (low 5 bits dest reg preserved into write `:32`).

## Task 2 — macro gate (scoped grep + def-file guards ±4)

Scoped grep for `HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA`
(`.c/.h/.dsc/.inc/.inf`, stdlib walk, LIVE tree):

| Scope | Files scanned | Hits |
|---|---|---|
| `Silicon/Qualcomm/QcomPkg/Library/ErrataPatchesLib/` | 8 | ×3: `ErrataPatchesLib.c:15`, `ErrataPatchesLib.c:49`, `ShellCode.h:14` (all `#if … == 1`) |
| `Silicon/Qualcomm/MooreaPkg/` | 6 | ×1: `MooreaPkg.dsc.inc:20` definition |
| `Silicon/Qualcomm/QcomPkg/` | 81 | ×4: above ×3 + `QcomPkg.dsc.inc:13` CC_FLAGS propagation `-D HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA=$(HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA)` |
| `Platforms/Samsung/a71Pkg/` | 20 | ×0 (no a71 override) |
| `Silicon/Silicium/SiliciumPkg/` | 96 | ×0 |

Definition (value actual, a71 chain):

```
MooreaPkg.dsc.inc:20:   HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA         = 0
```

Chain (KEPPATCH1, re-pinned in harness): `a71.dsc:35` →
`MooreaPkg.dsc.inc:20` (`= 0`) → `:25` → `QcomPkg.dsc.inc:37`
`ErrataPatchesLib|QcomPkg/Library/ErrataPatchesLib/ErrataPatchesLib.inf`.

#if guard in def file ±4 — helper guard `:15` (lines `:11-19`):

```
11: #include <Library/AssemblyUtilsLib.h>
12:
13: #include "ShellCode.h"
14:
15: #if HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA == 1
16: VOID
17: ApplyReadActlrEl1Patch (
18:   IN EFI_PHYSICAL_ADDRESS Base,
19:   IN EFI_PHYSICAL_ADDRESS End)
```

#if guard in def file ±4 — def guard `:49` (lines `:45-53`):

```
45: ApplyPlatformErrataPatches (
46:   IN EFI_PHYSICAL_ADDRESS Base,
47:   IN EFI_PHYSICAL_ADDRESS End)
48: {
49: #if HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA == 1
50:   // Apply ACTLR_EL1 Errata Patch
51:   ApplyReadActlrEl1Patch (Base, End);
52: #endif
53: }
```

Extra scoped guard outside def file (not in def span):
`ShellCode.h:14: #if HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA == 1`.

## Task 3 — write lines (≤8 quoted)

```
31:     // Replace Instruction | mov x?, #0x0
32:     ARM64_INSTRUCTION (Current) = 0xD2800000 | (Instruction & 0x1F);
34:     // Flush Cache
35:     WriteBackInvalidateDataCacheRange ((VOID *)Current, ARM64_INSTRUCTION_LENGTH);
36:     InvalidateInstructionCacheRange   ((VOID *)Current, ARM64_INSTRUCTION_LENGTH);
```

- Write statement ×1 in file (`ARM64_INSTRUCTION (Current) =` :32 only).
- Cache flush ×2 (`WriteBackInvalidateDataCacheRange` :35,
  `InvalidateInstructionCacheRange` :36), then DEBUG `:39`.
- Count token ×0: no `Count` increment/accumulator in def file;
  per-hit actions only (write + flush + DEBUG inside loop `:22-40`).

## UNRESOLVED / gaps

- Linked binary not proven: no build in scope (CAPS); macro=0/empty-body
  is source-level DSC-chain claim, not disassembly.
- `ARM64_INSTRUCTION` / `ARM64_INSTRUCTION_LENGTH` macro bodies not
  chased (AssemblyUtilsLib); instruction width value not asserted.
- `ShellCode.h:14` guard found by scoped grep; its body not deep-read
  (outside def-file tasks).
- Runtime: whether caller `:99` reached on hardware — no device log.

## Harness

`scripts/test-erratapatch1.py` (stdlib): pinned sha+len+lines for
Qcom `ErrataPatchesLib.c`, `MooreaPkg.dsc.inc`, `QcomPkg.dsc.inc`,
`a71.dsc`, caller `KernelErrataPatcherLib.c`; live asserts def span
`:44-53`, helper/scan `:15/:22/:24/:27`, guards ±4 (`:11-19`, `:45-53`),
macro scoped-grep hit lists (5 scopes above), write `:32` + flush
`:35-36` + `Count` ×0, audit tokens. `--seed` flips `A` of
`ApplyPlatformErrataPatches` in tmp copy
(`tmp/phase-erratapatch1/seed-errata.c`, removed by harness) → pinned
sha FAIL rc1, production untouched. Exit 0/1/2. Runs:
`logs/phase-erratapatch1-harness.log` (PASS rc0),
`logs/phase-erratapatch1-seed.log` (FAIL rc1), plus post-cleanup pair.

## Cleanup

Scratch `tmp/phase-erratapatch1/` deleted after runs and verified absent
(`logs/phase-erratapatch1-cleanup.log`); post-cleanup harness PASS
(`logs/phase-erratapatch1-harness-postclean.log`) + `--seed` FAIL rc1
(`logs/phase-erratapatch1-seed-postclean.log`); LIVE tree shas unchanged
(harness pins).
