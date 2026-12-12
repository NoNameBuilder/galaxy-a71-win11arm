# QTIMERUSE1 audit — QTIMER region definition + consumers

Lane QTIMERUSE1 (LIGHT, read-only). Python stdlib grep/read only,
`nice -n 10`, ≤45 s. No builds, no device/flash, no QEMU/network.
Scratch only `tmp/phase-qtimeruse1/` (seed copy, deleted at end,
verified absent). Logs `logs/phase-qtimeruse1-*.log`. Harness
`scripts/test-qtimeruse1.py`. Source trees read-only; hash spot in
harness log before/after identical (def sha pinned, see below).

**VERDICT: `QTIMERUSE-DEFINITION-NAMED`** — a71 definition named at
`MemoryMapLib.c:104`, sole name consumer `PlatformSec.c:20`, one
address-literal consumer in hakios. Gaps: (1) D4 patch/SILICBUG3
size arithmetic digit mismatch vs live :104/:105 (below); (2)
FD18DESC1 lists no idx83/idx85 rows; (3) live trees carry only the
pre-D4 `0x00110000` line — FD18 `0x00100000` exists only in the D4
patch `+` line and the built FD18 descriptor table.

## Scopes (quoted)

| Scope | Path | Source of scope |
|---|---|---|
| hakios | `/home/signalss/a71/hakios` | lane scope |
| uefi | `/home/signalss/a71/uefi` | `config/a71.env:3` `MU_SILICIUM_SRC=/home/signalss/a71/uefi` |
| feed | `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c` (symlink → `mu_basecore-89034cbb`) | `config/a71.env:2` `MU_EDK2_DIR=.../mu_basecore-8f10084c` |

Walk method (harness, reproduced live): text exts
`.c .h .dsc .dec .inf .dts .py .md .txt`, prune
`.git/Build/build/out/__pycache__/.tox`, size ≤3 MB, count `QTIMER`.

| Scope | files grepped | hit files | `QTIMER` occ |
|---|---|---|---|
| hakios | 928 | 1 | 1 |
| uefi | 11800 | 33 | 34 |
| feed | 7526 | 0 | 0 |

hakios sole hit is a vendored copy of the a71 definition, identical
sha256 `3f4872e5…c38b9b599cbfde99`:
`/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c:104`.

## Task 1 — definition sites + consumers

### Definition (boot-relevant, a71)

Live pre-D4 source (sha256 pin from SILICBUG3-AUDIT.md:19-21 and
patch header line 5; harness HASH line identical):

```
  {"QTIMER", 0x17C00000, 0x00110000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},
```
`/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c:104`
— name `QTIMER`, base `0x17C00000`, size `0x00110000` (FD17 form).

FD18 form is the D4 patch `+` line
(`patches/silicbug1-d4-qtimer-skipdebug.patch:25`, header line 1
`# SILICBUG3 / SILICIUMBUG1 D4 -- skipped-overlap DEBUG + QTIMER coarse-entry shrink (exportable patch, NOT-APPLIED)`):

```
+  {"QTIMER", 0x17C00000, 0x00100000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},
```
CHANGEDESC1-AUDIT.md:57 idx84 row: `` `QTIMER` `` FD off `0xd810`,
FD17 `0x17c00000+0x110000` -> FD18 `0x17c00000+0x100000`, fields
`(2, 1, 0x400, 11, 6)` unchanged; attribution lines 71-74 quote the
patch header + `-`/`+` lines verbatim (D4 class, not D2).

Sibling definitions (uefi walk): 33 hit files = 32 `MemoryMapLib.c`
QTIMER definitions (a71 + 31 other-platform siblings, e.g.
`Platforms/Xiaomi/phoenixPkg/.../MemoryMapLib.c:75`,
`Platforms/Samsung/a52qPkg/.../MemoryMapLib.c:84`, all
`0x00110000` except `0x00030000` variants) + 1 consumer file
(`PlatformSec.c`, 2 occ: comment + call). Siblings are definitions
for other boards, not a71 consumers. No live tree file carries the
FD18 `0x00100000` QTIMER length (gap 3).

