# PLATREGHDR1 audit — PlatformRegisters.h full define census

Lane PLATREGHDR1 (LIGHT, read-only). Python stdlib read only, `nice -n 10`,
≤30 s. No builds, no device/flash, no QEMU/network. Scratch only
`tmp/phase-platreghdr1/` (seed copy during seeded run, deleted at end,
verified absent). Logs `logs/phase-platreghdr1-*.log`. Source tree
read-only; header sha256 recorded, in-run HASH/HASH-AFTER identical.

**VERDICT: `PLATREGHDR-DEFINES-NAMED`** — header is 14 lines, 3 `#define`
lines total (≤40 cap, no truncation), 2 substantive APSS/WDT defines named
below, 0 other substantive register-base defines, 0 gaps.

## Read first (quoted)

WDTOFFSET1-AUDIT.md:61: `APSS_WDT_OFFSET` |
`/home/signalss/a71/uefi/Silicon/Qualcomm/RennellPkg/Library/PlatformSecLib/PlatformRegisters.h:7`
| `0x10000`; :62: `APSS_WDT_ENABLE_OFFSET` | same header `:12` | `0x8`.
WDTOFFSET1-AUDIT.md:53-54 / :67-68 verbatim lines:

```
7: #define APSS_WDT_OFFSET                  0x10000
12: #define APSS_WDT_ENABLE_OFFSET           0x8
```

WDTOFFSET1-AUDIT.md:89: `PlatformSec.c:11` `#include "PlatformRegisters.h"`;
:130 sole use `PlatformSec.c:26` both tokens on one line. Header sha256
recorded there :32 (`fb695293...386`) and re-recorded live below.

## Live header

Path (verbatim): `/home/signalss/a71/uefi/Silicon/Qualcomm/RennellPkg/Library/PlatformSecLib/PlatformRegisters.h`

- EOF total lines: **14** (actual, live re-read)
- Bytes: 260
- sha256: `fb69529388f7f12d405e708a993571d50a2ae28facfa153433bca7a15f162386`
- Full file (14 lines, verbatim):

```
1: #ifndef _PLATFORM_REGISTERS_H_
2: #define _PLATFORM_REGISTERS_H_
3:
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

## Task 1 — every `#define` (full census)

Total `#define` lines: **3** (cap 40 stated: 3 ≤ 40, all rows shown, no
truncation). Value = remainder after name, verbatim stripped; guard define
has no value.

| Line# | Name | Value |
|---|---|---|
| 2 | `_PLATFORM_REGISTERS_H_` | *(none)* |
| 7 | `APSS_WDT_OFFSET` | `0x10000` |
| 12 | `APSS_WDT_ENABLE_OFFSET` | `0x8` |

Verbatim define lines:

```
2: #define _PLATFORM_REGISTERS_H_
7: #define APSS_WDT_OFFSET                  0x10000
12: #define APSS_WDT_ENABLE_OFFSET           0x8
```

## Task 2 — APSS-class subset + other classes

Names containing `APSS` / `WDT` / `GIC` / `QTIMER` (substring of define name):

| Line# | Name | Value | Tokens |
|---|---|---|---|
| 7 | `APSS_WDT_OFFSET` | `0x10000` | APSS, WDT |
| 12 | `APSS_WDT_ENABLE_OFFSET` | `0x8` | APSS, WDT |

Token name-counts across all 3 defines: `APSS`=2, `WDT`=2, `GIC`=0,
`QTIMER`=0. Subset count = 2.

Other register-base / remaining defines, class-listed by name prefix
(first `_`-separated component after stripping leading underscores):

| Prefix | Count | Names |
|---|---|---|
| `APSS` | 2 | `APSS_WDT_OFFSET`, `APSS_WDT_ENABLE_OFFSET` (subset above) |
| `PLATFORM` | 1 | `_PLATFORM_REGISTERS_H_` (include guard only) |

Other substantive (non-guard, non-APSS-class) register-base defines: **0**.
No GIC or QTIMER defines exist in this header.

## Task 3 — non-define lines + EOF

Non-define lines total: **11** (= 14 EOF − 3 defines). Class counts only:

| Class | Count | Lines |
|---|---|---|
| guard (`#ifndef`/`#endif`) | 2 | 1, 14 |
| comment (`//`) | 6 | 4, 5, 6, 9, 10, 11 |
| typedef | 0 | — |
| blank | 3 | 3, 8, 13 |
| other | 0 | — |

Accounting: 3 defines + 2 guard + 6 comment + 0 typedef + 3 blank + 0 other
= 14 = EOF total lines.

## Harness

`scripts/test-platreghdr1.py` (stdlib only, `nice -n 10`, ≤30 s): live
re-read asserts EOF==14, define count==3 (≤40), full define table
(line/name/value/verbatim) for :2/:7/:12, APSS/WDT/GIC/QTIMER subset ==
[(7,`APSS_WDT_OFFSET`,`0x10000`),(12,`APSS_WDT_ENABLE_OFFSET`,`0x8`)],
token counts (2,2,0,0), prefix counts {APSS:2, PLATFORM:1}, other
substantive==0, non-define classes (guard2, comment6, typedef0, blank3,
other0), live sha256==`fb695293...386`, in-run hash stability.
`--seed`: header copied to `tmp/phase-platreghdr1/seed-PlatformRegisters.h`,
`0x10000`->`0x10001` flip, must FAIL rc1.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-platreghdr1.py` | PASS rc0 fails=0 | `logs/phase-platreghdr1-harness.log` |
| `python3 scripts/test-platreghdr1.py --seed` | FAIL as required rc1 fails=2 | `logs/phase-platreghdr1-seed.log` |
| cleanup verify absent | `tmp/phase-platreghdr1/` absent (pre + post-final) | `logs/phase-platreghdr1-cleanup.log` |
| post-cleanup rerun | PASS rc0 fails=0 | `logs/phase-platreghdr1-final.log` |

Cleanup: `tmp/phase-platreghdr1/` deleted entirely, verified absent before
and after final run. Deliverables ONLY: this audit,
`scripts/test-platreghdr1.py`, `logs/phase-platreghdr1-*.log`.

## Verdict

`PLATREGHDR-DEFINES-NAMED` — `PlatformRegisters.h` (14 lines,
sha256 `fb69529388f7f12d405e708a993571d50a2ae28facfa153433bca7a15f162386`):
3 defines — guard `_PLATFORM_REGISTERS_H_` :2 (no value),
`APSS_WDT_OFFSET 0x10000` :7, `APSS_WDT_ENABLE_OFFSET 0x8` :12; APSS-class
subset = both substantive defines (APSS=2, WDT=2, GIC=0, QTIMER=0);
other substantive register-base defines 0; non-define classes guard2 /
comment6 / typedef0 / blank3. No gaps.
