# FUZZ20-AUDIT — PYTHON-ONLY fuzz of scripts/check-acpi.py DSL path

seed=20261232
check-acpi.py_sha256=24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433
seed_corpus=acpi/merged9/a71-merged9.dsl size=161533 sha256=c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b
secondary_corpus=acpi/merged8/a71-merged8.dsl size=161791 sha256=4109e684e25d4f231651739b20a1c625d8bd8737fc03b4eb548eb0c7f4aba4d4
logs=logs/phase-fuzzfix20-run.log logs/phase-fuzzfix20-minimize.log logs/phase-fuzzfix20-minimize2.log logs/phase-fuzzfix20-probe-hexirq5000.log logs/phase-fuzzfix20-probe-stub-default.log

## Method

- Deterministic generation, seed 20261232, all mutants built upfront from scratch
  copies of merged9.dsl (full, first-600-lines, first-300-lines prefixes).
- Planned 170: 144 core mutants (A=44 numeric, B=90 structural, C=10 Moorea
  explicit) + 6 controls (default-args merged9, every 25th core position)
  + 2 extras (FUZZ1 minimized 4371B, stub-iasl sleep-30 default-args)
  + 18 sacrificial tail (skipped when loop wall passed the 44s guard).
- Launched: launched=152 skipped_sacrificial=18 (tail skipped, wall guard).
- Invocation: `nice -n 10 python3 -S scripts/check-acpi.py <scratch case.dsl>`;
  mutants use a minimal scratch DTS (`--dts min.dts --stock-dts off`, FUZZ9
  precedent) to fit the wall cap; controls/C1/stub-extra use default args.
- Oracle per case: timeout 5s (process-group kill), rc in {0,1}, no
  `Traceback` in combined output; controls must be rc0 with
  `SUMMARY pass=74 fail=0 warn=38`; FUZZ1 extra must be rc1 with `FAIL dsl-int`.
- A66 numeric lies: IRQ/Memory32Fixed/Buffer/_HRV contexts crossed with
  10^30, 4000/4300/4301/5000-digit decimals, 17/20/5000-digit hex,
  0xFFFFFFFFFFFFFFFF, negatives, floats, `1_000`, leading `+`, zero-padding.
- B structural: 20 truncations, duplicate Device blocks (same _ADR),
  unbalanced braces, Scope of nonexistent paths, garbage tokens, NUL/binary,
  BOM, CRLF/CR-only, 5MB valid + unterminated block comments, 5MB line
  comments, 500-deep Scope/Device nesting, 2000-deep Device nesting,
  1MB single line/token, empty `()` comparisons, unclosed `_CLS` Packages,
  byte-flip sweeps.
- C Moorea explicit mode: dirs mixing valid + mutated tables (one bad table
  among 7), both Decompiled/.dsl and .aml forms; parsed-count semantics and
  the CHECKFIX1 parsed-0 guard exercised directly.

## Pre-fix result

rc_dist={'0': 31, '1': 118, 'None': 3} kind_dist={'C': 10, 'A': 44, 'B': 90, 'CTRL': 6, 'EXTRA': 2}
violations_total=4
VERDICT VIOLATIONS-FOUND

| case | name | pre-fix result |
|---|---|---|
| #067 | A01-irq538-hex5000-full | rc1 dt=0.29 tb=1 VIOLATION:traceback — `ValueError: Exceeds the limit (4300 digits) for integer string conversion` |
| #074 | B-comment-unterm5mb | rc=None dt=5.03 VIOLATION:HANG timeout5 (5.2MB unterminated repeated `/*`) |
| #139 | B-garbage-cls-unclosed1000-full | rc=None dt=5.01 VIOLATION:HANG timeout5 (1000 unclosed `_CLS` Packages in full file) |
| #152 | stub-iasl-sleep30-default | rc=None dt=5.03 VIOLATION:HANG timeout5 (sleep-30 iasl stub, default args; clean 4s internal timeout + ~1.6s other work exceeds 5s harness) |

All 6 controls rc0 `SUMMARY pass=74 fail=0 warn=38` pre-fix. FUZZ1 minimized
extra clean rc1 `FAIL dsl-int` pre-fix (no decimal-oversize regression).

