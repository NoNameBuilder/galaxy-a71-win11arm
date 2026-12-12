# MEMMAPLIB1 audit — MemoryMapLib.c full descriptor source table

Lane MEMMAPLIB1 (LIGHT, read-only). Python stdlib read/parse only,
`nice -n 10`, ≤30 s/run. No builds, no device/flash, no QEMU/network.
Scratch only `tmp/phase-memmaplib1/` (seed copy there during seeded
run, deleted at end, verified absent). Logs `logs/phase-memmaplib1-*.log`.
Source trees read-only; file sha256 spot in every harness log.
Tree note: live tree is pristine/pre-patch-stack (pre-D4) source (see §3).

**VERDICT: `MEMMAPLIB-SOURCE-TABLE-NAMED`** — live `gMemoryDescriptor[]`
named entire: **71 entries** (§2, all rows), array span :18–:113,
first entry :22, last entry :108. Source count = orig 71, FD18 = 89;
delta **+18** fully reconciled (§3). MDSS/QTIMER rows MATCH
MDSSDESC1 (§2 headline cols). Inherited gap only: QTIMER live size
pre-D4 `0x00110000` vs FD18 D4 `0x100000` (§3).

## §1 Sources read first (quoted by token)

- MDSSDESC1-AUDIT.md path+lines: uefi
  `/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c`
  (hakios vendored copy identical sha/lines); definitions IMEM:62-63,
  GPU_CC:76, GPU_CPR:77, DISP_CC:97, QTIMER:104, APSS_WDT_TMR1:105,
  MDSS:107 (verbatim lines there §2).
- FD18DESC1-AUDIT.md: FD18 **89** descriptors; parser method quoted
  there from FD17DESC1: find `b"SEC DEBUG/LOG\x00"`, stride `0x48=72` B
  records, `name[32]`, `<QQ` Address/Length at +32/+40 (MEMMAP1 method).
- RESERVED2HUNT1-AUDIT.md (split method only): reserved2 splits pristine
  single Conventional entries into Reserved sub-ranges, ends unchanged;
  Kernel `0xA2B00000` becomes 5x `DRAM Above Kernel` segments interleaved
  with `CDSP SEC`/`TIMA Region`/`RKP Region`/`Modem Shared`/`Camera Mem`;
  Payload becomes 2 segments + `SEC DEBUG RDX` Reserv. Stack token there:
  `msa -> fwregions (FD4, 75 descriptors) -> reserved (78) -> reserved2 (89)`.
- MEMMAP1-AUDIT.md: orig **71** vs FD16 **89** (`71 vs 89 descriptors`).
- QTIMERUSE1-AUDIT.md: `MemoryMapLib.c:104` QTIMER, live size pre-D4
  `0x00110000` vs FD18 patched `0x100000`.

## §1b File identity (live)

| Scope | Path | Bytes | sha256 | Lines |
|---|---|---|---|---|
| uefi (a71) | `/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` | 9123 | `3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99` | 123 |
| hakios vendored | `/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` | 9123 | `3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99` | 123 |

Array: `gMemoryDescriptor[] = {` at :18, closing `};` at :113.
Parser (harness): per-line regex `\{"<name>", <base>, <size>,` over
:18–:113; count actuals below. Both scopes byte-identical.

## §2 Full entry table (71 rows ≤100 cap; idx/name/base/size as written)

Headline col: MDSSDESC1 re-verify per row. `MATCH` = live row equals
MDSSDESC1 §2 verbatim (line, base literal, size literal). Only the
8 MDSSDESC1 names carry a headline; others `—`.

