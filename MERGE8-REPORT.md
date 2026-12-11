# Phase-merge8 report — SPK1 (TAS256X) onto `acpi/merged7/a71-merged7.dsl`

Host-only, no device ops, no FD build, no git ops. Candidate:
`acpi/merged8/a71-merged8.dsl` (3679 lines, 161791 B, sha256
`4109e684e25d4f231651739b20a1c625d8bd8737fc03b4eb548eb0c7f4aba4d4`).
Merged7 base: 3564 lines, 155793 B, sha256
`315e300a32274bef2fd99cb8179890c2b3933fb4822915fd4f827ea54e514f8c`.
Harness: `scripts/test-merge8.py` (stdlib, **34 PASS / 0 FAIL**,
`logs/phase-merge8-harness.log`, rerun PASS after scratch cleanup).
Scratch `tmp/phase-merge8/` removed at lane end.

**Verdict: POSITIVE merge.** Baseline matched brief expectation exactly
(iasl merged7 0 errors; validator merged7 exit 1, single CAMP FAIL 491),
so merge proceeded. One documented validator delta: merged8 gains
exactly one new FAIL, `FAIL iasl … 6035`, caused solely by the
validator's internal plain `iasl` call lacking `-vw 6035` (see below).
With `-vw 6035` merged8 compiles 0 errors / 0 warnings. No other new
FAIL; CAMP FAIL identical.

## Snapshot (worktree used; git-HEAD byte-identical)

Inputs copied into own scratch `tmp/phase-merge8/` at lane start
(`logs/phase-merge8-inventory.log`); no sibling pruning hit. Worktree
copies used; `git cat-file -p HEAD:<path>` verified byte-identical
(same sha256) for merged7, extra-taswin, checker, MERGE7-REPORT, so
fallback was available but not needed. `acpi/MERGE7-REPORT.md` absent;
report read at repo root `MERGE7-REPORT.md` (sha `7250839b…`).

| Input | sha256 (worktree = HEAD) |
|---|---|
| `acpi/merged7/a71-merged7.dsl` | `315e300a…` (155793 B) |
| `acpi/extra-taswin.dsl` | `770b011e…` (5997 B, 114 lines) |
| `scripts/check-acpi.py` | `2c2c46a1…` (verified expected v8 sha) |
| `acpi/TASWIN-AUDIT.md` | `a73f9ed2…` (POSITIVE fragment source) |