### Consumers (≤15, classified; a71/boot-relevant first)

| # | Site | Class | Evidence |
|---|---|---|---|
| 1 | uefi `Silicon/Qualcomm/RennellPkg/Library/PlatformSecLib/PlatformSec.c:20` | **name consumer** (sole in-uefi) | `Status = LocateMemoryRegionByName ("QTIMER", &QTimerRegion);` (comment :19 `// Locate "QTIMER" Memory Region`) |
| 2 | `PlatformSec.c:26` | MMIO consumer | `MmioWrite32 (QTimerRegion.Address + APSS_WDT_OFFSET + APSS_WDT_ENABLE_OFFSET, 0x0);` (DisableWatchDogTimer, called from PlatformInitialize :33) |
| 3 | `.../PlatformSecLib/PlatformRegisters.h:7,12` | offset defines | `#define APSS_WDT_OFFSET 0x10000`, `#define APSS_WDT_ENABLE_OFFSET 0x8` → write at base+`0x10008`, inside both FD17/FD18 QTIMER sizes |
| 4 | hakios `drivers/board/mpss.c:670` | **address-literal consumer** (same base, no QTIMER name) | `static struct block apcs = { "apcs", 0x17c00000, 0x1000 };` |
| 5 | hakios `drivers/board/mpss.c:680` | MMIO consumer | `wr(apcs.base + 0xc, 1u << …)` — first page only, unaffected by QTIMER shrink |
| 6 | a71Pkg tree (excl. def :104) | none | no `QTIMER`, `PlatformSec`, `DisableWatchDog`, or other `0x17C00000` hit in a71Pkg |
| 7 | hakios tree, QTIMER name | none (excl. vendored def copy above) | walk occ=1, that copy only |
| 8 | feed tree | none | walk 0 files / 0 occ; `0x17C00000` text grep also 0 |

## Task 2 — size arithmetic (live lines ±6, quoted)

Live `MemoryMapLib.c:98-110` (pre-D4; QTIMER :104, next segment :105):

```
98   {"SILVER_CLK_CTL", 0x18280000, 0x00001000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},
99   {"GOLD_CLK_CTL", 0x18282000, 0x00001000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},
100   {"L3_CLK_CTL", 0x18284000, 0x00001000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},
101   {"APSS_RSC_RSCCR", 0x18200000, 0x00030000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},
102   {"APSS_GIC500_GICD", 0x17A00000, 0x00010000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},
103   {"APSS_GIC500_GICR", 0x17A60000, 0x00100000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},
104   {"QTIMER", 0x17C00000, 0x00110000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},
105   {"APSS_WDT_TMR1", 0x17C10000, 0x00001000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},
106   {"APSS_ACTPM_WRAP", 0x18300000, 0x000B0000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},
107   {"MDSS", 0x0AE00000, 0x00134000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},
108   {"SMMU", 0x15000000, 0x000D0000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},
```

- FD17 (live :104): size `0x00110000`, end `0x17C00000+0x110000 = 0x17D10000`.
- FD18 (patch :25, FD18DESC/CHANGEDESC idx84): size `0x00100000`,
  end `0x17C00000+0x100000 = 0x17D00000`. Delta −`0x10000`, base unchanged.
- Patch header line 4 rationale (quoted): `QTIMER length 0x00110000 -> 0x00100000 (= 0x17C10000-0x17C00000 from :104/:105)`;
  SILICBUG3-AUDIT.md:110-114 repeats `= 0x17C10000 - 0x17C00000` → `0x00100000`.

