# FUZZFIX20-AUDIT — fixes for FUZZ20 violations in scripts/check-acpi.py

VERDICT FUZZFIX20-FIXED
seed=20261232
check-acpi.py_sha256_start=24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433
check-acpi.py_sha256_end=c7033f547f950b272eccb1b36b7f212162e19aee07817ca74849b136bebd304f
logs=logs/phase-fuzzfix20-run.log logs/phase-fuzzfix20-rerun.log logs/phase-fuzzfix20-baselines.log logs/phase-fuzzfix20-unitcheck.log logs/phase-fuzzfix20-minimize.log logs/phase-fuzzfix20-minimize2.log

## Fixes (scripts/check-acpi.py only)

1. Hex-int traceback — `parse_int` (L64) now caps at 64-bit.
   Hex: significant digits (leading zeros stripped) >16 -> None, never
   materializes the huge int (hex int() skips the CPython 4300-digit limit
   that decimal hits). Decimal: >20 significant digits, or value
   >0xFFFFFFFFFFFFFFFF, -> None. All 20 existing callers already handle
   None (skip entry / emit `FAIL dsl-int`), verified by inspection.
   FUZZ1 decimal behavior unchanged: 4301-digit decimal still returns None
   and FAILs clean as `FAIL dsl-int ... oversize/invalid integer`.
2. Comment hang — `blank_comments` (L83) rewritten linear.
   `/* */` phase: str.find scan (unterminated blanks to EOF, newlines
   preserved) replacing the quadratic `re.sub(r"/\*.*?\*/")`.
   `//` phase: per-line find-scan for quote/`//` replacing the per-char
   Python loop. Semantics preserved (string-aware `//`, newlines kept);
   equivalence vs the old implementation asserted in unit check.
   5.2MB unterminated: >5s -> 0.012s (unit).
3. `_CLS` hang — `_match_brace` (L527, `_BRACE_RE` L524) now iterates a
   compiled `[{}]` regex (C-speed brace scan) instead of a Python per-char
   loop. Identical semantics (braces counted everywhere, first depth-0
   close returned); equivalence asserted on 2000 random strings x all offsets.
   x1000 unclosed in full file: timeout5 -> dt=0.98s rc1 clean.
4. Stub timeout contract — §1 iasl compile `timeout=2` (L859, was 4) and
   message `within 2s` (L862). Justification: legit merged9 compile 0.056s
   (~35x headroom at 2s); sleep-30 stub default-args total 5.62s -> 3.07s,
   inside the 5s harness. Other timeout sites untouched (aml disasm
   timeout=4, Moorea disasm timeout=10): no violation demonstrated there.
5. Defense-in-depth — top-level RecursionError catch in `__main__` (L1348):
   prints `FAIL recursion ...` + `SUMMARY pass=0 fail=1 warn=0` +
   `RESULT FAIL`, exit 1. No recursion exists in the checker today
   (all DSL scans iterative; 500/2000-deep probes clean pre-fix); the catch
   guarantees a future recursion can only FAIL clean, never traceback.

## Rerun (same seed, same specs)

logs/phase-fuzzfix20-rerun.log: launched=152 skipped_sacrificial=18 wall_loop=44.5s
rc_dist={'0': 31, '1': 121} kind_dist={'C': 10, 'A': 44, 'B': 90, 'CTRL': 6, 'EXTRA': 2}
violations_total=0
VERDICT violations=0 CLEAN
violations_total=4 pre-fix -> violations_total=0 post-fix.

Former violation cases post-fix: A01-irq538-hex5000-full rc1 dt=0.16
(SUMMARY pass=4 fail=2 warn=258, `FAIL dsl-int` path, no Traceback);
B-comment-unterm5mb rc1 dt=0.21; B-garbage-cls-unclosed1000-full rc1 dt=0.98;
stub-iasl-sleep30-default rc1 dt=3.07 (`FAIL iasl ... within 2s`,
SUMMARY pass=73 fail=1 warn=37).

Unit check (logs/phase-fuzzfix20-unitcheck.log): parse_int ok on 17 cases
(0xFFFFFFFFFFFFFFFF kept; 0x1+16F hex and 2^64 decimal rejected; zero-padded
huge hex collapses to its true small value); blank equivalence ok; brace
equivalence ok; UNIT-OK.

## Baselines preserved (logs/phase-fuzzfix20-baselines.log)

- FUZZ1 minimized 4371B: rc1 clean `FAIL dsl-int` (rerun case#151,
  SUMMARY pass=3 fail=3 warn=4, no Traceback).
- merged9.dsl default: rc0 SUMMARY pass=74 fail=0 warn=38 (6/6 controls +
  direct run). SUMMARY pass=74 fail=0 warn=38
- merged6/merged7/merged8.dsl default: rc0 SUMMARY pass=74 fail=0 warn=45
  each. SUMMARY pass=74 fail=0 warn=45
- Moorea explicit (acpi/moorea-fixed, parsed=7): rc0
  SUMMARY pass=88 fail=0 warn=39. SUMMARY pass=88 fail=0 warn=39
- C9 root-dsl parsed-0 guard: rc1 `FAIL moorea-parsed-0` (rerun case#019) —
  CHECKFIX1 guard unaffected by the fixes.

Note: scripts/test-checkfix1.py pins the pre-fix checker sha by design
(historical lane token); its live-baseline expectations (74/0/38, 88/0/39)
are re-verified directly above against the new sha.

## Scope notes

- Moorea `moorea_addrs` unbounded hex MMIO parse probed clean (rc0,
  parsed=7, linear hex formatting): no cap added, no violation.
- Negative/float/underscore/`+` tokens: lenient digit extraction, clean
  iasl FAIL rc1: no change (authority rejects; not a crash/hang).
- Scratch tmp/phase-fuzzfix20/ deleted after rerun; harness
  scripts/test-fuzzfix20.py live spots: oversize-int clean rc1 no Traceback,
  deep500 RESULT FAIL token, merged9.dsl rc0 74/0/38.
