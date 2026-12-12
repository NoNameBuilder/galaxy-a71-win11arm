# GPU17FILEOPEN1-AUDIT — file-open/path tokens in qcdxkm7150.sys

Lane GPU17FILEOPEN1. LIGHT, read-only binary, no builds/device/network/QEMU/
disassemblers. Python stdlib strings only (raw ASCII/UTF-16LE substring
counts + >=4-char runs), `nice -n 10`, ≤30s/run.
Prior: `GPU16LOADRESET1-AUDIT.md` (window method, here ±96 B per task;
`LoadAndReset` x6 VedPil-only, `SecureUcodeLoad` @0x2a3ec8 isolated +37665 B),
`GPU14LOADIMG1-AUDIT.md` (whole-file token census method: exact primary,
UTF-16LE supplement), `GPU13SUCALL1-AUDIT.md` (27 staged GPU binaries;
7150 `.mbn` filenames x0 in all 27; `.mbn` A x1/U x18 DXKM only),
`GPU12INFFW1-AUDIT.md` via GPU13 (INF dests `qcvss7150.mbn` +
`qcdxkmsuc7150.mbn` -> system32 DIRID 11).
Scratch only `tmp/phase-gpu17fileopen1/` (removed, verified absent).
Logs: `logs/phase-gpu17fileopen1-census.log` (+ harness logs §4).

Binary spot (live, read-only):
`vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys`, 2875504 B,
sha256 `02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c`
— MATCH (GPU16LOADRESET1/GPU14LOADIMG1/GPU13SUCALL1), no drift headline.

## Verdict: GPU17FILEOPEN-TOKENS-NAMED

