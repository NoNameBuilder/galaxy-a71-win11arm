# MDSSDESC1 audit — OVERLAP4_1 pair descriptor definitions in MemoryMapLib

Lane MDSSDESC1 (LIGHT, read-only). Python stdlib grep/read only,
`nice -n 10`, ≤45 s. No builds, no device/flash, no QEMU/network.
Scratch only `tmp/phase-mdssdesc1/` (seed copy there during seeded
run, deleted at end, verified absent). Logs
`logs/phase-mdssdesc1-*.log`. Source trees read-only; hash spot in
every harness log identical (`.c` sha pinned below).
Boot/display priority: MDSS/DISP_CC first, GPU/IMEM same method.

**VERDICT: `MDSSDESC-DEFINITIONS-NAMED`** — definitions found
**8/8** names (per-name table §2), missing ×0. MDSS/DISP_CC pair and
GPU_CC/GPU_CPR + IMEM pairs all `next-base-inside-prev` by literal
construction (§3). One inherited gap: live QTIMER size is pre-D4
`0x00110000`, FD18 `0x100000` only in D4 patch + built table (§4).

## Sources read first (quoted by token)

- OVERLAP4_1-AUDIT.md pair table (§2): pair 1 GPU_CC/GPU_CPR excess
  `0x6000`; pair 2 MDSS/DISP_CC excess `0x34000`; pair 3 IMEM
  Base/IMEM Cookie Base excess `0x1000`; pair 4 QTIMER/APSS_WDT_TMR1
  FD18 excess `0xf0000`. Parser method quoted there from
  FD18DESC1/test-fd18desc1.py: `b"SEC DEBUG/LOG\x00"`, stride
  `0x48=72` B, `name[32]`, `<QQ` Address/Length at +32/+40.
- QTIMERUSE1-AUDIT.md: definition method `MemoryMapLib.c:104`
  QTIMER line, hakios vendored copy identical sha256, live size
  pre-D4 `0x00110000` vs FD18 patched `0x100000`.

## Scopes (quoted)

| Scope | Path | Warrant |
|---|---|---|
| uefi (a71) | `/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/` | `config/a71.env:3` `MU_SILICIUM_SRC=/home/signalss/a71/uefi` |
| hakios vendored | `/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/` | QTIMERUSE1:36-38 vendored copy |

Scope walk (harness, live): each dir 2 files grepped
(`MemoryMapLib.c` 9123 B sha256
`3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99`;
`MemoryMapLib.inf` 413 B sha256
`159424f05f845ecb…`, prefix as printed by harness). Both scopes
byte-identical (`.c` and `.inf` sha match). Each of the 8 exact FD
name strings occurs ×1 in `.c` per scope, ×0 in `.inf`; missing
names ×0 in both scopes.

## Task 1 — per-name definition table (8/8, verbatim lines)

uefi path `/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c`
(hakios vendored copy lines identical, same line numbers/sha).

| Name | Line | Base literal | Size literal | Verbatim definition line |
|---|---|---|---|---|
| `GPU_CC` | 76 | `0x05090000` | `0x00010000` | `  {"GPU_CC", 0x05090000, 0x00010000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},` |
| `GPU_CPR` | 77 | `0x0509A000` | `0x00004000` | `  {"GPU_CPR", 0x0509A000, 0x00004000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},` |
| `MDSS` | 107 | `0x0AE00000` | `0x00134000` | `  {"MDSS", 0x0AE00000, 0x00134000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},` |
| `DISP_CC` | 97 | `0x0AF00000` | `0x00020000` | `  {"DISP_CC", 0x0AF00000, 0x00020000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},` |
| `IMEM Base` | 62 | `0x14680000` | `0x0002B000` | `  {"IMEM Base", 0x14680000, 0x0002B000, NoHob, MMAP_IO, INITIALIZED, Conv, NS_DEVICE},` |
| `IMEM Cookie Base` | 63 | `0x146AA000` | `0x00001000` | `  {"IMEM Cookie Base", 0x146AA000, 0x00001000, AddDev, MMAP_IO, INITIALIZED, Conv, NS_DEVICE},` |
| `QTIMER` | 104 | `0x17C00000` | `0x00110000` | `  {"QTIMER", 0x17C00000, 0x00110000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},` |
| `APSS_WDT_TMR1` | 105 | `0x17C10000` | `0x00001000` | `  {"APSS_WDT_TMR1", 0x17C10000, 0x00001000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},` |

Quoted definition lines total: 8 (≤16 cap). Gaps per name: none
missing (×0 missing per name); literal values match FD18 pair
table for 7/8 (case/zero-pad only differ). QTIMER size gap §4.

## Tasks 2-3 — size arithmetic per pair (computed from literals)