CAMP snapshot rule: `acpi/extra-campfix.dsl` was **absent at lane
start** and landed mid-lane (sha `175b1ce0…`) as **NEGATIVE**
zero-scope/comment-only (`acpi/CAMP-AUDIT.md`: "Checker
mapping/input bug. ACPI is correct; no DSL change"). Not positive →
not applied; CAMP baseline left untouched. Merged8 CAMP `_CRS` IRQ set
remains `{491,492,493}` inherited verbatim from merged7.

## Merge

Whole `acpi/extra-taswin.dsl` inserted **verbatim** (comments +
`Scope (\_SB) { Device (SPK1) … }`, exactly as fragment specifies)
immediately before `Device (IC10)` (merged8 line 906), i.e. inside the
first `\_SB` scope after `Device (I2C1)`/`Device (GIO0)`, per fragment
merge recipe anchor. Insert-only diff: 115 inserted lines (blank
separator + 114 fragment lines), **0 deletions/modifications**
(`logs/phase-merge8-diff.log`, harness opcode check). No header swap,
no other change.

SPK1 placement/content (fragment verbatim): `\_SB.SPK1`, HID
`TAS256X`, `_UID Zero`, `_SUB` alias PSUB, `_DEP {\_SB.GIO0,
\_SB.I2C1}`, `_CRS`: `I2cSerialBusV2 (0x004C, … 0x000186A0 =
100 kHz, "\\_SB.I2C1", …)` + `GpioInt(Level, ActiveLow, Exclusive,
"\\_SB.GIO0") {0x0059}` (TLMM89) + `GpioIo(Shared, PullDown,
"\\_SB.GIO0") {0x0008}` (TLMM8 reset, Shared). No AFT1, no second
address 0x004D. Duplicate check before merge: merged7 code (comments
blanked) contains no `SPK1` device and no `TAS256X` (only two comment
mentions at merged7:2516/2520 saying SPK1 has no TAS256X driver —
pre-existing audio-lane prose, untouched).

## Baseline vs merged8

| Check | merged7 (baseline) | merged8 |
|---|---|---|
| DSL sha / size | `315e300a…` / 155793 B, 3564 lines | `4109e684…` / 161791 B, 3679 lines |
| iasl | plain: **0 Errors, 0 Warnings, 97 Remarks**, rc 0 | plain: rc 255, **1 Error 6035** (`_HID suffix must be all hex digits`); **`iasl -vw 6035`: 0 Errors, 0 Warnings, 99 Remarks**, rc 0 (`logs/phase-merge8-iasl.log`, `-iasl-plain.log`) |
| DSDT.aml | 16173 B, sha `a27d8bb2…` | **16357 B** (+184 B), sha `76b4f20f…` |
| Validator (check-acpi.py v8, as-is) | exit 1, **72 pass / 1 fail / 46 warn** | exit 1, **71 pass / 2 fail / 46 warn** |
| Validator FAILs | `FAIL irq-complete extra-_SB.CAMP ACPI=[491] SPI=[459] …` (only) | CAMP 491 identical **+** `FAIL iasl 1 compile errors (… '6035' …)` (only new FAIL) |
| Duplicate paths | 0 among 648 objects | **0 among 655 objects** (validator PASS line; harness scan agrees) |
| SPK1 | absent (code) | exactly once, before IC10 |

6035 explanation (load-bearing): `TAS256X` is a 7-char HID with
non-hex suffix `X`; plain iasl raises Error 6035. Fragment recipe and
TASWIN-AUDIT prescribe `iasl -vw 6035` (stock Xiaomi DSDTs carry the
HID verbatim; INF binds `ACPI\TAS256X`). Validator `check-acpi.py:782`
runs plain `iasl -p …` with no `-vw 6035`, hence the single new FAIL.
This is a validator/tooling gap, not a DSL defect — but it is real:
any gate invoking plain iasl or the validator unmodified will trip on
6035. Harness encodes exactly this delta (merged8 FAIL kinds ==
`{CAMP491, iasl6035}`, zero others) rather than pretending zero-new.

## FD11 note (no FD build this lane)

`scripts/fd-build-windows10.sh` (FD10) resolves its DSDT as
`MERGED6_DSL="${MERGED7_DSDT:-${MERGED6_DSDT:-$ROOT/acpi/merged6/…}}"`
(line 70) and compiles with **plain** `iasl -p "$SCRATCH/DSDT"
"$MERGED6_DSL"` (line 188). FD11 script must be adapted later:
add highest-priority **`MERGED8_DSDT`** env override following the
same convention, e.g.

```
MERGED8_DSDT=$PWD/acpi/merged8/a71-merged8.dsl bash scripts/fd-build-windows11.sh
```

and change its iasl invocation to `iasl -vw 6035 -p …`, otherwise the
FD build fails at Error 6035 exactly as plain iasl does above.
(Fallback chain by convention: `MERGED8_DSDT` → `MERGED7_DSDT` →
`MERGED6_DSDT` → default merged6 path.)

## Harness / seed

- `scripts/test-merge8.py`: SPK1 once + HID/addr/IRQ/`_DEP` tokens;
  placement before IC10 after I2C1/GIO0; fragment verbatim;
  merged7→merged8 diff insert-only == blank + fragment (no CAMP
  change); dup scan 0/655; iasl `-vw 6035` recompile AML sha/size
  embedded match; plain-iasl 6035 confirmed; validator FAIL-kind sets
  merged7={`CAMP491`}, merged8={`CAMP491`,`iasl6035`}. **34 PASS / 0 FAIL.**
- Seed: duplicate `Device (SPK1)` block in tmp copy →
  harness dup scan detects `_SB.SPK1 lines 906+947` (assert would
  FAIL); standalone iasl on seed fails rc 255 with Error 6074
  (`Name already exists in scope (\_SB.SPK1)`)
  (`logs/phase-merge8-seed.log`).

## Files produced

- `acpi/merged8/a71-merged8.dsl`
- `MERGE8-REPORT.md` (this file)
- `scripts/test-merge8.py`
- `logs/phase-merge8-inventory.log`, `-baseline.log`, `-build.log`,
  `-diff.log`, `-iasl.log`, `-iasl-plain.log`,
  `-validator-merged7.log`, `-validator-merged8.log`,
  `-harness.log`, `-seed.log`

Scratch `tmp/phase-merge8/` deleted at end of lane; harness rerun
PASS post-cleanup (it recreates/removes only its own
`tmp/phase-merge8/harness` subdir; parent removed after rerun).