**GAP 1 (arithmetic mismatch, load-bearing for rationale only):**
from live :104/:105, `0x17C10000 − 0x17C00000 = 0x10000`, **not**
`0x100000` (extra zero in patch/SILICBUG3). Likewise patch line 4 /
SILICBUG3:115-116 claim “WDT end `0x17C11000` == old QTIMER end” —
live numbers: WDT end `0x17C10000+0x1000 = 0x17C11000` vs old QTIMER
end `0x17D10000` — not equal. So the shrink to `0x100000` does
**not** end QTIMER at the WDT start; it ends `0xF0000` past it
(next section). The FD18 descriptor nevertheless carries exactly
`0x100000` (CHANGEDESC1 idx84, FD18DESC1 line 75). Both named
consumers use only the first page / base+`0x10008`, so no consumer
reachability change follows from the shrink; the removed top
`0x10000` slice `[0x17D00000, 0x17D10000)` has no named consumer.

## Task 3 — neighbour overlap (FD18DESC1 numbers)

FD18DESC1-AUDIT.md lists **no idx83/idx85 rows** (gap 2; harness
GAPCHECK `False/False`). It lists only the idx84 row (line 75,
quoted in Task 1) and the overlap pair (lines 109-112, quoted):

> “QTIMER/APSS_WDT_TMR1 overlap `0x100000` in FD17 -> `0xf0000` in FD18 (QTIMER `0x17c00000+0x100000` vs APSS_WDT_TMR1 at `0x17c10000`)”

Source-order neighbours from live lines (:103/:105 above):
prev-by-source `APSS_GIC500_GICR 0x17A60000+0x100000` (end
`0x17B60000` < QTIMER base, no overlap); next-by-source /
overlap partner `APSS_WDT_TMR1 0x17C10000+0x1000`.

Overlap-with-next computed from audit numbers:
QTIMER FD18 end `0x17C00000+0x100000 = 0x17D00000` > WDT start
`0x17C10000` → **Y (still overlaps)**, running-max excess
`0x17D00000 − 0x17C10000 = 0xF0000` — matches audit `0xf0000`
(FD17 excess `0x17D10000 − 0x17C10000 = 0x100000`, matches audit).
Interval-wise the whole WDT `[0x17C10000, 0x17C11000)` lies inside
QTIMER in both FD17 and FD18. Overlaps count stays 4 both sides
(CHANGEDESC1:16, FD18DESC1:107-108).

## Harness

`scripts/test-qtimeruse1.py` (stdlib, read-only): live re-grep of
def :104/:105 + sha pin, patch −/+ lines, SILICBUG3 token, FD18DESC
idx84/overlap tokens, 3 consumer files, scoped walks
(hakios 928/1/1, uefi 11800/33/34, feed 7526/0/0), arithmetic
(incl. gap asserts). Normal run PASS rc0
(`logs/phase-qtimeruse1-harness.log`); `--seed` (scratch copy,
`QTIMER`→`QTIMEx`) FAIL rc1, fails=2
(`logs/phase-qtimeruse1-seed.log`); scratch deleted after, final
normal run PASS rc0 (`logs/phase-qtimeruse1-final.log`),
`tmp/phase-qtimeruse1/` verified absent
(`logs/phase-qtimeruse1-cleanup.log`).

## Verdict

`QTIMERUSE-DEFINITION-NAMED` — definition
`a71Pkg/Library/MemoryMapLib/MemoryMapLib.c:104`
`{"QTIMER", 0x17C00000, 0x00110000→0x00100000 (FD18, D4), AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE}`;
consumers: 1 name consumer (`PlatformSec.c:20,26`), 1 hakios
address-literal consumer (`mpss.c:670,680`), 0 in a71Pkg/feed;
overlap-with-next (APSS_WDT_TMR1@`0x17C10000`) still **Y**, excess
`0x100000`→`0xF0000`. Gaps: D4 rationale arithmetic off by ×10
(`0x10000`≠`0x100000`; WDT end ≠ old QTIMER end); FD18DESC1 has no
idx83/idx85 rows; live source still pre-D4 (FD18 length only in
patch + built table).
