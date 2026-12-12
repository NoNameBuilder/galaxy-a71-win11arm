# MODENTRY1 audit — _ModuleEntryPoint call-order read

Lane MODENTRY1 (LIGHT, read-only). Python stdlib read/grep only,
`nice -n 10`, ≤30 s. No builds, no device/flash, no QEMU/network.
Scratch only `tmp/phase-modentry1/` (seed copy during seeded run, deleted
at end, verified absent). Logs `logs/phase-modentry1-*.log`.
Trees read-only; hash spot stable in harness.

**VERDICT: `MODENTRY-ORDER-NAMED`** — live `PlatformAssemblyInitialize`
`bl :23` precedes `SecEntry` load `:63`/transfer `blr x1 :70`. No EL/stack
setup before first `bl` in `_ModuleEntryPoint` (only `mov x19, x0 :20`).

## Read first (quoted)

PLATASM1-AUDIT.md caller: `ModuleEntryPoint.S:23`
`bl    ASM_PFX (PlatformAssemblyInitialize)` inside
`ASM_FUNC (_ModuleEntryPoint)` `:15`; prototype
`PlatformSecLib.h:13` `PlatformAssemblyInitialize ();`;
live order there `:23 < :63 < :70`.

EL3TARGET1-AUDIT.md write-before-delay order:
FD17-rev specimen `bl PlatformAssemblyInitialize :17 < ldr x0,SecEntry :54 < blr x0 :60`;
live specimen `:23 < ldr x1,SecEntry :63 < blr x1 :70` — order unchanged,
line/register shift only.

## Task 1 — live locate + _ModuleEntryPoint span (first 80 lines)

Live file:
`/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/AArch64/ModuleEntryPoint.S`

| size | lines | sha256 |
|---:|---:|---|
| 1885 B | 73 | `1cb5a13059605947d4b8998279d054a68d788824407f2a19f6a8178509139e39` |

MATCH EL3TARGET1-AUDIT.md hash spot (`1cb5a130...e39`). Span read:
`_ModuleEntryPoint :15` to EOF `:73` (within first 80 lines).

Call/branch lines in order (9/9, `bl`/`blr`/`b*`):

| # | Line | Verbatim |
|---:|---:|---|
| 1 | 23 | `  bl    ASM_PFX (PlatformAssemblyInitialize)` |
| 2 | 33 | `  bl    ASM_PFX (ArmEnableVFP)` |
| 3 | 37 | `1:bl    ASM_PFX (SetupExceptionLevel1)` |
| 4 | 38 | `  b     ASM_PFX (MainEntryPoint)` |
| 5 | 39 | `2:bl    ASM_PFX (SetupExceptionLevel2)` |
| 6 | 40 | `  b     ASM_PFX (MainEntryPoint)` |
| 7 | 57 | `  b.lt  0b` |
| 8 | 70 | `  blr   x1` |
| 9 | 73 | `  b     .` |

## Task 2 — order table

Sequence (numbered, live actuals):

1. `:23  bl    ASM_PFX (PlatformAssemblyInitialize)`
2. `:33  bl    ASM_PFX (ArmEnableVFP)`
3. `:37  bl    ASM_PFX (SetupExceptionLevel1)` (EL1 path) or
   `:39  bl    ASM_PFX (SetupExceptionLevel2)` (EL2 path), each then
   `:38/:40  b     ASM_PFX (MainEntryPoint)`
4. `:63  ldr   x1, =ASM_PFX (SecEntry)` (load, in `MainEntryPoint`)
5. `:64  mov   x0, x19`
6. `:70  blr   x1` (transfer to `SecEntry`)

| Claim | Live actual | Result |
|---|---|---|
| PLATASM1 caller `bl PlatformAssemblyInitialize :23` in `_ModuleEntryPoint :15` | `:15 ASM_FUNC (_ModuleEntryPoint)`, `:23 bl ASM_PFX (PlatformAssemblyInitialize)` | **MATCH** |
| PLATASM1/EL3TARGET1 live `SecEntry` load `:63 < blr x1 :70` | `:63 ldr x1, =ASM_PFX (SecEntry)`, `:70 blr x1` | **MATCH** |
| EL3TARGET1 (and PLATASM1) order `bl PlatformAssemblyInitialize < SecEntry call` | `:23 < :63 < :70` | **MATCH** |
| EL3TARGET1 FD17-rev `:17 < :54 < :60 blr x0` | not live (rev shift only, quoted read-first) | live differs, order same |