| idx | line | name | base | size | MDSSDESC1 |
|---|---|---|---|---|---|
| 1 | 22 | SEC DEBUG/LOG | 0xA1400000 | 0x00800000 | — |
| 2 | 30 | Kernel High | 0xA0000000 | 0x01400000 | — |
| 3 | 31 | Kernel Top | 0xA1C01000 | 0x00EFF000 | — |
| 4 | 36 | DRAM Above Kernel | 0xA2B00000 | 0x04D500000 | — |
| 5 | 42 | Payload | 0xF0000000 | 0x04000000 | — |
| 6 | 43 | DRAM Above Payload | 0xF4000000 | 0x0108B00000 | — |
| 7 | 44 | AOP CMD DB | 0x85F20000 | 0x00020000 | — |
| 8 | 45 | SMEM | 0x86000000 | 0x00200000 | — |
| 9 | 46 | Removed Region (QTEE/TZApps) | 0x86200000 | 0x02D00000 | — |
| 10 | 47 | PIL Reserved | 0x8AB00000 | 0x0CB00000 | — |
| 11 | 48 | DXE Heap | 0x97700000 | 0x04500000 | — |
| 12 | 49 | Sched Heap | 0x9BC00000 | 0x00400000 | — |
| 13 | 50 | Display Reserved | 0x9C000000 | 0x01800000 | — |
| 14 | 51 | FV Region | 0x9F800000 | 0x00200000 | — |
| 15 | 52 | ABOOT FV | 0x9FA00000 | 0x00200000 | — |
| 16 | 53 | UEFI FD | 0x9FC00000 | 0x00300000 | — |
| 17 | 54 | SEC Heap | 0x9FF00000 | 0x0008C000 | — |
| 18 | 55 | CPU Vectors | 0x9FF8C000 | 0x00001000 | — |
| 19 | 56 | MMU PageTables | 0x9FF8D000 | 0x00003000 | — |
| 20 | 57 | UEFI Stack | 0x9FF90000 | 0x00040000 | — |
| 21 | 58 | DBI Dump | 0x9FFD0000 | 0x00027000 | — |
| 22 | 59 | Log Buffer | 0x9FFF7000 | 0x00008000 | — |
| 23 | 60 | Info Blk | 0x9FFFF000 | 0x00001000 | — |
| 24 | 61 | AOP_SS_MSG_RAM | 0x0C300000 | 0x00100000 | — |
| 25 | 62 | IMEM Base | 0x14680000 | 0x0002B000 | MATCH |
| 26 | 63 | IMEM Cookie Base | 0x146AA000 | 0x00001000 | MATCH |
| 27 | 64 | GCC CLK CTL | 0x00100000 | 0x000B0000 | — |
| 28 | 65 | SECURITY CONTROL | 0x00780000 | 0x00007000 | — |
| 29 | 66 | PRNG_CFG_PRNG | 0x00790000 | 0x00010000 | — |
| 30 | 67 | SDC1_REG | 0x007C0000 | 0x00005000 | — |
| 31 | 68 | QUPV3_0_GSI | 0x00800000 | 0x000D0000 | — |
| 32 | 69 | QUPV3_1_GSI | 0x00A00000 | 0x000D0000 | — |
| 33 | 70 | UFS UFS REGS | 0x01D80000 | 0x00020000 | — |
| 34 | 71 | CRYPTO0 CRYPTO | 0x01DC0000 | 0x00040000 | — |
| 35 | 72 | TCSR_TCSR_REGS | 0x01FC0000 | 0x00030000 | — |
| 36 | 73 | TLMM_WEST | 0x03500000 | 0x00300000 | — |
| 37 | 74 | TLMM_NORTH | 0x03900000 | 0x00300000 | — |
| 38 | 75 | TLMM_SOUTH | 0x03D00000 | 0x00300000 | — |
| 39 | 76 | GPU_CC | 0x05090000 | 0x00010000 | MATCH |
| 40 | 77 | GPU_CPR | 0x0509A000 | 0x00004000 | MATCH |
| 41 | 78 | RPMH_CPRF | 0x0C200000 | 0x0000F000 | — |
| 42 | 79 | QUPV3_SSC_GSI | 0x62600000 | 0x000D0000 | — |
| 43 | 80 | PERIPH_SS | 0x08800000 | 0x00200000 | — |
| 44 | 81 | MCCC_MCCC_MSTR | 0x090B0000 | 0x00001000 | — |
| 45 | 82 | USB30_PRIM | 0x0A600000 | 0x0011B000 | — |
| 46 | 83 | USB_RUMI | 0x0A720000 | 0x00010000 | — |
| 47 | 84 | PDC_DISPLAY | 0x0B2A0000 | 0x00010000 | — |
| 48 | 85 | PDC_DISP_SEQ | 0x0B4A0000 | 0x00010000 | — |
| 49 | 86 | RPMH_BCM_BCM_TOP | 0x0BA00000 | 0x00200000 | — |
| 50 | 87 | SLP_CNTR | 0x0C221000 | 0x00001000 | — |
| 51 | 88 | TSENS0 | 0x0C222000 | 0x00001000 | — |
| 52 | 89 | TSENS1 | 0x0C223000 | 0x00001000 | — |
| 53 | 90 | TSENS0_TM | 0x0C263000 | 0x00001000 | — |
| 54 | 91 | PSHOLD | 0x0C264000 | 0x00001000 | — |
| 55 | 92 | TSENS1_TM | 0x0C265000 | 0x00001000 | — |
| 56 | 93 | PMIC ARB SPMI | 0x0C400000 | 0x02800000 | — |
| 57 | 94 | VIDEO_CC | 0x0AB00000 | 0x00010000 | — |
| 58 | 95 | NPU_CC | 0x09910000 | 0x00010000 | — |
| 59 | 96 | TITAN_CAM_CC | 0x0AD00000 | 0x00010000 | — |
| 60 | 97 | DISP_CC | 0x0AF00000 | 0x00020000 | MATCH |
| 61 | 98 | SILVER_CLK_CTL | 0x18280000 | 0x00001000 | — |
| 62 | 99 | GOLD_CLK_CTL | 0x18282000 | 0x00001000 | — |
| 63 | 100 | L3_CLK_CTL | 0x18284000 | 0x00001000 | — |
| 64 | 101 | APSS_RSC_RSCCR | 0x18200000 | 0x00030000 | — |
| 65 | 102 | APSS_GIC500_GICD | 0x17A00000 | 0x00010000 | — |
| 66 | 103 | APSS_GIC500_GICR | 0x17A60000 | 0x00100000 | — |
| 67 | 104 | QTIMER | 0x17C00000 | 0x00110000 | MATCH (pre-D4) |
| 68 | 105 | APSS_WDT_TMR1 | 0x17C10000 | 0x00001000 | MATCH |
| 69 | 106 | APSS_ACTPM_WRAP | 0x18300000 | 0x000B0000 | — |
| 70 | 107 | MDSS | 0x0AE00000 | 0x00134000 | MATCH |
| 71 | 108 | SMMU | 0x15000000 | 0x000D0000 | — |

