# WDTOFFSET1 audit — APSS_WDT_OFFSET / APSS_WDT_ENABLE_OFFSET define hunt

Lane WDTOFFSET1 (LIGHT, read-only). Python stdlib grep/read only,
`nice -n 10`, ≤30 s harness / ≤45 s lane. No builds, no device/flash,
no QEMU/network. Scratch only `tmp/phase-wdtoffset1/` (seed copy during
seeded run, deleted at end, verified absent). Logs
`logs/phase-wdtoffset1-*.log`. Source trees read-only; hash spot in
harness log before/after identical.

**VERDICT: `WDTOFFSET-DEFINES-NAMED`** — one `#define` per token, both
in `PlatformRegisters.h` beside `PlatformSec.c` (7 files RennellPkg scope;
defines :7/:12), values `0x10000` / `0x8` MATCH; sole use site
`PlatformSec.c:26` (both tokens, one line); bare `0x17c10008` sites ×0
in all three scopes. No gaps.

## Sources read first (quoted)

QTIMERSEC1-AUDIT.md:9-15: sole name consumer is
``DisableWatchDogTimer()`` in Rennell `PlatformSec.c` (:14-27), via local
``EFI_MEMORY_REGION_DESCRIPTOR QTimerRegion`` (:17) filled at :20; its
only register use is :26 ``QTimerRegion.Address + APSS_WDT_OFFSET +
APSS_WDT_ENABLE_OFFSET`` (watchdog-enable class); hakios mpss.c:670/680
reuses the same numeric base as a bare `apcs` literal — different
token/class. QTIMERSEC1-AUDIT.md:95-98 (header-include lines quoted
there): defines (included :11) ``PlatformRegisters.h:7``
``#define APSS_WDT_OFFSET                  0x10000``,
``PlatformRegisters.h:12`` ``#define APSS_WDT_ENABLE_OFFSET           0x8``
→ effective address `0x17C00000 + 0x10000 + 0x8 = 0x17C10008`.

Hash spot (read-only, harness HASH/HASH-AFTER identical):
`PlatformSec.c` sha256 `43525fec015bab2d3f1f29b63f76a2bafbd8841905a34641c2c04c3170523139`;
`PlatformRegisters.h` `fb69529388f7f12d405e708a993571d50a2ae28facfa153433bca7a15f162386`;
mpss.c `3ebd9823ab1275f06c022fb9b8bf24dda23e9b8a56c4f411c27ea12325d88a66`.

## Task 1 — scoped define hunt

Scopes (live roots, harness `SCOPE` lines, final run): walk sorted,
skip binary (NUL in first 4096 bytes), decode `utf-8/errors=ignore`.

| Scope | Root | files_text | lines (final run) | `APSS_WDT_OFFSET` | `APSS_WDT_ENABLE_OFFSET` |
|---|---|---|---|---|---|
| RennellPkg | `/home/signalss/a71/uefi/Silicon/Qualcomm/RennellPkg` | 7 | 325 | 2 | 2 |
| SiliciumPkg | `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg` | 103 | 12709 | 0 | 0 |
| hakios | `/home/signalss/a71/hakios` | 1756 | 621513 | 0 | 0 |

hakios total-line count grew between harness runs (live tree, concurrent
activity outside this lane); `files_text` and both token counts were
stable (0/0) in every run. Token counts above are the asserted actuals.

Definition sites — exactly one per token, both in RennellPkg:

```
7: #define APSS_WDT_OFFSET                  0x10000
12: #define APSS_WDT_ENABLE_OFFSET           0x8
```

Full paths (verbatim from harness `DEF` lines):

| Token | Definition path:line | Value | MATCH headline |
|---|---|---|---|
| `APSS_WDT_OFFSET` | `/home/signalss/a71/uefi/Silicon/Qualcomm/RennellPkg/Library/PlatformSecLib/PlatformRegisters.h:7` | `0x10000` | MATCH `0x10000` |
| `APSS_WDT_ENABLE_OFFSET` | `/home/signalss/a71/uefi/Silicon/Qualcomm/RennellPkg/Library/PlatformSecLib/PlatformRegisters.h:12` | `0x8` | MATCH `0x8` |

Verbatim define lines:

```
7: #define APSS_WDT_OFFSET                  0x10000
12: #define APSS_WDT_ENABLE_OFFSET           0x8
```

No other `#define` (or any other occurrence) of either token in
SiliciumPkg or hakios.

## Task 2 — PlatformSec.c includes → header carrying defines

`PlatformSec.c` lines 1-16 re-read live (40 lines total):

```
1: /**
2:   Copyright (c) 2011-2012, ARM Limited. All rights reserved.
3:   SPDX-License-Identifier: BSD-2-Clause-Patent
4: **/
5:
6: #include <Library/IoLib.h>
7: #include <Library/PlatformSecLib.h>
8: #include <Library/MemoryMapHelperLib.h>
9: //#include <Library/ArmSmmuDetachLib.h>
10:
11: #include "PlatformRegisters.h"
12:
13: VOID
14: DisableWatchDogTimer ()
15: {
16:   EFI_STATUS                   Status;
```

Quoted include at :11, `#include "PlatformRegisters.h"`, resolves from
the including file's directory:
`/home/signalss/a71/uefi/Silicon/Qualcomm/RennellPkg/Library/PlatformSecLib/PlatformSec.c`
→ `/home/signalss/a71/uefi/Silicon/Qualcomm/RennellPkg/Library/PlatformSecLib/PlatformRegisters.h`
(harness `INCLUDE-RESOLVE` line). That header carries both defines.

Header define lines ±3 (full header is 14 lines):

