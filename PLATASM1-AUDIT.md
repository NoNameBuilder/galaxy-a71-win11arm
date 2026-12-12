# PLATASM1 audit — PlatformAssemblyInitialize definition + callers census

Lane PLATASM1 (LIGHT, read-only). Python stdlib grep/read only,
`nice -n 10`, ≤45 s. No builds, no device/flash, no QEMU/network.
Scratch only `tmp/phase-platasm1/` (seed copy during seeded run, deleted
at end, verified absent). Logs `logs/phase-platasm1-*.log`. Source trees
read-only; in-run `.S` hash stable.

**VERDICT: `PLATASM-CALLERS-NAMED`** — in-scope (RennellPkg +
SiliciumPkg, Sec subset): definition ×1, actual caller `bl` ×1,
prototype ×1, comment mention ×1 (4 hit lines, 3 files). No gaps in scope.

## Read first (quoted)

PLATSECS1-AUDIT.md: `.S` row (:32) `AArch64/PlatformHelper.S` 212 B /
10 lines, sha256 `a550e226...db8`; sole label (:60-63, :104-107)
`ASM_FUNC (PlatformAssemblyInitialize)` :8; full path (:34)
`/home/signalss/a71/uefi/Silicon/Qualcomm/RennellPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S`.

EL3TARGET1-AUDIT.md caller context (quoted there; el3 not re-derived):
hakios FD17-rev specimen (:131-136) `_ModuleEntryPoint` `bl
PlatformAssemblyInitialize :17 < SecEntry load :54 < blr x0 :60`;
live specimen (:147-151) same order at `:23 < :63 < :70 blr x1`.
Live grep below re-reads the live tree and matches the live specimen.

## Task 1 — .S sha verify + full read (10 lines verbatim)

Live file:
`/home/signalss/a71/uefi/Silicon/Qualcomm/RennellPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S`

| Item | Expected (PLATSECS1) | Live actual | Match |
|---|---|---|---|
| size | 212 B | 212 B | YES |
| lines | 10 | 10 | YES |
| sha256 | `a550e2262b9426ae46e2e1da5225ec57d1a1740c0ed79845c06c5f4ed6137db8` | `a550e2262b9426ae46e2e1da5225ec57d1a1740c0ed79845c06c5f4ed6137db8` | **MATCH** |

Verbatim (all 10 lines):

```
1: //
2: // Copyright (c) 2012-2013, ARM Limited. All rights reserved.
3: // SPDX-License-Identifier: BSD-2-Clause-Patent
4: //
5:
6: #include <AsmMacroLib.h>
7:
8: ASM_FUNC (PlatformAssemblyInitialize)
9:   // Nothing to do Here.
10:   ret
```

Sole label/definition: `:8 ASM_FUNC (PlatformAssemblyInitialize)`;
body is comment + `ret` only. Token `PlatformAssemblyInitialize` ×1 in file.

## Task 2 — scoped grep: definition + caller sites

Scopes (live `/home/signalss/a71/uefi/...`, case-sensitive substring per line):

| Scope | Dir | Files walked | Hit lines |
|---|---|---:|---:|
| RennellPkg | `Silicon/Qualcomm/RennellPkg/` | 7 | 1 |
| SiliciumPkg | `Silicon/Silicium/SiliciumPkg/` | 108 | 3 |
| Sec (subset of SiliciumPkg) | `Silicon/Silicium/SiliciumPkg/Sec/` | 7 | 2 |
| Union (RennellPkg+SiliciumPkg, non-overlap) | — | 115 | 4 |

Census table (all in-scope hit lines, ≤10):

| # | Class | Path (live, under `/home/signalss/a71/uefi/`) | Line |
|---|---|---|---:|
| 1 | definition | `Silicon/Qualcomm/RennellPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S` | 8: `ASM_FUNC (PlatformAssemblyInitialize)` |
| 2 | comment mention (not a call) | `Silicon/Silicium/SiliciumPkg/Sec/AArch64/ModuleEntryPoint.S` | 17: `// callee-saved register; PlatformAssemblyInitialize and ArmEnableVFP may` |
| 3 | **caller (actual `bl`)** | `Silicon/Silicium/SiliciumPkg/Sec/AArch64/ModuleEntryPoint.S` | 23: `bl    ASM_PFX (PlatformAssemblyInitialize)` |
| 4 | prototype (Task 3) | `Silicon/Silicium/SiliciumPkg/Include/Library/PlatformSecLib.h` | 13: `PlatformAssemblyInitialize ();` |