Row highlights (boot/display priority first):
- MDSS idx70 :107 `0x0AE00000`+`0x00134000` — **MATCH** MDSSDESC1:107 verbatim.
- QTIMER idx67 :104 `0x17C00000`+`0x00110000` — **MATCH** MDSSDESC1:104 /
  QTIMERUSE1:104 verbatim (pre-D4 size; FD18 D4 `0x100000` is patch-only, §3).
- DISP_CC idx60 :97 `0x0AF00000`+`0x00020000` — MATCH MDSSDESC1:97.
- IMEM Base idx25 :62 `0x14680000`+`0x0002B000`, IMEM Cookie Base idx26
  :63 `0x146AA000`+`0x00001000` — MATCH MDSSDESC1:62-63.
- GPU_CC idx39 :76 `0x05090000`+`0x00010000`, GPU_CPR idx40 :77
  `0x0509A000`+`0x00004000` — MATCH MDSSDESC1:76-77.
- APSS_WDT_TMR1 idx68 :105 `0x17C10000`+`0x00001000` — MATCH MDSSDESC1:105.
Drift headline: none on MDSS/QTIMER (or any of the 8) — 8/8 MATCH live.

## §3 Count reconcile: source 71 vs FD18 89 vs orig 71

- Live source entries: **71** (this audit §2). Orig FD (MEMMAP1): **71**.
  Source = orig exactly; live tree is pristine source, pre-patch-stack
  (hence pre-D4 QTIMER size above).
