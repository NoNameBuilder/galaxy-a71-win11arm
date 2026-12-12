# GPU18SYSROOT1-AUDIT — \SystemRoot\%s format window deep census in qcdxkm7150.sys

Lane GPU18SYSROOT1. LIGHT, read-only binary, no builds/device/network/QEMU/
disassemblers. Python stdlib strings only (raw ASCII/UTF-16LE substring
counts + >=4-char runs), `nice -n 10`, ≤30s/run.
Prior: `GPU17FILEOPEN1-AUDIT.md` (\SystemRoot A x1/U x5, first window
diag-format `\SystemRoot\%s` @0x13da30, ZwCreateFile A x1, .mbn x0 in
first-3 windows), `GPU16LOADRESET1-AUDIT.md` (window method contrast:
±128 B per-hit windows, union dedupe, edge-truncated runs asserted live,
≤30 quoted).
Scratch only `tmp/phase-gpu18sysroot1/` (removed, verified absent).
Logs: `logs/phase-gpu18sysroot1-census.log` (+ harness logs §4).

Binary spot (live, read-only):
`vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys`, 2875504 B,
sha256 `02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c`
— MATCH (GPU17FILEOPEN1), no drift headline.

## Verdict: GPU18SYSROOT-WINDOW-NAMED

Deep window ±256 B around the sole ASCII hit (§2 table, x19 runs ≤30)
names three classes in strings only: (a) preceding UTF-16LE
thread/timer/config names + format fragments (`0x%X`, `%s%s%s`);
(b) the single firmware-path format `\SystemRoot\%s` @0x13da30 A;
(c) a diagnostic-log header/label cluster from @0x13da40 onward
(`[Qualcomm Display Diagnostic Log Buffer]`, version/build stamps,
`[Display #%i ...]` labels). Printable `%s`/`%S` format runs in-window
are exactly %s x3 / %S x0 (§3). Filename extensions `.bin`/`.mbn`/
`.dat`/`.ini` are x0 both encodings in-window (§3), so no filename
literal in-window names the `%s` argument — gap (§5). The 5 UTF-16LE
`\SystemRoot` hits elsewhere are concrete `.dat`/`.sys` paths, not
formats (§1 supplement).

## 1. Whole-file \SystemRoot census (live actuals vs GPU17)

Method: raw substring counts over the full 2875504 B file. `A` = ASCII
exact; `U` = UTF-16LE exact, same case as listed. Backslash forms are
separate rows (single vs double leading backslash).

| Token | A | A offsets | U | U offsets |
|---|---|---|---|---|
| `\SystemRoot` | 1 | 0x13da30 | 5 | 0x142fd0, 0x143030, 0x18a7c0, 0x18b270, 0x18b330 |
| `\\SystemRoot` | 0 | — | 0 | — |
| `\SystemRoot\%s` | 1 | 0x13da30 | 0 | — |
| `SystemRoot` (bare, control) | 1 | 0x13da31 | 5 | 0x142fd2, 0x143032, 0x18a7c2, 0x18b272, 0x18b332 |

Offsets MATCH GPU17FILEOPEN1 §1 exactly (A x1, U x5, double-backslash
x0 both encodings), no drift headline. The sole ASCII hit is the
`%s` format at its run start @0x13da30; the bare `SystemRoot` A hit
@0x13da31 is its +1 B substring (one string).

Supplemental (live, harness-asserted §4): each U hit is the start of a
full UTF-16LE run, a concrete path with no format specifier:

| U offset | Full UTF-16LE run |
|---|---|
| 0x142fd0 | \SystemRoot\system32\qcdxsrmstore.dat |
| 0x143030 | \SystemRoot\system32\qcdxsrmstore.dat |
| 0x18a7c0 | \SystemRoot\System32\drivers\qcdispproxy.sys |
| 0x18b270 | \SystemRoot\System32\drivers\paneldriver.sys |
| 0x18b330 | \SystemRoot\System32\drivers\bridgedriver.sys |

## 2. Deep window [0x13da30−256, 0x13da30+256) = [0x13d930, 0x13db30)

Method (GPU16/GPU17-style): window 512 B; ASCII runs >=4 in the chunk +
UTF-16LE runs >=4 at absolute-even offsets, absolute offsets quoted.
x19 runs (≤30), all tabled. Class per run (strings only):
`name/config` = thread/timer/event or config-property name, no format
specifier, no diag/log/path token; `fmt-frag` = bare format fragment;
`firmware-path-fmt` = path format; `diag/log` = diagnostic-log token
per run quoted in the Run column.

