# GPU19SYSROOTU1-AUDIT — UTF-16LE `\SystemRoot` path strings + ±128 B windows in qcdxkm7150.sys

Lane GPU19SYSROOTU1. LIGHT, read-only binary, no builds/device/network/QEMU/
disassemblers. Python stdlib strings only (decode UTF-16LE runs containing
the hits + >=4-char ASCII/UTF-16LE runs), `nice -n 10`, ≤30s/run.
Prior: `GPU18SYSROOT1-AUDIT.md` (A x1 @0x13da30 diag-format `\SystemRoot\%s`,
U x5 @0x142fd0, 0x143030, 0x18a7c0, 0x18b270, 0x18b330; supplemental U full
runs §1; ±256 B window / edge-full-run method; `\\SystemRoot` A x0/U x0),
`GPU17FILEOPEN1-AUDIT.md` (path-like run method: backslash-containing
printable run, len >=8, absolute offsets, edge-clipped full runs asserted).
Scratch only `tmp/phase-gpu19sysrootu1/` (removed, verified absent).
Logs: `logs/phase-gpu19sysrootu1-census.log` (+ harness logs §4).

Binary spot (live, read-only):
`vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys`, 2875504 B,
sha256 `02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c`
— MATCH (GPU18SYSROOT1/GPU17FILEOPEN1), no drift headline.

Note on the lane title form `\\SystemRoot`: live decoded strings begin with
single-backslash `\SystemRoot`; double-backslash `\\SystemRoot` is U x0
(and A x0, GPU18 §1). All x5 U paths below are quoted verbatim, ≤120 chars
each (actuals 37, 37, 44, 44, 45 chars).

## Verdict: GPU19SYSROOTU-PATHS-NAMED

All 5 UTF-16LE `\SystemRoot` hits are run starts of concrete paths (§1):
the identical lowercase-`system32` `.dat` path occurs x2
(`\SystemRoot\system32\qcdxsrmstore.dat` @0x142fd0 and @0x143030), and three
distinct `System32\drivers\...sys` paths occur x1 each
(`qcdispproxy.sys` @0x18a7c0, `paneldriver.sys` @0x18b270,
`bridgedriver.sys` @0x18b330). Extension census in the decoded hit strings:
`.dat` suffix x2 hits, `.sys` suffix x3 hits, `.bin` x0, `.mbn` x0,
`.ini` x0 in every hit string (§1 per-hit table). Merged ±128 B windows
(overlaps deduped before extraction, §2) quote x17 runs total (≤30, all
UTF-16LE, ASCII x0): memory-limit names before the `.dat` pair,
`ImagePath` + `Type`/`Start`/`ErrorControl` before `qcdispproxy.sys`, and
`%ServiceName%;Qualcomm Display Panel/Bridge Driver` descriptions before
the other two `.sys` paths.

## 1. Per-hit full UTF-16LE strings + extension census (live actuals)

Method: for each U hit offset (GPU18 §1, re-verified live §4), walk the
UTF-16LE run outward from the hit (printable ASCII char + NUL high byte at
absolute-even offsets); the hit is the run start in all x5 cases. Decoded
string quoted verbatim; stated cap ≤120 chars each. Extension census is
counts inside that decoded hit string only; suffix = string ends with the
extension (lowercase exact, as stored).

| Hit offset (U) | Run bytes [start,end) | Len | Decoded string (verbatim) | Extension census in decoded string |
|---|---|---|---|---|
| 0x142fd0 | [0x142fd0,0x14301a) | 37 | \SystemRoot\system32\qcdxsrmstore.dat | .dat x1 (suffix); .bin x0, .mbn x0, .ini x0, .sys x0 |
| 0x143030 | [0x143030,0x14307a) | 37 | \SystemRoot\system32\qcdxsrmstore.dat | .dat x1 (suffix); .bin x0, .mbn x0, .ini x0, .sys x0 |
| 0x18a7c0 | [0x18a7c0,0x18a818) | 44 | \SystemRoot\System32\drivers\qcdispproxy.sys | .sys x1 (suffix); .bin x0, .mbn x0, .dat x0, .ini x0 |
| 0x18b270 | [0x18b270,0x18b2c8) | 44 | \SystemRoot\System32\drivers\paneldriver.sys | .sys x1 (suffix); .bin x0, .mbn x0, .dat x0, .ini x0 |
| 0x18b330 | [0x18b330,0x18b38a) | 45 | \SystemRoot\System32\drivers\bridgedriver.sys | .sys x1 (suffix); .bin x0, .mbn x0, .dat x0, .ini x0 |