File-open/path tokens are present (§1): `ZwCreateFile` A x1 (the same
string gives `CreateFile` A x1 at +2 B), `\SystemRoot` A x1/U x5,
`System32` U x3 (A x0), `Drivers\` A x2/U x4. Zero both encodings:
`NtCreateFile`, `ZwOpenFile`, `OpenFile`, and both double-backslash
forms `\\SystemRoot` / `Drivers\\` (§1 method note). The first 3 hits
by offset (§2) are `\SystemRoot` A @0x13da30, `Drivers\` U @0x13e320,
`Drivers\` U @0x142cd6; their ±96 B windows quote 14 runs (≤20), of
which path-like (backslash-containing, len ≥8) x3: the `\SystemRoot\%s`
format run @0x13da30, a `\Registry\...\Drivers\DxKMD\...\Calibration\Default`
run @0x13e2e0, and a left-edge-clipped
`\Registry\...\GraphicsDrivers\MemoryManager` run @0x142c76. No `.mbn`
token occurs in any of the three windows (ASCII or UTF-16LE; harness
asserted, §4), so these windows name a path-format and registry paths,
not an mbn file-open. Nearest present token×encoding first-hit to
`SecureUcodeLoad` @0x2a3ec8 is `Drivers\` A @0x2a2a28 at −5280 B (§3);
`ZwCreateFile` first-hit is +78262 B after it.

## 1. Whole-file census (live actuals, exact case)

Method: raw substring counts over the full 2875504 B file. `A` = ASCII
exact; `U` = UTF-16LE exact, same case as listed. Backslash note: the
task tokens `\\SystemRoot` / `Drivers\\` are counted in both literal
forms — single-backslash (`\SystemRoot`, `Drivers\`) and double-
backslash (`\\SystemRoot`, `Drivers\\`) rows are separate below.

| Token | A | A offsets | U | U offsets |
|---|---|---|---|---|
| `CreateFile` | 1 | 0x2b7080 | 0 | — |
| `ZwCreateFile` | 1 | 0x2b707e | 0 | — |
| `NtCreateFile` | 0 | — | 0 | — |
| `ZwOpenFile` | 0 | — | 0 | — |
| `OpenFile` | 0 | — | 0 | — |
| `\SystemRoot` | 1 | 0x13da30 | 5 | 0x142fd0, 0x143030, 0x18a7c0, 0x18b270, 0x18b330 |
| `\\SystemRoot` | 0 | — | 0 | — |
| `System32` | 0 | — | 3 | 0x18a7d8, 0x18b288, 0x18b348 |
| `Drivers\` | 2 | 0x2a2a28, 0x2a38b0 | 4 | 0x13e320, 0x142cd6, 0x2a2ce0, 0x2a2d40 |
| `Drivers\\` | 0 | — | 0 | — |

Overlap: the `CreateFile` hit @0x2b7080 is the +2 B substring of the
`ZwCreateFile` hit @0x2b707e (one string, counted under both task
tokens); `OpenFile` x0 even so (`CreateFile` does not contain it).
Zero tokens (both encodings x0, §1): `NtCreateFile`,
`ZwOpenFile`, `OpenFile`, `\\SystemRoot`, `Drivers\\`.
Supplemental (lowercase UTF-16LE, outside the exact-case table; census
log): `system32` U x2 @0x142fe8, 0x143048; `drivers\` U x3 @0x18a7ea,
0x18b29a, 0x18b35a. Control: `SecureUcodeLoad` A x1 @0x2a3ec8, U x0.

## 2. First 3 hits by offset, windows ±96 B (any token class)

Method (GPU16-style, ±96 B per task): merged hits = every §1 token×
encoding occurrence (double-backslash forms contribute x0), sorted by
offset. First 3: `\SystemRoot` A @0x13da30, `Drivers\` U @0x13e320,
`Drivers\` U @0x142cd6. Window `[hit-96, hit+96)` (192 B); ASCII runs
>=4 in the chunk + UTF-16LE runs >=4 at absolute-even offsets,
absolute offsets quoted. Runs quoted: x14 total (≤20), all tabled
below including edge-clipped forms (†). Path-like (backslash-
containing printable run, length ≥8) x3, marked Y, quoted verbatim.

| Win | Offset | Enc | Run | Path-like |
|---|---|---|---|---|
| W1 | 0x13d9e0 | A | 0x%X | N |
| W1 | 0x13d9f0 | A | %s%s%s | N |
| W1 | 0x13d9f8 | U | ADThread | N |
| W1 | 0x13da10 | U | ADVsyncDisabled | N |
| W1 | 0x13da30 | A | \SystemRoot\%s | Y |
| W1 | 0x13da40 | A | [Qualcomm Display Diagnostic Log Buffer] | N |
| W1 | 0x13da70 | A | Version: v1.0 | N |
| W1 | 0x13da80 | A | 01:36:07 | N |
| W2 | 0x13e2c0 | U | DisplayInfo † | N |
| W2 | 0x13e2d8 | A | ROM_ | N |
| W2 | 0x13e2e0 | U | \Registry\Machine\Software\QCOM\Drivers\DxKMD\Miniport\Calibration\Default | Y |
| W2 | 0x13e378 | U | Data | N |
| W3 | 0x142c76 | U | achine\System\CurrentControlSet\Control\GraphicsDrivers\MemoryManager † | Y |
| W3 | 0x142d10 | U | 3D Core | N |

Windows: W1 `[0x13d9d0,0x13da90)` x8 runs; W2 `[0x13e2c0,0x13e380)` x4;
W3 `[0x142c76,0x142d36)` x2; total x8+x4+x2 = 14 runs quoted (≤20).
† left-edge-clipped in-window forms (run starts at window start and
extends before it; full underlying runs, harness-asserted §4):
`UEFIDisplayInfo` U @0x13e2b8 (W2 `DisplayInfo` is its tail), and
`\Registry\Machine\System\CurrentControlSet\Control\GraphicsDrivers\MemoryManager`
U @0x142c60 (W3 in-window form above is its tail from `achine...`).
Distinct quoted runs incl. these x2 full edge runs: 16 (≤20).

Reading (strings only): W1 path-like run is the format string
`\SystemRoot\%s` @0x13da30 between component/config runs and the
`[Qualcomm Display Diagnostic Log Buffer]` run — a SystemRoot-relative
format, no filename literal in-window. W2/W3 path-like runs are
`\Registry\Machine\...` calibration / GraphicsDrivers MemoryManager
registry paths. `.mbn` x0 ASCII+UTF-16LE in each window (also
`ZwCreateFile`/`NtCreateFile`/`ZwOpenFile`/`OpenFile` x0 in W1–W3;
the sole `ZwCreateFile` hit is far later, §3).

## 3. Distance table vs SecureUcodeLoad @0x2a3ec8

First-hit offset per present token×encoding class (signed delta =
first-hit − 0x2a3ec8, exact). Absent classes (§1 x0 rows) have no
first hit and no delta.

| Token×Enc | First hit | Delta (hex) | Delta (dec) |
|---|---|---|---|
| `CreateFile` A | 0x2b7080 | +0x131b8 | +78264 |
| `ZwCreateFile` A | 0x2b707e | +0x131b6 | +78262 |
| `\SystemRoot` A | 0x13da30 | -0x166498 | -1467544 |
| `\SystemRoot` U | 0x142fd0 | -0x160ef8 | -1445624 |
| `System32` U | 0x18a7d8 | -0x1196f0 | -1152752 |
| `Drivers\` A | 0x2a2a28 | -0x14a0 | -5280 |
| `Drivers\` U | 0x13e320 | -0x165ba8 | -1465256 |

Overall first hit per token (min across encodings, from §1): `CreateFile`
0x2b7080 A, `ZwCreateFile` 0x2b707e A, `\SystemRoot` 0x13da30 A,
`System32` 0x18a7d8 U, `Drivers\` 0x13e320 U. Nearest to
`SecureUcodeLoad` @0x2a3ec8: `Drivers\` A @0x2a2a28 at −5280 B
(0x14a0 before); no present class first-hit lies within ±512 B of the
suc anchor. The `ZwCreateFile` string @0x2b707e is +78262 B after it.

## 4. Harness

`scripts/test-gpu17fileopen1.py` (stdlib only, `nice -n 10`, ≤30s/run):
live DXKM size/sha spot (2875504, `02b3e5ab...` MATCH); §1 census
asserted exact per token×encoding (all A/U offset lists, zero rows
x0 both encodings, overlap `CreateFile` = `ZwCreateFile`+2),
`SecureUcodeLoad` x1 @0x2a3ec8 control, supplemental lowercase UTF-16LE
`system32` x2 / `drivers\` x3 offsets; merged first-3 hits by offset
exact; per-window live re-extraction exact offset/encoding/run
asserts (x8/x4/x2 = 14 actuals, ≤20 quoted incl. x2 full edge runs
@0x13e2b8/@0x142c60 asserted live); path-like runs in W1–W3 exact
x3 @0x13da30/0x13e2e0/0x142c76 verbatim; `.mbn` x0 ASCII+UTF-16LE in
each window; §3 signed-distance asserts exact for all 7 present
classes incl. nearest −5280; this audit's tokens (verdict, sha, hit
offsets, quoted runs, deltas). `--seed` flips `02b3e5ab` sha prefix
in a tmp copy under `tmp/phase-gpu17fileopen1/` -> FAIL rc1
(expected). Scratch self-cleaned in all modes; post-cleanup default
run PASS rc0 with scratch absent.
Logs: `logs/phase-gpu17fileopen1-census.log`,
`logs/phase-gpu17fileopen1-harness.log`,
`logs/phase-gpu17fileopen1-harness-seed.log`,
`logs/phase-gpu17fileopen1-harness-postcleanup.log`.