| Offset | Enc | Run | Class |
|---|---|---|---|
| 0x13d938 | U | HistogramEvent | name/config (Event) |
| 0x13d958 | U | BacklightABAThread | name/config (Thread) |
| 0x13d980 | U | SBCTimer | name/config (Timer) |
| 0x13d998 | U | SBCThread | name/config (Thread) |
| 0x13d9b0 | U | ds_sharedDataType | name/config |
| 0x13d9e0 | A | 0x%X | fmt-frag |
| 0x13d9f0 | A | %s%s%s | fmt-frag (%s) |
| 0x13d9f8 | U | ADThread | name/config (Thread) |
| 0x13da10 | U | ADVsyncDisabled | name/config |
| 0x13da30 | A | \SystemRoot\%s | firmware-path-fmt |
| 0x13da40 | A | [Qualcomm Display Diagnostic Log Buffer] | diag/log (Diagnostic Log) |
| 0x13da70 | A | Version: v1.0 | diag/log (Version) |
| 0x13da80 | A | 01:36:07 | diag/log (build time) |
| 0x13da90 | A | Nov 17 2023 | diag/log (build date) |
| 0x13daa0 | A | Kernel Mode Driver Created On: %s %s | diag/log (driver-created) + %s |
| 0x13daca | A | [Display #%i (inactive)] | diag/log (Display label) |
| 0x13daea | A | [Display #%i - Primary] | diag/log (Display label) |
| 0x13db0a | A | [Display #%i - Secondary] | diag/log (Display label) |
| 0x13db2a | A | [Displ † | diag/log (Display label, clipped) |

Class counts: name/config x7 (all U), fmt-frag x2, firmware-path-fmt
x1, diag/log x9 (all A); total x19. No other backslash-containing run
in-window: `\SystemRoot\%s` is the sole path-like run.
† Right-edge-clipped: in-window `[Displ` @0x13db2a is the head of the
full run `[Display #%i - Tertiary]` @0x13db2a extending past
0x13db30 (harness-asserted live, §4). Left-edge note (offsets only,
not quoted, <4 in-window): full run `BacklightLockEvent` U @0x13d910
extends to 0x13d934, so only its 2-char tail falls in-window.

Reading (strings only): the firmware-path format sits at the seam
between name/config + fmt-frag runs (left) and the diag/log header
cluster (right, starting with the Diagnostic Log Buffer run 16 B
after the format's NUL). Strings alone do not tie the `%s` to a
diag-log filename vs a firmware filename.

## 3. %s-arg candidates + filename extensions in-window

Printable format runs containing `%s` or `%S` in-window, exact list
(x3, verbatim; harness-asserted live):

| Offset | Enc | Run (verbatim) |
|---|---|---|
| 0x13d9f0 | A | %s%s%s |
| 0x13da30 | A | \SystemRoot\%s |
| 0x13daa0 | A | Kernel Mode Driver Created On: %s %s |

`%S` x0 in-window (ASCII+UTF-16LE); raw `%s` occurrences in-window:
ASCII x6 (3+1+2 above), UTF-16LE x0. `0x%X` @0x13d9e0 and the
`[Display #%i ...]` runs carry no `%s`/`%S`.

Filename-extension tokens in-window [0x13d930, 0x13db30), exact case:

| Token | ASCII in-window | UTF-16LE in-window |
|---|---|---|
| `.bin` | x0 | x0 |
| `.mbn` | x0 | x0 |
| `.dat` | x0 | x0 |
| `.ini` | x0 | x0 |

So no in-window run names a `.bin`/`.mbn`/`.dat`/`.ini` candidate for
any `%s` argument. (Whole-file contrast is in the census log only;
the §1 U `\SystemRoot` runs outside this window do carry `.dat`/`.sys`
concrete filenames.)

## 4. Harness

`scripts/test-gpu18sysroot1.py` (stdlib only, `nice -n 10`, ≤30s/run):
live DXKM size/sha spot (2875504, `02b3e5ab...` MATCH); §1 census
asserted exact per token×encoding (A x1 @0x13da30, U x5 offsets,
`\\SystemRoot` x0 both, `\SystemRoot\%s` A x1/U x0, bare control);
§1 supplemental U full-run strings exact x5; deep-window live
re-extraction exact offset/encoding/run asserts (x19 actuals, ≤30,
incl. right-edge full run `[Display #%i - Tertiary]` @0x13db2a and
left-edge `BacklightLockEvent` U @0x13d910 asserted live); per-class
offset lists exact (name/config x7, fmt-frag x2, firmware-path-fmt x1,
diag/log x9); `%s`-format run list exact x3 verbatim + `%S` x0 both
encodings + raw `%s` A x6/U x0 counts; extension x0 both encodings
in-window for `.bin`/`.mbn`/`.dat`/`.ini`; this audit's tokens
(verdict, sha, hit offsets, quoted runs, class counts). `--seed`
flips `02b3e5ab` sha prefix in a tmp copy under
`tmp/phase-gpu18sysroot1/` -> FAIL rc1 (expected). Scratch self-cleaned
in all modes; post-cleanup default run PASS rc0 with scratch absent.
Logs: `logs/phase-gpu18sysroot1-census.log`,
`logs/phase-gpu18sysroot1-harness.log`,
`logs/phase-gpu18sysroot1-harness-seed.log`,
`logs/phase-gpu18sysroot1-harness-postcleanup.log`.

## 5. Gaps

- `%s` argument source/value: not named by any string in-window
  (no filename literal, no extension token, §3); resolved only by
  code/data-flow analysis, out of scope (no disassemblers per caps).
- Role of the format: diag-log file path vs firmware path cannot be
  decided from strings alone — the format sits between config/format
  fragments and the Diagnostic Log Buffer header (§2 reading).
- Right-edge diag/log labels continue past 0x13db30
  (`[Display #%i - Tertiary]` full run, then External labels in the
  census probe); only the head `[Displ` is in-window.