```
4: //
5: // WatchDog Timer Offset
6: //
7: #define APSS_WDT_OFFSET                  0x10000
8:
9: //
10: // WatchDog Timer Registers
11: //
12: #define APSS_WDT_ENABLE_OFFSET           0x8
13:
14: #endif /* _PLATFORM_REGISTERS_H_ */
```

Guard/context :1-3: `#ifndef _PLATFORM_REGISTERS_H_` /
`#define _PLATFORM_REGISTERS_H_` / blank.

## Task 3 — other users + bare-literal sites

Per-token totals across all three scopes: `APSS_WDT_OFFSET` ×2,
`APSS_WDT_ENABLE_OFFSET` ×2 — 1 define + 1 use each. Non-define use
sites (≤10): exactly one path/line, both tokens on it:

| Use site | Token(s) as written |
|---|---|
| `/home/signalss/a71/uefi/Silicon/Qualcomm/RennellPkg/Library/PlatformSecLib/PlatformSec.c:26` | `MmioWrite32 (QTimerRegion.Address + APSS_WDT_OFFSET + APSS_WDT_ENABLE_OFFSET, 0x0);` (both tokens) |

No other use sites in RennellPkg, SiliciumPkg, or hakios.

Bare-literal `0x17c10008`-equivalent sites: **×0** in all three scopes
(case-insensitive `17c10008` substring count 0; `17c10000 + 0x8`
expression regex count 0). Base-only `0x17c10000` lines (not the +8
enable address): RennellPkg 0, SiliciumPkg 0, hakios 3, verbatim:

```
hakios/arch/arm64/boot/dts/a71/docs/hardware-baseline.md:137 | APSS shared / watchdog | `0x17C00000`, `0x17C10000` | SPI 0 | |
hakios/arch/arm64/boot/dts/a71/tmp/live.dts:928 reg = <0x17c10000 0x1000>;
hakios/arch/arm64/boot/dts/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c:105 {"APSS_WDT_TMR1", 0x17C10000, 0x00001000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},
```

(with full `/home/signalss/a71/` prefix in harness `BARE00` lines.)

mpss.c class (QTIMERSEC1 §quoted: :670 bare `0x17c00000` under `apcs`
token) — re-verified token count only:
`/home/signalss/a71/hakios/drivers/board/mpss.c` contains
`APSS_WDT_OFFSET` ×0, `APSS_WDT_ENABLE_OFFSET` ×0, `17c10008` ×0.

## Line table (verdict evidence)

| Item | Site | Verbatim |
|---|---|---|
| quoted include | `PlatformSec.c:11` | `#include "PlatformRegisters.h"` |
| define | `PlatformRegisters.h:7` | `#define APSS_WDT_OFFSET                  0x10000` |
| define | `PlatformRegisters.h:12` | `#define APSS_WDT_ENABLE_OFFSET           0x8` |
| sole use | `PlatformSec.c:26` | `MmioWrite32 (QTimerRegion.Address + APSS_WDT_OFFSET + APSS_WDT_ENABLE_OFFSET, 0x0);` |
| bare `17c10008` | all 3 scopes | ×0 (also `17c10000 + 0x8` expr ×0) |
| mpss.c tokens | `hakios/drivers/board/mpss.c` | `APSS_WDT_OFFSET` ×0, `APSS_WDT_ENABLE_OFFSET` ×0 |

## Harness

`scripts/test-wdtoffset1.py` (stdlib only, `nice -n 10`, ≤30 s):
live re-grep asserts — SEC EOF 40, :6/:7/:8/:11 include lines verbatim,
:26 use line, include-name parse + same-dir resolution to header,
HDR :7/:12 defines verbatim + :5/:10 comments, `0x17c00000+0x10000+0x8
== 0x17c10008` arithmetic, per-scope token counts (2,2)/(0,0)/(0,0),
exactly 1 define per token at resolved header :7/:12, non-define uses
==1 line (`PlatformSec.c:26`), bare `17c10008`==0 and plus-8 expr==0
all scopes, `0x17c10000` lines 0/0/3, mpss.c token counts 0/0,
in-run hash stability. `--seed`: header copied to
`tmp/phase-wdtoffset1/seed-PlatformRegisters.h`, `0x10000`->`0x10001`
flip, must FAIL rc1.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-wdtoffset1.py` | PASS rc0 fails=0 | `logs/phase-wdtoffset1-harness.log` |
| `python3 scripts/test-wdtoffset1.py --seed` | FAIL as required rc1 fails=1 | `logs/phase-wdtoffset1-seed.log` |
| cleanup verify absent | `tmp/phase-wdtoffset1/` absent | `logs/phase-wdtoffset1-cleanup.log` |
| post-cleanup rerun | PASS rc0 fails=0 | `logs/phase-wdtoffset1-final.log` |

Cleanup: `tmp/phase-wdtoffset1/` deleted entirely, verified absent
before and after final run. Deliverables ONLY: this audit,
`scripts/test-wdtoffset1.py`, `logs/phase-wdtoffset1-*.log`.

## Verdict

`WDTOFFSET-DEFINES-NAMED` — `APSS_WDT_OFFSET 0x10000` at
`RennellPkg/Library/PlatformSecLib/PlatformRegisters.h:7` and
`APSS_WDT_ENABLE_OFFSET 0x8` at `PlatformRegisters.h:12`, reached via
`PlatformSec.c:11` `#include "PlatformRegisters.h"`; sole use
`PlatformSec.c:26`; bare `0x17c10008` sites ×0 across
RennellPkg+SiliciumPkg+hakios; mpss.c token counts 0/0. No gaps.
