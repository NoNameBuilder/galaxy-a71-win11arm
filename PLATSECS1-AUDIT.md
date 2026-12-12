# PLATSECS1 audit — PlatformSecLib AArch64 .S file census

Lane PLATSECS1 (LIGHT, read-only). Python stdlib read/grep only,
`nice -n 10`, ≤30 s. No builds, no device/flash, no QEMU/network.
Scratch only `tmp/phase-platsecs1/` (seed copy during seeded run, deleted
at end, verified absent). Logs `logs/phase-platsecs1-*.log`. Source tree
read-only; in-run HASH/HASH-AFTER identical.

**VERDICT: `PLATSECS-ASM-NAMED`** — `AArch64/` holds exactly 1 `.S` file
(`PlatformHelper.S`, 212 B, 10 lines); sole label hit
`ASM_FUNC (PlatformAssemblyInitialize)` :8; CI tokens `cntfrq`/`timer`/`msr`
all ×0 in the `.S`. No gaps.

## Read first (quoted)

PLATSECLIB1-AUDIT.md: lib dir
`/home/signalss/a71/uefi/Silicon/Qualcomm/RennellPkg/Library/PlatformSecLib/`
(:28), 4 files total (1 `.c`, 1 `.h`, 1 `.inf`, 1 `.S`), `AArch64/` only
subdir (:9-12, :29); sole `.S` row (:36, :45, :126): `AArch64/PlatformHelper.S`
212 B / 10 lines, sha256 `a550e226...db8`; `PlatformInitialize`
`PlatformSec.c:29-40`, call `DisableWatchDogTimer ();` :33 (:60-63, :71).
Live census below re-reads the `.S` directly and matches those actuals.

## Task 1 — .S files under PlatformSecLib/AArch64 (paths+sizes actuals)

Live dir: `/home/signalss/a71/uefi/Silicon/Qualcomm/RennellPkg/Library/PlatformSecLib/AArch64/`
— `.S` files recursive: **1** (also the only file in `AArch64/`; no nested
subdirs).

| Rel path | Size (bytes) | Lines | sha256 |
|---|---:|---:|---|
| `AArch64/PlatformHelper.S` | 212 | 10 | `a550e2262b9426ae46e2e1da5225ec57d1a1740c0ed79845c06c5f4ed6137db8` |

Full live path: `/home/signalss/a71/uefi/Silicon/Qualcomm/RennellPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S`.
Spot sha256 above recomputed live in-run (HASH == HASH-AFTER).

## Task 2 — first .S read (each, ≤2): first 30 lines, label grep

File has 10 lines (<30), so first-30 == whole file. Verbatim (line:content):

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

Label method stated: case-sensitive regex search per line,
`^ASM|^ENTRY|EXPORT` (Python `re.search(r"^ASM|^ENTRY|EXPORT", line)`).
Hits (≤15): **1**

| Line | Verbatim |
|---:|---|
| 8 | `ASM_FUNC (PlatformAssemblyInitialize)` |

Breakdown: `^ASM` ×1 (:8), `^ENTRY` ×0, `EXPORT` substring ×0. No other
label hits. (Export is via the `ASM_FUNC` macro, not a literal `EXPORT`.)

## Task 3 — CNTFRQ/timer tokens in .S files (case-insensitive)

CI substring search per token over the `.S` file(s); counts = matching
lines / occurrences:

| Token (CI) | Lines | Occurrences | Lines quoted (≤10) |
|---|---:|---:|---|
| `cntfrq` | ×0 | ×0 | — |
| `timer` | ×0 | ×0 | — |
| `msr` | ×0 | ×0 | — |

All zero: no `cntfrq`, no `timer`, no `msr` text anywhere in
`AArch64/PlatformHelper.S` (10 lines read in full above).

## Harness

`scripts/test-platsecs1.py` (stdlib only, `nice -n 10`, ≤30 s): live
re-walk of `AArch64/` asserts `.S` count==1, inventory == actuals above
(path/size/lines/sha256), `AArch64/` total files==1, nested subdirs==[],
each `.S` (≤2) line count + first-30 verbatim, label grep
`^ASM|^ENTRY|EXPORT` == [(8, `ASM_FUNC (PlatformAssemblyInitialize)`)]
with breakdown ^ASM=1/^ENTRY=0/EXPORT=0, CI tokens
`cntfrq`/`timer`/`msr` ×0 each, in-run hash stability. `--seed`:
`.S` copied to `tmp/phase-platsecs1/seed-PlatformHelper.S`,
`ASM_FUNC`->`XSM_FUNC` flip, must FAIL rc1.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-platsecs1.py` | PASS rc0 fails=0 | `logs/phase-platsecs1-harness.log` |
| `python3 scripts/test-platsecs1.py --seed` | FAIL as required rc1 fails=3 | `logs/phase-platsecs1-seed.log` |
| cleanup verify absent | `tmp/phase-platsecs1/` absent (post-seed + post-final) | `logs/phase-platsecs1-cleanup.log` |
| post-cleanup rerun | PASS rc0 fails=0 | `logs/phase-platsecs1-final.log` |

Cleanup: `tmp/phase-platsecs1/` deleted entirely, verified absent
before and after final run. Deliverables ONLY: this audit,
`scripts/test-platsecs1.py`, `logs/phase-platsecs1-*.log`.

## Verdict

`PLATSECS-ASM-NAMED` — `PlatformSecLib/AArch64/` = 1 `.S` file
(`PlatformHelper.S`, 212 B/10 L, sha256 `a550e226...db8`); label grep
`^ASM|^ENTRY|EXPORT` = 1 hit, :8 `ASM_FUNC (PlatformAssemblyInitialize)`
(^ASM×1, ^ENTRY×0, EXPORT×0); CI tokens `cntfrq`×0 / `timer`×0 / `msr`×0.
No gaps.
