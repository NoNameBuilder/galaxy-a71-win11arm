# VAL6035 audit — `iasl -vw 6035` checker patch

Host-only, no device ops, no git ops, live `scripts/check-acpi.py`
**not** edited. Deliverable checker change is a patch only:
`patches/check-acpi-6035fix.patch` (642 B, sha256 `b9bd89ce…`),
one line, adding `-vw 6035` to the sole iasl **compile** invocation.

Reason (MERGE8-REPORT.md): merged8 SPK1 carries `_HID "TAS256X"`
(`acpi/merged8/a71-merged8.dsl:908`, `Device (SPK1)` :906) — a
7-char HID whose suffix `X` is non-hex, so plain iasl raises
Error 6035 (`_HID suffix must be all hex digits`). The stock INF
binds `ACPI\TAS256X` verbatim, so the HID stays; the validator
must suppress exactly code 6035. With `-vw 6035` merged8 compiles
0 errors / 0 warnings (99 remarks remain WARN).

## Snapshot rule / stacking order (declared)

- At lane start `patches/check-acpi-campfix.patch` **was present**
  (4219 B, sha256 `6c72b44e…`), so per the snapshot rule this patch
  is based on a **campfix-patched tmp copy** of the checker, not on
  the live file.
- **Stacking order: campfix → 6035fix.** Integrator applies
  `patches/check-acpi-campfix.patch` first, then
  `patches/check-acpi-6035fix.patch`.
- No hunk overlap: campfix touches `default_stock_dts()` stock
  candidates, the `--stock-dts` help text, and 5e primary-window
  matching; the 6035 hunk touches only the iasl compile line.
  Verified: `patch -p1` for the 6035 patch succeeds rc0 on the
  campfix base (exact context, result byte-identical to the tested
  stacked copy, sha256 `1a70f677…`, 58891 B) **and** on the plain
  live checker (one hunk, offset −5 lines, rc0) — so reverse order
  also applies cleanly if ever needed, but campfix→6035 is the
  declared order.
- Inputs at lane start: live checker sha256 `2c2c46a1…` (57552 B);
  merged6 `428b5937…`, merged7 `315e300a…`, merged8 `4109e684…`.

## Invocation sites (complete `iasl` audit of the checker)

`grep iasl scripts/check-acpi.py` — exactly two `subprocess`
invocations of the iasl binary exist:

| Site (live line) | Campfix-base line | Call | `-vw 6035`? |
|---|---|---|---|
| `scripts/check-acpi.py:648` (`moorea_tables`) | 648 | `iasl -d -p <td>/ <aml>` — **decompile** AML→DSL, compiles nothing | No (deliberate: 6035 is a compile-stage `_HID` check, never raised by decompilation; flag would be dead) |
| `scripts/check-acpi.py:782` (check 1) | 787 | `iasl -p <td>/DSDT <dsl>` — the compile gate; warnings/errors hard FAIL (:794-802) | **Yes — the only change** |

No other warning flags existed to preserve: the compile call had
no `-vw`/`-we`/`-ve` flags at all; the patch adds `-vw 6035`
only, no blanket `-vw`, nothing else changed in the file.

## Before/after verdicts (fresh runs, cwd = project root)

Summary = `pass/fail/warn` from the checker `SUMMARY` line.
Output sha = first 16 hex of sha256 of full stdout+stderr
(the checker emits no timing lines, so byte-identical = identical).

| DSL | live (as-is) | live + 6035 only (isolated effect) | campfix only | **campfix + 6035 (stacked, delivered)** |
|---|---|---|---|---|
| merged6 | rc1, 72/1/46, CAMP491 only (`6a709504c8cb0b0f`) | rc1, 72/1/46, CAMP491 only — **output byte-identical to live** | rc0, 74/0/45, no FAIL (`e4e7029bb7e3adf9`) | rc0, 74/0/45, no FAIL — **byte-identical to campfix-only** |
| merged7 | rc1, 72/1/46, CAMP491 only (`36c9b62c07a8337e`) | rc1, 72/1/46, CAMP491 only — **byte-identical to live** | rc0, 74/0/45, no FAIL (`6dc537c34e7a6bbc`) | rc0, 74/0/45, no FAIL — **byte-identical to campfix-only** |
| merged8 | rc1, 71/2/46, CAMP491 + `FAIL iasl … '6035' …` (`3b1ec1d91bfc4262`) | rc1, **72/1/46, CAMP491 only** (`0e3456e4543864c0`) | rc1, 73/1/45, iasl 6035 only (`fbdd780433c8c14d`) | rc0, **74/0/45, no FAIL** (`095923e1735e54d1`) |

Reading of the table:

- **Isolated 6035 effect** (live → live+6035): merged8 loses
  exactly the `FAIL iasl 6035` and gains `PASS iasl 0 errors
  0 warnings`; FAILs = CAMP491 only, 72/1/46 — exactly the lane
  expectation. merged6/merged7 output is byte-identical (no 6035
  raised there), so the patch is inert where the code is absent.
- **Delivered stacked checker** (campfix→6035): merged8 is
  74/0/45 rc0, because campfix independently clears the CAMP491
  FAIL (stock CPAS SPI459 → ACPI 491 now in the expected set).
  merged6/7 stacked output is byte-identical to campfix-only —
  the 6035 flag changes nothing on DSLs without a non-hex HID.

## Narrowness proof (negative control)

Seed: tmp copy of merged8 with the whole `Device (SPK1)` block
(lines 906–944) duplicated immediately after itself
(3718 lines). Results:

- Stacked checker on seed: **rc1, 72/8/45 RESULT FAIL**;
  `FAIL iasl 20 compile errors (codes [… '6074' …])` — code 6074
  (`Name already exists in scope (\_SB.SPK1)`) present, code
  `6035` absent from the FAIL codes. I.e. `-vw 6035` suppressed
  only 6035; the duplicate-name error still hard-fails.
- Also `FAIL duplicate _SB.SPK1 defined at lines 906 and 945`
  (+6 child duplicates) from the checker's own dup scan.
- Direct `iasl -vw 6035` on the seed: rc255, `Error 6074 …
  Name already exists in scope (\_SB.SPK1)` confirmed.

## Harness / logs

- `scripts/test-val6035.py` (stdlib): rebuilds patched copies
  from the live checker (read-only) + campfix patch (skipped if
  already integrated) + 6035 patch in `tmp/phase-val6035/harness`,
  byte-compare rebuild, live-vs-patched merged8, merged7/6
  identity checks, duplicate-SPK1 seed, scratch cleanup.
  **25 PASS / 0 FAIL**, rerun PASS post-cleanup
  (`logs/phase-val6035-harness.log`).
- Logs: `logs/phase-val6035-{live,live6035,campfix,stacked}-
  {merged6,merged7,merged8}.log`, `-matrix.log`, `-seed.log`,
  `-iasl-seed.log`, `-applytest.log`, `-harness.log`.
- Scratch `tmp/phase-val6035/` deleted at lane end (verified
  absent); harness recreates/removes only its own subdir and
  the empty parent on rerun.