- FD18 (FD18DESC1): **89**. Delta FD18 − source = 89 − 71 = **+18**.
- Arithmetic (stack counts quoted in RESERVED2HUNT1 §Task3 script token
  `fwregions (FD4, 75 descriptors) -> reserved (78) -> reserved2 (89)`):
  **71+4+3+11=89** — fwregions +4 (71→75), reserved +3 (75→78),
  reserved2 +11 (78→89).
- reserved2 +11 by split method (RESERVED2HUNT1 §What reserved2 is):
  Kernel block 1 removed → 10 added (5 `DRAM Above Kernel` segments
  `0xA2B00000/0xA4C00000/0xB0400000/0xC0000000/0xE7800000` + 5 Reserv
  `CDSP SEC`/`TIMA Region`/`RKP Region`/`Modem Shared`/`Camera Mem`)
  = +9; Payload block 1 removed → 3 added (`DRAM Above Payload` x2 +
  `SEC DEBUG RDX` Reserv) = +2; total +11, ends unchanged.
- Renames/size-only changes add 0 entries: D3 renames 5 (FD18DESC1),
  D4 QTIMER shrink (FD18DESC1 idx84). So FD-vs-source delta is purely
  +4/+3/+11 stack splits; no unresolved remainder (not UNRESOLVED).

## Harness

`scripts/test-memmaplib1.py` (stdlib, read-only): live re-parse of both
scopes — sha pin `3f4872e5…cbfde99`, 9123 B, 123 lines, array span
:18/:113, all 71 rows pinned (line,name,base,size literal), first/last
rows, MDSS/QTIMER+6 MDSSDESC1 rows, reconcile arithmetic/tokens
(MEMMAP1 `71 vs 89`, FD18DESC1 89, RESERVED2HUNT1 stack+split), audit
tokens. `--seed`: scratch copy `tmp/phase-memmaplib1/seed-MemoryMapLib.c`,
`"MDSS"`→`"MDSSx"` flip, must FAIL rc1.

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-memmaplib1.py` | PASS rc0 (pre-cleanup) | `logs/phase-memmaplib1-harness.log` |
| `nice -n 10 python3 scripts/test-memmaplib1.py --seed` | FAIL as required rc1 | `logs/phase-memmaplib1-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-memmaplib1-harness-postcleanup.log` |
| post-cleanup `--seed` | FAIL as required rc1 | `logs/phase-memmaplib1-seed-postcleanup.log` |

Cleanup: `tmp/phase-memmaplib1/` deleted entirely, verified absent
(`logs/phase-memmaplib1-cleanup.log`, written after deletion).
Deliverables ONLY: this audit, `scripts/test-memmaplib1.py`,
`logs/phase-memmaplib1-*.log`. No builds/device/flash/QEMU tested
(static source evidence only).

## Verdict

`MEMMAPLIB-SOURCE-TABLE-NAMED` — `MemoryMapLib.c` sha256
`3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99`,
123 lines, `gMemoryDescriptor[]` span :18–:113, **71 entries**
(first :22 `SEC DEBUG/LOG`, last :108 `SMMU`); MDSS:107 and QTIMER:104
MATCH MDSSDESC1 (QTIMER pre-D4 `0x00110000` inherited gap only);
FD delta 89−71=+18 = 71+4+3+11=89 (fwregions/reserved/reserved2 splits).