Write site (`PlatformAssemblyInitialize`, pristine stub per
PLATASM1/EL3TARGET1) executes before transfer to `SecEntry` live.

## Task 3 — pre-call setup (before first `bl :23`)

Lines `:15-:22` verbatim (7 non-blank, ≤10):

```
15: ASM_FUNC (_ModuleEntryPoint)
16:   // Keep the previous stage's x0 (the device tree the bootloader passes) in a
17:   // callee-saved register; PlatformAssemblyInitialize and ArmEnableVFP may
18:   // clobber x0. SecEntry receives it as its first argument and publishes it as
19:   // gSiliciumEntryArgHobGuid for UniXNURamDiskDxe.
20:   mov   x19, x0
22:   // Do Platform Specific Initialization
```

Only setup instruction before first `bl`: `mov   x19, x0` `:20`
(save previous-stage x0). No stack setup, no EL setup before `:23`.

EL-level tokens (pre-call `:15-:22` / whole file):

| Token | Pre-first-`bl` | Whole file |
|---|---:|---|
| `CurrentEL` | ×0 | ×0 |
| `mrs` | ×0 | ×1 (`:27 1:mrs   x0, sctlr_el1`, after `:23`) |
| `msr` | ×0 | ×1 (`:29 msr   sctlr_el1, x0`) |
| `EL1_OR_EL2` | ×0 | ×2 (`:26`, `:36`, both after `:23`) |
| `mov   sp` / `sp,` | ×0 | ×1 (`:51 mov   sp, x2`, in `MainEntryPoint` after `:42`) |

Stack setup is later, in `MainEntryPoint`: `MOV64/MOV32 :44-:45`,
`add x2, x0, x1 :48`, `mov sp, x2 :51`, clear loop `:54-:57` — all after
the `:38/:40` branch to `MainEntryPoint`, before `SecEntry` `:63`.

## Harness

`scripts/test-modentry1.py` (stdlib only, `nice -n 10`, ≤30 s): live
re-read asserts size/lines/sha, `_ModuleEntryPoint :15`, 9 call/branch
lines verbatim in order, order `:23 < :63 < :70`, pre-call slice
`:15-:22` verbatim, pre-call token ×0s (`CurrentEL`/`mrs`/`msr`/
`EL1_OR_EL2`/`mov sp`) + whole-file token lines, stack `:51`, PLATASM1/
EL3TARGET1 quoted tokens, verdict token, in-run hash stability.
`--seed`: `.S` copied to `tmp/phase-modentry1/seed-ModuleEntryPoint.S`,
`PlatformAssemblyInitialize`→`PlatformAssemblyInitializ9` flip, checks
against seed copy must FAIL rc1.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-modentry1.py` | PASS rc0 fails=0 | `logs/phase-modentry1-harness.log` |
| `python3 scripts/test-modentry1.py --seed` | FAIL as required rc1 | `logs/phase-modentry1-seed.log` |
| cleanup verify absent | `tmp/phase-modentry1/` absent | `logs/phase-modentry1-cleanup.log` |
| post-cleanup rerun | PASS rc0 fails=0 | `logs/phase-modentry1-final.log` |

Cleanup: `tmp/phase-modentry1/` deleted entirely, verified absent before
final run. Deliverables ONLY: this audit, `scripts/test-modentry1.py`,
`logs/phase-modentry1-*.log`.

## Verdict

`MODENTRY-ORDER-NAMED` — live `ModuleEntryPoint.S` (1885 B/73 L,
sha `1cb5a130...e39` MATCH EL3TARGET1): sequence `:23 bl
PlatformAssemblyInitialize` < `:33 bl ArmEnableVFP` < EL1/EL2 setup
`bl :37/:39` + `b MainEntryPoint :38/:40` < stack in `MainEntryPoint`
(`mov sp :51`) < `:63 ldr x1, =SecEntry` < `:70 blr x1`; matches
PLATASM1 caller `:23` and EL3TARGET1 live order. Pre-first-`bl`: only
`mov x19, x0 :20`; `CurrentEL`/`mrs`/`msr`/`EL1_OR_EL2`/stack ×0 before
`:23`. No gaps.
