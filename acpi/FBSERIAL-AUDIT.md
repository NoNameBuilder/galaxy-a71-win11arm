# FBSERIAL-AUDIT — FrameBufferSerialPortLib write-path hang check (LH-d)

Host-only static source + PCD values. No device ops, no Mu edits, no
git ops. Scratch only `tmp/phase-fbserial/` (snapshots first, deleted
at end). Logs `logs/phase-fbserial-*.log`.
Inputs: `acpi/R01TRACE-AUDIT.md` (R01: SecLog override dropped →
FrameBufferSerialPortLib linked all modules; SEC-linked; first visible
writes DxeCore GCD lines pre-assert), `acpi/DEBUGCAP-AUDIT.md` (FB raw
90×100, no scrollback), `acpi/HANGSYNTH-AUDIT.md` LH-d (#4, class-C
only), `acpi/GCD-AUDIT.md`.

**Source-location correction:** grep of the Basecore feed
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c` for
`FrameBufferSerialPortLib` returns **0 files** (inventory log). The
library is SiliciumPkg-specific; the impl snapshotted (verbatim `cp`)
from the read-only live tree is
`/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Library/FrameBufferSerialPortLib/`
(`FrameBufferSerialPortLib.c/.inf`, `FrameBuffer.h`, `Font.h`), plus
`a71.dsc`, `SiliciumPkg.dsc.inc/.dec`, `MemoryMapLib.c`,
`MemoryMapHelper.c`, `Sec.c`, and Basecore-feed `ArmArchTimerLib.c`
(TimerLib body). All `file:line` below are snapshot = live lines.

## Verdict (§4 first)

**No — FB-serial block/fault is not reachable at FD10 volume.**
Write path: no buffering, direct per-char glyph pixel stores, no
`while` in the library, one bounded external delay per newline.
Geometry: worst-case glyph ends 8 B inside the 10,368,000 B frame,
which sits inside the 25,165,824 B (24 MiB) region with
14,797,824 B spare; wrap clears + restarts, never advances past the
buffer. Only conditional wait on the path is TimerLib's
`while (TimerTicks64 > 0)` — it terminates iff `CNTVCT` advances;
no static evidence it is frozen on FD10 (freq = 0 returns at once).
SEC-stage success does **not** exercise delay/flush/glyph code
(WARN-masked, §3); DxeCore pre-assert volume is ~2 lines, far below
the 9,000-char / 100-row wrap point. LH-d stays #4, class-C-only;
its write-path block/fault sub-hypotheses are closed modulo the
frozen-counter residual (host-unprovable, no evidence).

## 1. Write path — `SerialPortWrite` impl

`FrameBufferSerialPortLib.c` (LIBRARY_CLASS `SerialPortLib`,
`MODULE_TYPE = BASE`, `.inf:5-7`; FixedPcd Width/Height/ColorDepth/
Delay `.inf:24-28`):

| Step | Location | Behaviour |
|---|---|---|
| Locate FB | `:252` → `GetFrameBufferMemory` `:220-239` | `LocateMemoryRegionByName("Display Reserved")` `:228`, then `("Display_Reserved")` `:229`. Helper (`MemoryMapHelper.c:21-33`) writes the descriptor **only on match**, bounded `for i<MemoryDescriptorCount`. Second call never matches the table name (`MemoryMapLib.c:50` is `"Display Reserved"`), returns NOT_FOUND, first result preserved. Works, wastefully (2 linear scans ~111 descs per call). |
| Not found | `:253-255` | `return 0` — silent drop, no block. |
| IRQ bracket | `:258-273` | Save/disable interrupts around glyph loop, restore after (before flush). |
| Char loop | `:266-268` | `for (UINTN i = 0; i < NumberOfBytes; i++) WriteFrameBuffer(FbBase, FbLength, *Buffer++);` — **no buffer, no batching**: caller bytes consumed one by one. |
| Flush | `:276` | `WriteBackInvalidateDataCacheRange((VOID*)FbBase, FbLength)` — once per `SerialPortWrite` call, whole 24 MiB region. Bounded external lib; no wait loop in this file. Expensive, not blocking. |
| Return | `:278` | `return NumberOfBytes`. `SerialPortInitialize` `:326-329` returns SUCCESS immediately; `SerialPortPoll` FALSE `:292-295`. |

`WriteFrameBuffer` `:156-218`, per char:

- `GetFbPositions` `:173` → cursor pointer + maxima (§2).
- Skip `>=127` `:176-178`; control `<32` `:181-189` (`'\n'` →
  `AdvanceNewLine`, `'\r'` → `XPos=0`; others dropped).
- Leading-space skip at `XPos==0` `:192-194` (GCD line 2 loses its
  two leading spaces — DEBUGCAP noted, harmless).
- Glyph pixels: `Pixels = FbBase + YPos*GlyphHeight*(FB_WIDTH*FB_BPP)
  + XPos*GlyphWidth*FB_BPP` `:204-206`, then `DrawGlyph` `:209`.
- `DrawGlyph` `:69-98` → `DrawRow` `:38-67` → `DrawPixel` `:12-34`:
  direct byte stores `*Pixels++` `:26`, all loops bounded —
  `i<FontScale` `:19,:46`, `j<FB_BPP` `:24`, `j<FONT_WIDTH` `:51`,
  `Row<12` `:86`. No `memcpy`/`memset` per char. **No `while`
  anywhere in the file** (harness-asserted).
- `XPos++` `:212`; `if (XPos >= MaxPosition.XPos) AdvanceNewLine`
  `:215-217` (wrap = next row, not overwrite).

`AdvanceNewLine` `:100-123` — the only wait/flush-adjacent work:

- `MicroSecondDelay(FB_DELAY_US)` `:108` — exactly one call site in
  the library; = `PcdFrameBufferDelay|10000` µs (10 ms)
  (`SiliciumPkg.dsc.inc:97`, `FrameBuffer.h:10`). Fires per `'\n'`
  and per X-wrap.
- `XPos=0; YPos++` `:111-112`, then `if (YPos >= MaxPosition.YPos)`
  `:115` → `ZeroMem(FbBase, FB_WIDTH*FB_HEIGHT*FB_BPP)` `:117` +
  `(0,0)` `:120-121`. Note: zeroes only the frame bytes, **not**
  the tail cursor slot (§2) — deliberate, cursor survives.
- Timer body (`ArmArchTimerLib.c`, snapshot): `MicroSecondDelay`
  `:140-159` chunks `while (MicroSeconds >= 1000000U)` `:149`
  (decrements by argument — bounded); `NanoSecondDelay`
  `while (TimerTicks64 > 0)` `:117`, subtracting
  `MIN(TimerTicks64, DeltaCounterVal)` from successive
  `ArmGenericTimerGetSystemCount()` reads `:118-124`. Ticks =
  `NanoSeconds × GetPlatformTimerFreq() / 1e9` `:111`: freq 0 →
  ticks 0 → immediate return. **Block condition exists only if
  CNTVCT stops advancing**; nothing in FD10 static sources freezes
  it, and the generic timer is free-running hardware. This is the
  sole unbounded-if-frozen wait reachable from `SerialPortWrite`.

Timeout/block summary: library loops all bounded by
`NumberOfBytes` / `FontScale` / `FONT_WIDTH` / 12 / descriptor
count; no timeout parameter consulted (`SerialPortSetAttributes`
is `EFI_UNSUPPORTED` `:311-322`); sole conditional wait = TimerLib
above; sole whole-region ops = 24 MiB cache flush per call and
10,368,000 B `ZeroMem` per Y-wrap — slow, bounded, not a hang.

## 2. FB geometry vs descriptor (FD10)

PCDs: **there is no PCD base/size.** `.dec` defaults are 0
(`SiliciumPkg.dec:39-42`); `a71.dsc:88-90` sets
`PcdFrameBufferWidth|1080`, `Height|2400`, `ColorDepth|32`;
`SiliciumPkg.dsc.inc:97` sets Delay 10000. Base/size come solely
from the descriptor table: `MemoryMapLib.c:50`
`{"Display Reserved", 0x9C000000, 0x01800000, AddMem, MEM_RES,
SYS_MEM_CAP, Reserv, WRITE_THROUGH_XN}` (24 MiB). `GPU_CC`
`:76` (`0x05090000+0x10000`, MMIO) is a register block, not the FB;
no other descriptor claims the frame.

Arithmetic (harness-recomputed from parsed tokens; `Font.h:34-35`
5×16, `FrameBuffer.h:7-9`):

| Quantity | Value |
|---|---|
| FontScale (`GetFontScale` `:125-133`, min dim 1080 ≥ 426 → 1080/426) | 2 |
| Glyph cell `(5+1)*2 × (16-4)*2` | 12×24 px |
| MaxX `1080/((5+1)*2)` `:149` / MaxY `2400/((16-4)*2)` `:150` | **90 × 100** (matches DEBUGCAP) |
| Scanline / stride `(1080-5*2)*4` `:76` | 4320 B / 4280 B (+40 B glyph = 4320 ✓) |
| Frame bytes `1080*2400*4` | 10,368,000 (`0x9E3400`) |
| Region bytes | 25,165,824 (`0x1800000`); margin **14,797,824 B** |
| Cursor slot `FbBase+FbLength-8` `:146` | `0x9D7FFFF8` (last 8 B; 2×UINT32 `FrameBuffer.h:15-18`) |
| Worst glyph start (X=89,Y=99) | 10,268,592 |
| Worst glyph end (excl.) | **10,367,992 = frame − 8** (spacing column) |
| Capacity before clear | 90×100 = **9,000 chars** |

Fit verdict: every in-invariant write lands inside the frame, and
the frame inside the region — **no out-of-range write after N
chars**. Wrap logic proves it: X reaching 90 advances a line
(`:215`); Y reaching 100 (`YPos++` then `>=` check `:112-115`)
clears the frame and restarts at (0,0) **before** any glyph is
drawn at Y=100 (whose row start would be exactly frame-end,
10,368,000). So at volume the behaviour is clear-and-restart
alike DEBUGCAP's no-scrollback — older text erased, never a fault
and never a scroll. Pre-assert volume (~2 lines) never reaches
even the first wrap-clear (§3).

Garbage-cursor escape (theoretical): pixel offset `:205-206` is
unchecked against `FbLength`; a corrupted tail cursor could place
`Pixels` outside the region. Boot-path preclusion stands
(R01TRACE §4): SEC `ClearFrameBuffer` (`Sec.c:34`) zeroes the
**whole region including the tail slot** before any write, and
both wrap paths re-bound X/Y. No FD10 writer to the tail slot
other than this library's `XPos/YPos` increments.

## 3. SEC stage vs DxeCore stage — same lib, different gating/volume

Correction to the lane premise parenthetical: in FD2/FD10 the SEC
module links **FrameBufferSerialPortLib, not SecLog** (glyph table
present, `LOGM` absent both FDs — R01TRACE §3; the pristine
`a71.dsc:133` SecLog token is what the windows patch dropped).
The SEC/DxeCore difference is print-level gating and volume, not
implementation:

- SEC success path executes **zero glyph writes**: 
  `SerialPortInitialize()` (`Sec.c:104`) is the FB lib no-op
  (`:326-329`); `PrintFirmwareVersion` WARN lines (`Sec.c:46-49`)
  are dropped by `DebugPrintMarker` under
  `PcdDebugPrintErrorLevel|0x80000040` (`a71.dsc:43` = ERROR+INFO;
  WARN bit clear) before `SerialPortWrite` is reached; heap-found
  path is silent (`Sec.c:62-89`). What does run:
  `ClearFrameBuffer` `ZeroMem` of the whole 24 MiB region
  (`Sec.c:29-34`, via `:43`) — proves the region writable and the
  cursor zeroed, nothing about delay/flush/glyphs. (Consequently
  any "DXE Heap line seen" in SEC cannot be a success-path DEBUG
  line under the FD10 mask; R01TRACE §2 models it the same way.)
- DxeCore is the first unmasked volume: GCD INFO lines
  (`CoreInitializeMemoryServices:` + `BaseAddress…`, FD10
  `Gcd.c:2785-2786`) each end `'\n'` → 2× 10 ms delays + 2×
  24 MiB flushes, ~30 + ~107 chars ≈ 1.5 rows of 90×100.
  Pre-assert, wrap-clear cannot fire (needs 100 lines / 9,000
  chars). Even dozens of AP1–AP6 `Loading driver` lines stay
  orders below capacity. Volume therefore distinguishes the
  stages (0 writes vs first writes) but does not make FB-full,
  wrap-fault, or delay-accumulation reachable before the assert:
  worst modelled pre-assert delay cost ≈ 20 ms + flushes.
- A frozen-CNTVCT hang, if it existed, would thus present as a
  **DxeCore-only** stop despite SEC "success" — SEC success is
  non-evidence for the timer path. That residual is exactly why
  the timer wait is flagged in §1 rather than dismissed.

## 4. Verdict + predicted screen if reachable

**FD10 volume: NO.** No block condition in the library itself;
geometry fits with 14,797,824 B margin and wrap-clears at
9,000 chars; the only conditional wait (TimerLib CNTVCT poll)
has no static freeze evidence and no-ops at freq 0. LH-d's
display-path block remains live only as the frozen-counter /
garbage-cursor residuals above — mechanism-weak, class-C-only,
rank #4 unchanged (HANGSYNTH).

Hypothetical predicted screen if the timer-residual fired:
hang inside the first `'\n'` → `MicroSecondDelay` (`:108`) during
the first GCD `SerialPortWrite`. Glyph stores already went
direct to the WRITE_THROUGH region, but the `:276` flush never
runs and interrupts stay disabled (`:262`): frozen screen shows
the complete first line `CoreInitializeMemoryServices:` (WT
memory likely visible; at worst a partial first line if any
cache residency hides tail glyphs), **no** `BaseAddress…` line,
**no** ASSERT — class C frozen predecessor (R01TRACE §4). A
clean `Gcd.c(2518)`/`(529)` ASSERT line exonerates this path
entirely, since ASSERT text traverses the same writer.

## 5. Harness

`scripts/test-fbserial.py` (stdlib only; snapshot-first, then live
`/home/signalss/a71/uefi` / Basecore feed, so post-cleanup PASS
reads live trees): source tokens (bounded char loop, per-char
`WriteFrameBuffer`, per-call flush, single `MicroSecondDelay`
site, no `while`, tail-cursor formula, X/Y wrap comparators,
wrap `ZeroMem`, locate + not-found return, IRQ bracket) +
parsed PCD/font/descriptor geometry (scale 2, 90×100,
10,368,000 ≤ 25,165,824, worst-end = frame−8, Y=100 start =
frame-end, 9,000-char capacity) + TimerLib wait tokens.

Seed `--seed`: copies the FB lib source to
`tmp/phase-fbserial/seed-FrameBufferSerialPortLib.c`, flips the
Y-wrap comparator `>= MaxPosition.YPos` → `>`, seeded verify
must FAIL rc1 (1 check), production sha256 unchanged, seed copy
removed.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-fbserial.py` | PASS rc0, pre-cleanup | `logs/phase-fbserial-harness.log` |
| `python3 scripts/test-fbserial.py --seed` | FAIL as required rc1 | `logs/phase-fbserial-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-fbserial-harness-postclean.log` |

Evidence: `logs/phase-fbserial-inventory.log` (snapshot list;
Basecore grep = 0, uefi impl location).

## Cleanup

Scratch only `tmp/phase-fbserial/`; deleted before finish,
verified absent (`logs/phase-fbserial-cleanup.log`), harness
re-run PASS post-cleanup. No other paths written besides this
audit, `scripts/test-fbserial.py`, and `logs/phase-fbserial-*.log`.
