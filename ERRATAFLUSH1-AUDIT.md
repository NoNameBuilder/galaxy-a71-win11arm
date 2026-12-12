# ERRATAFLUSH1 audit — flush function defs census (live grep)

Lane ERRATAFLUSH1. LIGHT: no builds, no device/flash, no QEMU/network.
Python stdlib grep/read only, `nice -n 10`, ≤45s. Scratch only
`tmp/phase-errataflush1/` (seed copy inside, removed by harness; dir
deleted at end, verified absent). Logs: `logs/phase-errataflush1-*.log`.
LIVE tree read-only (hash spots pinned in harness).

Prior anchors (read first): ERRATAHELPER1-AUDIT.md — Qcom
`ErrataPatchesLib.c:35-36` calls `WriteBackInvalidateDataCacheRange` +
`InvalidateInstructionCacheRange`, step `:22`, segment `:11-42` MATCH;
ERRATAPATCH1-AUDIT.md — same def file context (Qcom `ErrataPatchesLib.c`,
63 lines, 1618 B, sha256 `93abd8ce…fbe37a`). Both re-read live below.

Live def path (LIVE = `/home/signalss/a71/uefi`):
`Mu_Basecore/ArmPkg/Library/ArmCacheMaintenanceLib/ArmCacheMaintenanceLib.c`
(148 lines, 2602 B, sha256 `023a564661f545cd71457291252cb01b2ae6d5585dc4adb421af829f195a378b`).

Scopes (task: ArmPkg + SiliciumPkg): `Mu_Basecore/ArmPkg/`
(123 `.c/.h` files: 72 `.c`, 51 `.h`) +
`Silicon/Silicium/SiliciumPkg/` (70 `.c/.h` files: 34 `.c`, 36 `.h`).

## Verdict

`ERRATAFLUSH-DEFS-NAMED` — 1 definition site per function (≤2 cap),
both in the one ArmCacheMaintenanceLib.c file, signatures below.
**Boot priority note:** the Qcom call site (`ErrataPatchesLib.c:35-36`)
sits inside the helper guarded by
`#if HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA == 1` (value `= 0` per
ERRATAPATCH1 chain), so that call site compiles out in a71 build;
the definitions here are unconditional in their file (no `#if`
around `:59-82` / `:93-107`) and are the live EDK2 cache-range
implementations used by scoped callers.

## Task 1 — definition sites (≤2 per function, signature first 3 lines)

| Function | Def site | Signature first 3 lines verbatim |
|---|---|---|
| `InvalidateInstructionCacheRange` | `Mu_Basecore/ArmPkg/Library/ArmCacheMaintenanceLib/ArmCacheMaintenanceLib.c:59-61` (1 of 1) | `59: VOID *` / `60: EFIAPI` / `61: InvalidateInstructionCacheRange (` |
| `WriteBackInvalidateDataCacheRange` | `Mu_Basecore/ArmPkg/Library/ArmCacheMaintenanceLib/ArmCacheMaintenanceLib.c:93-95` (1 of 1) | `93: VOID *` / `94: EFIAPI` / `95: WriteBackInvalidateDataCacheRange (` |

Continuation lines (both): `:62` / `:96`
`  IN      VOID   *Address,`, `:63` / `:97` `  IN      UINTN  Length`,
`:64` / `:98` `  )`, `:65` / `:99` `{`.

## Task 2 — caller counts (scoped hits, excluding definition file)

Scoped substring hits over `.c/.h` in ArmPkg + SiliciumPkg:

| Function | Scoped total hits | Def hits | Caller hits excl. def file |
|---|---|---|---|
| `WriteBackInvalidateDataCacheRange` | ×7 | ×1 (`ArmCacheMaintenanceLib.c:95`) | ×6 |
| `InvalidateInstructionCacheRange` | ×4 | ×1 (`ArmCacheMaintenanceLib.c:61`) | ×3 |

Caller sites (actuals, scoped):