`delta = next_base - prev_base` (computed); class
`next-base-inside-prev` iff prev size > delta; excess (live
literals) `= prev_end - next_base`. FD18 excess from OVERLAP4_1
§2 for cross-check (live == FD18 except QTIMER, §4).

| Pair | Prev end (computed) | Next base | Delta (computed) | Prev size vs delta | Class | Excess live | FD18 excess |
|---|---|---|---|---|---|---|---|
| GPU_CC/GPU_CPR | `0x05090000+0x10000=0x050A0000` | `0x0509A000` | `0xA000` | `0x10000 > 0xA000` | `next-base-inside-prev` | `0x6000` | `0x6000` |
| MDSS/DISP_CC | `0x0AE00000+0x134000=0x0AF34000` | `0x0AF00000` | `0x100000` | `0x00134000 > 0x100000` | `next-base-inside-prev` | `0x34000` | `0x34000` |
| IMEM Base/IMEM Cookie Base | `0x14680000+0x2B000=0x146AB000` | `0x146AA000` | `0x2A000` | `0x0002B000 > 0x2A000` | `next-base-inside-prev` | `0x1000` | `0x1000` |
| QTIMER/APSS_WDT_TMR1 | `0x17C00000+0x110000=0x17D10000` | `0x17C10000` | `0x10000` | `0x00110000 > 0x10000` | `next-base-inside-prev` | `0x100000` | `0xf0000` (D4) |

- MDSS/DISP_CC (boot/display priority): MDSS size literal
  `0x00134000` vs DISP_CC base delta computed
  `0x0AF00000-0x0AE00000 = 0x100000`; size exceeds delta by
  `0x34000`, DISP_CC base inside MDSS range → overlap-by-
  construction class `next-base-inside-prev`, excess
  `0x0AF34000-0x0AF00000 = 0x34000` reproduces FD18.
- GPU_CC/GPU_CPR: delta `0x0509A000-0x05090000 = 0xA000` < size
  `0x00010000` → `next-base-inside-prev`, excess `0x6000`.
- IMEM: IMEM Cookie Base literal `0x146AA000` vs IMEM Base size:
  delta computed `0x146AA000-0x14680000 = 0x2A000` < size
  `0x0002B000` → `next-base-inside-prev`, excess `0x1000`;
  Cookie end `0x146AB000` == IMEM end.

## §4 QTIMER gap (inherited, stated not hidden)

Live :104 size `0x00110000` (FD17 form) gives live excess
`0x100000`; FD18 excess `0xf0000` needs D4 patched size
`0x00100000` (QTIMERUSE1 Task 1). Definition named, value gap
pre-D4-only. No other pair has a live-vs-FD18 literal gap.

## Harness

`scripts/test-mdssdesc1.py` (stdlib, read-only): live re-grep of
both scoped dirs (2 files each), `.c` sha pin
`3f4872e5…cbfde99` + `.inf` sha (hash spot every run), per-name
×1/×0 counts, exact verbatim line asserts at §2 line numbers
(parsed base/size from live lines), arithmetic per pair
(delta/size/excess/class tokens), OVERLAP4_1 tokens,
QTIMERUSE1 :104 token, audit verdict/token asserts.
`--seed`: scratch copy `tmp/phase-mdssdesc1/seed-MemoryMapLib.c`,
`"MDSS"`→`"MDSSx"` flip, must FAIL rc1.

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-mdssdesc1.py` | PASS rc0 (pre-cleanup) | `logs/phase-mdssdesc1-harness.log` |
| `nice -n 10 python3 scripts/test-mdssdesc1.py --seed` | FAIL as required rc1 | `logs/phase-mdssdesc1-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-mdssdesc1-harness-postcleanup.log` |

Cleanup: `tmp/phase-mdssdesc1/` deleted entirely, verified absent
(`logs/phase-mdssdesc1-cleanup.log`, written after deletion).
Deliverables ONLY: this audit, `scripts/test-mdssdesc1.py`,
`logs/phase-mdssdesc1-*.log`. No builds/device/flash/QEMU tested
(static source evidence only).

## Verdict

`MDSSDESC-DEFINITIONS-NAMED` — 8/8: GPU_CC.c:76
`0x05090000+0x00010000`, GPU_CPR.c:77 `0x0509A000+0x00004000`,
MDSS.c:107 `0x0AE00000+0x00134000`, DISP_CC.c:97
`0x0AF00000+0x00020000`, IMEM Base.c:62
`0x14680000+0x0002B000`, IMEM Cookie Base.c:63
`0x146AA000+0x00001000`, QTIMER.c:104
`0x17C00000+0x00110000` (pre-D4), APSS_WDT_TMR1.c:105
`0x17C10000+0x00001000`; all 4 pairs `next-base-inside-prev`
(live excess `0x6000`/`0x34000`/`0x1000`/`0x100000`).