Path-suffix tokens (verbatim, after `\SystemRoot\`):
`system32\qcdxsrmstore.dat` x2 (0x142fd0, 0x143030);
`System32\drivers\qcdispproxy.sys` x1 (0x18a7c0);
`System32\drivers\paneldriver.sys` x1 (0x18b270);
`System32\drivers\bridgedriver.sys` x1 (0x18b330).
Case note: the two `.dat` paths store lowercase `system32`; the three
`.sys` paths store `System32` + lowercase `drivers`. No hit string
contains a format specifier (`%s`/`%S` x0 in all x5 decoded strings,
census log), unlike the ASCII `\SystemRoot\%s` @0x13da30 (GPU18 §2).

Aggregate over the x5 decoded hit strings: `.bin` x0, `.mbn` x0,
`.dat` x2 (suffix in 2/2 `.dat` hits), `.ini` x0, `.sys` x3
(suffix in 3/3 `.sys` hits).

## 2. ±128 B windows per hit, overlaps deduped (merged) — x17 runs (≤30)

Method (GPU17/GPU18-style): per-hit window `[hit-128, hit+128)` (256 B).
Overlapping per-hit windows are merged before extraction (dedupe stated):
hit pair (0x142fd0, 0x143030) distance 0x60 overlaps, hit pair
(0x18b270, 0x18b330) distance 0xc0 overlaps, hit 0x18a7c0 is a singleton.
Merged windows: W1 `[0x142f50,0x1430b0)` (hits 0x142fd0+0x143030),
W2 `[0x18a740,0x18a840)` (hit 0x18a7c0), W3 `[0x18b1f0,0x18b3b0)`
(hits 0x18b270+0x18b330). Extraction in-window: ASCII runs >=4 + UTF-16LE
runs >=4 at absolute-even offsets, absolute offsets quoted, deduped by
offset across the (disjoint) merged windows. Total x17 runs quoted
(≤30), all UTF-16LE; ASCII runs in merged windows x0. Counts per merged
window: W1 x5, W2 x6, W3 x6 (x5+x6+x6=17).

| Win | Offset | Enc | Run (verbatim) |
|---|---|---|---|
| W1 | 0x142f50 | U | itLimit † |
| W1 | 0x142f60 | U | MinimumSystemMemoryCommitLimit |
| W1 | 0x142fa0 | U | SmallSystemMemorySize |
| W1 | 0x142fd0 | U | \SystemRoot\system32\qcdxsrmstore.dat |
| W1 | 0x143030 | U | \SystemRoot\system32\qcdxsrmstore.dat |
| W2 | 0x18a740 | U | isplay Proxy † |
| W2 | 0x18a760 | U | Type |
| W2 | 0x18a770 | U | Start |
| W2 | 0x18a780 | U | ErrorControl |
| W2 | 0x18a7a0 | U | ImagePath |
| W2 | 0x18a7c0 | U | \SystemRoot\System32\drivers\qcdispproxy.sys |
| W3 | 0x18b210 | U | %ServiceName%;Qualcomm Display Panel Driver |
| W3 | 0x18b270 | U | \SystemRoot\System32\drivers\paneldriver.sys |
| W3 | 0x18b2d0 | U | %ServiceName%;Qualcomm Display Bridge Driver |
| W3 | 0x18b330 | U | \SystemRoot\System32\drivers\bridgedriver.sys |
| W3 | 0x18b390 | U | PanelDriver |
| W3 | 0x18b3a8 | U | pane † |

† Edge-clipped in-window forms (full underlying UTF-16LE runs, asserted
live §4): W1 left edge `itLimit` @0x142f50 is the tail of
`SystemMemoryCommitLimit` U @0x142f30 (run [0x142f30,0x142f5e)); W2 left
edge `isplay Proxy` @0x18a740 is the tail of
`%ServiceName%;Qualcomm Display Proxy` U @0x18a710
([0x18a710,0x18a758)); W3 right edge `pane` @0x18b3a8 is the head of
`paneldriver` U @0x18b3a8 ([0x18b3a8,0x18b3be)) extending past
0x18b3b0. Merging first (vs per-hit windows) is why the W3 bridge
description @0x18b2d0 and both W1 `.dat` paths appear in full here,
whereas a lone per-hit ±128 B window clips them.

Reading (strings only): W1 neighbors are memory-commit/size setting
names (`MinimumSystemMemoryCommitLimit`, `SmallSystemMemorySize`, plus
clipped `SystemMemoryCommitLimit`) immediately before the identical
`.dat` path pair. W2 neighbors are service-value names
(`Type`, `Start`, `ErrorControl`, `ImagePath`) immediately before
`qcdispproxy.sys` — `ImagePath` @0x18a7a0 is the nearest preceding run
(32 B before the path run, its NUL terminator at the path start).
W3 neighbors are `%ServiceName%` driver descriptions before each `.sys`
path (Panel @0x18b210 before `paneldriver.sys`, Bridge @0x18b2d0 before
`bridgedriver.sys`), then a `PanelDriver` / clipped `paneldriver` pair
after the bridge path. These contexts are neighborhood strings only;
no code/data-flow claim is made (§5).

## 3. Extension census (decoded hit strings only)

Per-hit authoritative counts are in §1. In the x5 decoded hit strings:
`.bin` x0 in every hit (0/5 hits contain it), `.mbn` x0 in every hit
(0/5), `.ini` x0 in every hit (0/5), `.dat` x1 in each of the 2 hits
@0x142fd0/0x143030 and x0 in the other 3, `.sys` x1 in each of the 3 hits
@0x18a7c0/0x18b270/0x18b330 and x0 in the other 2. No `.bin`/`.mbn`
firmware filename is named by any `\SystemRoot` UTF-16LE path string.

## 4. Harness

`scripts/test-gpu19sysrootu1.py` (stdlib only, `nice -n 10`, ≤30s/run):
live DXKM size/sha spot (2875504, `02b3e5ab...` MATCH); `\SystemRoot`
census A x1 @0x13da30 / U x5 offsets exact + `\\SystemRoot` A x0/U x0;
per-hit live UTF-16LE run re-decode exact (start=hit, end bytes,
decoded string verbatim, len 37/37/44/44/45 ≤120); per-hit extension
census exact (`.dat` x1/.sys x1 suffix hits, `.bin`/`.mbn`/`.ini` x0
every hit, other extensions x0 per hit); merged-window live
re-extraction exact x17 actuals (≤30, all U, ASCII x0; per-window
x5/x6/x6) incl. x3 edge full runs (`SystemMemoryCommitLimit` @0x142f30,
`%ServiceName%;Qualcomm Display Proxy` @0x18a710, `paneldriver`
@0x18b3a8 to 0x18b3be); this audit's tokens (verdict, sha, hit offsets,
window bounds, all quoted runs, extension phrases). `--seed` flips
`02b3e5ab` sha prefix in a tmp copy under `tmp/phase-gpu19sysrootu1/`
-> FAIL rc1 (expected). Scratch self-cleaned in all modes; post-cleanup
default run PASS rc0 with scratch absent.
Logs: `logs/phase-gpu19sysrootu1-census.log`,
`logs/phase-gpu19sysrootu1-harness.log`,
`logs/phase-gpu19sysrootu1-harness-seed.log`,
`logs/phase-gpu19sysrootu1-harness-postcleanup.log`.

## 5. Gaps

- Consumer binding: which registry value/service entry consumes each
  path (e.g. whether `qcdispproxy.sys` is the value of the preceding
  `ImagePath` name, and why the `.dat` path is duplicated verbatim at
  0x142fd0 and 0x143030) is not decided by strings alone; needs
  code/data-flow analysis, out of scope (no disassemblers per caps).
- `%ServiceName%` expansion: the W2/W3 description runs name the token
  literally; its substitution value is not in these windows.
- Beyond-window neighbors: runs past the merged-window edges (left-edge
  full runs @0x142f30/@0x18a710 continue left; `paneldriver` @0x18b3a8
  continues right past 0x18b3b0) are asserted live but not quoted beyond
  their full-run names in §2†.
- The ASCII format hit `\SystemRoot\%s` @0x13da30 (GPU18) and its `%s`
  argument remain unnamed by strings; no UTF-16LE hit here is a format.