## Minimized repros (logs/phase-fuzzfix20-minimize.log, minimize2.log)

1. Hex-int traceback: hex-threshold — smallest hex length whose value exceeds
   4300 decimal digits is n=3572 (n=3571 gives exactly 4300 digits).
   Checker-level: Fx100 in first-600-lines IRQ -> rc1 clean, no traceback;
   Fx4000 -> rc1 with Traceback + ValueError. Root cause: `parse_int` guarded
   decimal >4300 digits (returns None) but hex int() is exempt from the
   CPython limit; later decimal formatting of the huge int (f-string at the
   IRQ emit site) raises ValueError.
2. Comment hang: `blank_comments` unit scaling on unterminated
   `("/*" + "x"*999) * N`: x100 dt=0.07s, x500 dt=1.13s, x1000 dt=4.13s —
   quadratic (regex `/*.*?*/` rescans to EOF per `/*`). Checker calls it
   twice, so x1000 alone busts a 5s harness; fuzz case x5200 timed out.
3. `_CLS` hang: full merged9 with N unclosed `Name (_CLS, Package (0x03) { 1, 2, 3`
   lines after `Scope (\_SB)`: x100 dt=0.71s, x300 dt=1.70s, x1000 timeout5.
   `_match_brace` Python per-char loop rescans the ~150KB suffix per match
   (quadratic). Unit-level on the inserts alone stays fast (x600 dt=0.28s),
   proving the suffix rescan is the cost.
4. Stub timeout: merged9.dsl default args with sleep-30 `iasl` first on PATH:
   total 5.62s pre-fix (4s internal §1 compile timeout fires cleanly, but
   remaining default-DTS work pushes total past the 5s harness kill).
   Legit `iasl -vw 6035` compile of merged9 takes 0.056s, so the 4s budget
   carries ~70x headroom over legit need.

## Non-violations of note (clean rc1/rc0, no Traceback)

- Deep nesting: 500-deep Scope standalone/full, 500-deep Device in full,
  2000-deep Device in prefix — all fast rc1 (dt<=0.41s), no RecursionError.
  Checker DSL scans are iterative; no recursion path found.
- Decimal oversize: 4301/5000-digit decimal IRQ -> clean rc1 `FAIL dsl-int`
  (pre-existing guard). FUZZ1 minimized 4371B stays clean.
- Hex Memory32Fixed 5000 digits, Buffer(0xFFFFFFFFFFFFFFFF), _HRV huge:
  clean rc1 via iasl gate / dsl-int paths, no traceback (only the Interrupt
  numeric formatting path crashed, via decimal str() of the value).
- Negatives/floats/underscores/leading `+`: tokens are leniently
  digit-extracted by the regexes (`-5`->5, `1_000`->1/0) but the iasl gate
  FAILs rc1 clean — wrong values, never a crash. Noted, not fixed (out of
  crash/hang oracle scope; iasl is the authority and it rejects them).
- Moorea huge MMIO hex (20000 F digits per half, Decompiled IORT): rc0,
  parsed=7, huge addr reported as unmatched WARN — hex formatting path is
  exempt from the decimal limit and linear. No cap added (no violation).
- Valid 5MB block/line comments fast (dt=0.78s/0.35s class); 1MB single-line
  squash and 1MB token clean rc1; truncations at all 20 lengths clean;
  duplicate Devices, missing Scopes, NUL/high-byte/control insertions,
  BOM/CRLF/CR-only clean rc0/rc1 per iasl verdict.
- C semantics: one bad table among 7 never crashes and never blocks the
  others — Decompiled garbage/truncated/empty/checksum tables still parse
  the remaining 7 (rc0); .aml garbage/zero tables drop to parsed=6 (rc0,
  table skipped cleanly); root-level .dsl-only dir parses 0 and FAILs
  `FAIL moorea-parsed-0` rc1 — CHECKFIX1 guard intact, parsed-0 unaffected
  by a bad sibling.

## Verdict

VERDICT FUZZ20-VIOLATIONS-FOUND — 4 violation cases, 4 classes (hex-int
traceback, blank_comments quadratic, _CLS/_match_brace quadratic, §1 stub
timeout contract). Fixes in FUZZFIX20-AUDIT.md.
