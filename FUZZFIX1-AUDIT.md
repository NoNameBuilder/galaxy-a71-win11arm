# FUZZFIX1-AUDIT — fix for FUZZ1 check-acpi.py int() crash

Caps compliance: Python stdlib only, `nice -n 10`, ≤60s/run. No QEMU, Wine,
unicorn, AFL, syzkaller, emulator, or project build/compile. Fuzzer/repro
runs strip `PATH` to an empty scratch bin so the checker's own iasl gate
fails closed (`iasl not found`); merged-DSDT regression uses the plain
prior-harness invocation (checker runs its own iasl gate, as in
`scripts/test-checkint.py`). Scratch only `tmp/phase-fuzzfix1/`, removed
post-run (harness asserts absent). Fix target only:
`scripts/check-acpi.py`.

## Repro (pre-fix, verbatim)

Minimized case rebuilt from the FUZZ1 hex in `FUZZ1-AUDIT.md`
(`MINIMIZED_HEX acpi#40`, `minimized_bytes=4371` = `Interrupt (...) { ` +
4301×`9` + ` }` + trailing fragment), written to scratch `case-min.dsl`,
run exactly as FUZZ1:

```
nice -n 10 env PATH=$PWD/tmp/phase-fuzzfix1/emptybin /usr/bin/python3 scripts/check-acpi.py tmp/phase-fuzzfix1/case-min.dsl --dts tmp/phase-fuzzfix1/min.dts --stock-dts off --patch patches/moorea-a71-subsys.patch
rc=1
```

stderr tail verbatim (`logs/phase-fuzzfix1-repro.log`):

```
Traceback (most recent call last):
  File "/home/signalss/galaxy-a71-win11arm/scripts/check-acpi.py", line 1260, in <module>
    sys.exit(main())
             ~~~~^^
  File "/home/signalss/galaxy-a71-win11arm/scripts/check-acpi.py", line 825, in main
    irqs.append((int(tok, 0), dev_at(ctx, m.start()), line_of(clean, m.start())))
                 ~~~^^^^^^^^
ValueError: Exceeds the limit (4300 digits) for integer string conversion: value has 4301 digits; use sys.set_int_max_str_digits() to increase the limit
```

FUZZ1 baseline for reference: `pit_cases=120 acpi_cases=110 total_cases=230`,
`violations_pit=0 violations_acpi=5 violations_total=5`, all 5 same root
cause at `scripts/check-acpi.py:825`.

## Root cause

`int(tok, 0)` at pre-fix `scripts/check-acpi.py:825` on a 4301-digit
decimal `Interrupt()` number raises `ValueError` (CPython ≥3.11 default
4300-digit int-string limit). Uncaught, it aborts the checker with a
traceback instead of a clean checker FAIL. Same unchecked pattern at
pre-fix lines 821 (`Memory32Fixed`), 444 (`dsl_descriptors`), 919
(`dev_bases`), plus DTS-side `int()` at 131/163 and inside `parse_int`
(63–69); `pit-parse.py` already guarded its `int()` (FUZZ1 note).

## Fix (exact lines changed, pre-fix numbering)

`scripts/check-acpi.py`, +30/−10, 6 hunks:

1. `parse_int` (63–69): wrap both `int()` returns in `try/except ValueError`
   → return `None`. Oversize decimal is now invalid-token, not crash.
   Existing `parse_int` callers already skip/`None`-handle such tokens.
2. Pre-fix 821 `Memory32Fixed` scan: `b,s = parse_int(...)`; if either
   `None`, `emit("FAIL", "dsl-int", ...)` + skip entry.
3. Pre-fix 825 `Interrupt()` scan: `v = parse_int(tok)`; if `None`,
   `emit("FAIL", "dsl-int", f"... Interrupt() oversize/invalid integer ({len(tok)} digits) skipped")`
   + skip token.
4. Pre-fix 444 `dsl_descriptors`: `v = parse_int(tok)`; `None` → skip
   descriptor (FAIL already emitted by the main irq scan above).
5. Pre-fix 919 `dev_bases`: `v = parse_int(...)`; `None` → skip append
   (FAIL already emitted in the mem32 scan).
6. Pre-fix 131/163 DTS `GIC_SPI`/`<&pdc>` numbers: `parse_int`, skip on
   `None` (same class, legit inputs unchanged).

Legitimate inputs: identical values and output (hex via `int(tok,16)`,
decimal ≤4300 digits unaffected). Oversize input now counts one checker
`FAIL dsl-int`, token skipped, checker completes, rc=1, no traceback.

## Verification

| Check | Invocation | Result |
|---|---|---|
| Minimized case post-fix | FUZZ1 invocation above (empty PATH) | rc=1 clean, `FAIL dsl-int ? line1 Interrupt() oversize/invalid integer (4301 digits) skipped`, `SUMMARY pass=3 fail=3 warn=4`, no `Traceback`/`ValueError` (`logs/phase-fuzzfix1-fix-verify.log`) |
| FUZZ rerun | reconstructed FUZZ1 acpi mutator (original mutator code not retained; same seed file `acpi/extra-audio.dsl`, same 7 kinds, RNG seed 20261212, 2s/case, empty PATH) | `acpi_cases=110 tracebacks_or_badrc=0`, 16.9s ≤45s, `VERDICT CLEAN` (`logs/phase-fuzzfix1-fuzzrerun.log`) |
| merged6 regression | `nice -n 10 python3 scripts/check-acpi.py acpi/merged6/a71-merged6.dsl` (cwd=root, as `scripts/test-checkint.py:32-35`) | merged6 rc=0, `SUMMARY pass=74 fail=0 warn=45`, `RESULT PASS` |
| merged7 regression | same, `acpi/merged7/a71-merged7.dsl` | merged7 rc=0, `SUMMARY pass=74 fail=0 warn=45`, `RESULT PASS` |
| merged8 regression | same, `acpi/merged8/a71-merged8.dsl` | merged8 rc=0, `SUMMARY pass=74 fail=0 warn=45`, `RESULT PASS` |

## New checker sha256

check-acpi.py_sha256=6d9324b99e205fc409ffd11a3069036d73afcfbfae326755e674e4143f57c057

Pre-fix sha256 was `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`.
Push-lane pin to update.

## Limits

Hex tokens exempt from the decimal digit limit in CPython (`int(x,16)`);
oversize hex still parses (pre-existing behavior, unchanged). Oversize
token is skipped after a FAIL line rather than aborting remaining checks.
Rerun mutator is a reconstruction (original FUZZ1 mutator script was not
retained); minimized-case live check in the harness is exact.

VERDICT FIXED

## Deliverables

`FUZZFIX1-AUDIT.md` (this file), `scripts/test-fuzzfix1.py`,
`logs/phase-fuzzfix1-*.log`, fixed `scripts/check-acpi.py`.