Caller function/context: enclosing `ASM_FUNC (_ModuleEntryPoint)` :15
in `ModuleEntryPoint.S`; call at :23 is early platform init inside
`_ModuleEntryPoint`, before the live `SecEntry` load :63 / `blr x1` :70
(EL3TARGET1 live-specimen order quoted above). ±4 lines around :23 verbatim:

```
19:   // gSiliciumEntryArgHobGuid for UniXNURamDiskDxe.
20:   mov   x19, x0
21:
22:   // Do Platform Specific Initialization
23:   bl    ASM_PFX (PlatformAssemblyInitialize)
24:
25:   // Disable SPAN
26:   EL1_OR_EL2 (x0)
27: 1:mrs   x0, sctlr_el1
```

Comment :17 context (:16-19) warns `PlatformAssemblyInitialize` may
clobber x0, hence `mov x19, x0` :20 saves previous-stage x0 first.
No other `bl`/call sites in scope; :17 is mention-only.

## Task 3 — prototype / declaration

Declaration site ×1 in scope (header token `PlatformSecLib.h`):

`/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Include/Library/PlatformSecLib.h`

```
9: /**
10:   This Function Executes Platform Specific Assembly Code.
11: **/
12: VOID
13: PlatformAssemblyInitialize ();
```

`VOID` return (:12) + name + `();` (:13). Header hit count ==1 at :13.
No other declaration lines in RennellPkg/SiliciumPkg scope (union grep
above accounts for all 4 hit lines). The `.S` caller uses
`ASM_PFX (PlatformAssemblyInitialize)` (:23), not the C prototype.

## Harness

`scripts/test-platasm1.py` (stdlib only, `nice -n 10`, ≤30 s): live
re-grep of RennellPkg+SiliciumPkg (Sec subset) asserts scope file counts
7/108/7, `.S` sha/size/lines + full 10 lines verbatim, definition :8,
caller :23 (+-4 context :19-:27, enclosing `_ModuleEntryPoint` :15,
order :23<:63<:70), comment :17, prototype :13 (VOID :12), union hits==4,
PLATSECS1/EL3TARGET1 quoted tokens, this audit's verdict token, in-run
hash stability. `--seed`: `.S` copied to `tmp/phase-platasm1/seed-PlatformHelper.S`,
`PlatformAssemblyInitialize`->`PlatformAssemblyInitializ9` flip, `.S`
checks against seed copy must FAIL rc1.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-platasm1.py` | PASS rc0 fails=0 | `logs/phase-platasm1-harness.log` |
| `python3 scripts/test-platasm1.py --seed` | FAIL as required rc1 fails=4 | `logs/phase-platasm1-seed.log` |
| cleanup verify absent | `tmp/phase-platasm1/` absent | `logs/phase-platasm1-cleanup.log` |
| post-cleanup rerun | PASS rc0 fails=0 | `logs/phase-platasm1-final.log` |

Cleanup: `tmp/phase-platasm1/` deleted entirely, verified absent before
final run. Deliverables ONLY: this audit, `scripts/test-platasm1.py`,
`logs/phase-platasm1-*.log`.

## Verdict

`PLATASM-CALLERS-NAMED` — `.S` sha MATCH `a550e226...db8` (212 B/10 L,
definition :8); in-scope hits 4/3 files: definition ×1 (RennellPkg
`PlatformHelper.S:8`), caller ×1 (SiliciumPkg `Sec/AArch64/ModuleEntryPoint.S:23`
in `_ModuleEntryPoint`), comment ×1 (:17), prototype ×1
(`Include/Library/PlatformSecLib.h:13`). No gaps in scoped basis.
