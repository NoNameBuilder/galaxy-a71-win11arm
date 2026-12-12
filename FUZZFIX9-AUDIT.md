# FUZZFIX9-AUDIT — fixes for FUZZ9 violations in check-acpi.py

VERDICT FUZZFIX9-OK
check-acpi.py_sha256=84da746233aa66fc75d04f85edb9ff8c9c8b16ab21f37eb65079c9ded3de0a82
supersedes check-acpi.py_sha256=b66dba1d50bfdf9751d57c2bb1ba4b5c1b570757e61108947c1a28589796744f
seed 20261220 rerun violations_total=0 (logs/phase-fuzz9-rerun.log)

## Fixes (scripts/check-acpi.py)

1. `.aml` disassembly hang + decode traceback (FUZZ9 HANG-1/HANG-2/HANG-3/TRACEBACK-1), lines 744–748:
   - `iasl -d` timeout 60 → 4s (≤10s required; < 5s harness oracle; legit disasm ~0.01s).
   - Added `errors="replace"` to `subprocess.run(..., text=True)` — non-UTF-8 iasl output no longer raises UnicodeDecodeError inside communicate().
   - Existing `except (OSError, subprocess.TimeoutExpired)` already emitted clean `FAIL aml iasl -d failed to run on ...` rc1; now reachable for hangs too.
2. §1 iasl compile unguarded hang/traceback surface (same class, lines 825–831):
   - timeout 300 → 4s (legit compile ~0.07s), wrapped in `try/except (OSError, subprocess.TimeoutExpired)` → clean `FAIL iasl iasl compile failed to run within 4s on ...`; parse/emit block indented under `else:` (unchanged logic). Also `errors="replace"`.
3. Moorea tables disassembly (lines 659–663), defense in depth:
   - timeout 120 → 10s, `errors="replace"`, `try/except (OSError, subprocess.TimeoutExpired): continue` (was unguarded; not in default fuzz path — moorea dir absent → WARN skip — but same hang class).

No other edits. rc contract unchanged (`return 1 if bad else 0`); clean FAIL paths return rc1, no Traceback surface added.

## Rerun (same seed 20261220, same runner generation)

- Log: `logs/phase-fuzz9-rerun.log`; checker_sha256=84da746233aa66fc75d04f85edb9ff8c9c8b16ab21f37eb65079c9ded3de0a82
- mutations=127 controls=6 path_cases=11 planned_total=144; launched=104 skipped_tail=40 wall_loop=51.3s
  (post-fix 4s timeouts on former hangs consume wall, so more sacrificial fast-tail cases skipped; PATH batch + all full-pipeline cases launched both runs; every former violation case except two tail-skipped ones relaunched in-run — the two skipped verified individually below.)
- rc_dist={'1': 80, '0': 24}; violations_total=0; VERDICT violations=0. NO HANG/TRACEBACK/RC/CONTROL/TEMP-LEAK.
- Former hangs relaunched clean rc1 dt≈4.1s `FAIL aml iasl -d failed to run ...`: #025 length=0 (dt=4.35), #046 trunc@12000 lenfield=12000 (dt=4.09), #084 append700B (dt=4.11). Former tracebacks clean: #054 length=36 rc1 SUMMARY, #055 length=1 rc1 SUMMARY, #056 length=35 rc1 dt=4.11 FAIL.
- Tail-skipped former violations verified individually post-fix (logs/phase-fuzz9-regression.log): #103 length=512 rc1 clean 4s FAIL; #115 length=37 rc1 clean disassembled 1105B, no Traceback.
- Stub-hang post-fix: case#134 (stub `exec /usr/bin/sleep 30`) rc1 dt=4.08 `FAIL aml iasl -d failed to run on ...` (pre-fix demo killed at 6s rc124).
- 10 no-iasl PATH cases unchanged clean rc1 `FAIL aml iasl not found on PATH; cannot disassemble .aml input (install acpica-tools)`.
- Controls #20/#40/#60/#80/#100/#120 all rc0 `SUMMARY pass=74 fail=0 warn=38` post-fix.

## Regression (logs/phase-fuzz9-regression.log)

- merged6.dsl rc0 `SUMMARY pass=74 fail=0 warn=45`; merged7.dsl rc0 warn=45; merged8.dsl rc0 warn=45 (unchanged).
- merged9.dsl rc0 `SUMMARY pass=74 fail=0 warn=38`; merged9.aml rc0 `SUMMARY pass=74 fail=0 warn=38` (unchanged).
- FUZZ1 minimized (4371B, acpi#40) clean rc1 `FAIL dsl-int ? line1 Interrupt() oversize/invalid integer (4301 digits) skipped` (unchanged).

## Tokens

- merged9.aml seed sha256=801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc
- iasl: ASL+ Optimizing Compiler/Disassembler version 20251212
- Harness: scripts/test-fuzz9.py (live control rc0 + garbage/length-36/stub clean rc1 no Traceback + counts token; --seed flip FAIL rc1; post-cleanup PASS).