- `WriteBackInvalidateDataCacheRange` ×6:
  `Mu_Basecore/ArmPkg/Drivers/CpuDxe/CpuDxe.c:117`,
  `Mu_Basecore/ArmPkg/Drivers/CpuDxe/CpuMmuCommon.c:315`,
  `Silicon/Silicium/SiliciumPkg/Library/FrameBufferSerialPortLib/FrameBufferSerialPortLib.c:276`,
  `Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/Winload.c:209`,
  `Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/Winload.c:211`,
  `Silicon/Silicium/SiliciumPkg/Applications/UFPLoader/UFPPatch.c:44`.
- `InvalidateInstructionCacheRange` ×3:
  `Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/Winload.c:210`,
  `Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/Winload.c:212`,
  `Silicon/Silicium/SiliciumPkg/Applications/UFPLoader/UFPPatch.c:45`.

Re-verify (outside scopes, Qcom file): **MATCH, no drift** —
`ErrataPatchesLib.c:35`:
`WriteBackInvalidateDataCacheRange ((VOID *)Current, ARM64_INSTRUCTION_LENGTH);`
and `ErrataPatchesLib.c:36`:
`InvalidateInstructionCacheRange   ((VOID *)Current, ARM64_INSTRUCTION_LENGTH);`
(×1 each in that file, pinned sha unchanged). Counting that file
in would add ×1 caller each (totals ×8 / ×5, callers ×7 / ×4).

## Task 3 — prototype header

×0 per function on token basis: literal function-name substring
search over all 87 scoped `.h` files (51 ArmPkg + 36 SiliciumPkg)
returns ×0 hits for `WriteBackInvalidateDataCacheRange` and ×0 for
`InvalidateInstructionCacheRange`. No declaration path+line exists
inside the scoped trees to quote. Def file includes
`<Library/ArmLib.h>` at `ArmCacheMaintenanceLib.c:10`; that header
is not under scoped `ArmPkg/Include/` (no such file), so prototype
resolution is outside scope (see gaps).

## UNRESOLVED / gaps

- Prototype header: ×0 in scoped `.h` (token basis above); declaring
  header lives outside ArmPkg/SiliciumPkg scopes, not chased.
- Linked library instance for a71 build (which
  CacheMaintenanceLib instance binds) not audited — no build (CAPS).
- ASM helpers called by defs (`ArmCleanInvalidateDataCacheEntryByMVA`,
  `ArmInvalidateInstructionCacheEntryToPoUByMVA`, etc.) not chased.
- Compiled/boot effect of Qcom `:35-36` call site carried from
  ERRATAHELPER1/ERRATAPATCH1 macro chain only; no device log.

## Harness

`scripts/test-errataflush1.py` (stdlib): pinned sha+len+lines for
ArmPkg `ArmCacheMaintenanceLib.c` + Qcom `ErrataPatchesLib.c`;
live re-grep of both scopes (`.c/.h`) asserts def sites/signatures,
scoped total/caller hit lists (actuals), prototype `.h` ×0, Qcom
`:35`/`:36` verbatim + MATCH, audit tokens. `--seed` flips `W` of
`WriteBackInvalidateDataCacheRange` in tmp copy of def file
(`tmp/phase-errataflush1/seed-armcache.c`, removed by harness)
→ pinned sha FAIL rc1, production untouched. Exit 0/1/2. Runs:
`logs/phase-errataflush1-harness.log` (PASS rc0),
`logs/phase-errataflush1-seed.log` (FAIL rc1), plus post-cleanup pair.

## Cleanup

Scratch `tmp/phase-errataflush1/` deleted after runs and verified absent
(`logs/phase-errataflush1-cleanup.log`); post-cleanup harness PASS
(`logs/phase-errataflush1-harness-postclean.log`) + `--seed` FAIL rc1
(`logs/phase-errataflush1-seed-postclean.log`); LIVE tree shas unchanged
(harness pins).
