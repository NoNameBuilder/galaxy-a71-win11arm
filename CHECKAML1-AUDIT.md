# CHECKAML1-AUDIT — compiled-AML input for `scripts/check-acpi.py`

Caps: LIGHT only, no emulation/QEMU, no EDK2 build. Python stdlib only,
`nice -n 10`, iasl ≤60s/run (disassembly timeout=60). Scratch only
`tmp/phase-checkaml1/`, removed and verified absent (§5). Deliverables only:
this audit, `scripts/test-checkaml1.py`, `logs/phase-checkaml1-*.log`,
modified `scripts/check-acpi.py`.

**VERDICT AML-INPUT-OK** — `.aml` input now validates the exact compiled
bytes shipped in the FD: checker disassembles with `iasl -d` and runs the
unchanged DSL pipeline; merged9 `.aml` rc0 with counts identical to `.dsl`.

check-acpi.py_sha256=b66dba1d50bfdf9751d57c2bb1ba4b5c1b570757e61108947c1a28589796744f
check-acpi.py_old_sha256=6d9324b99e205fc409ffd11a3069036d73afcfbfae326755e674e4143f57c057
(old pin superseded — push lanes update to the new sha above.)

## 1. Design (minimal, no forked logic)

Positional arg keeps its existing name/help convention (`dsl`, now
"DSL or AML path"); detection is by `.aml` suffix (case-insensitive) on the
resolved input path, before any text read:

1. `shutil.which("iasl")` absent → clean `FAIL aml iasl not found on PATH;
   cannot disassemble .aml input (install acpica-tools)`, exit 1, no
   Traceback (same fail-closed style as the existing iasl gate).
2. Otherwise `iasl -d -p <mkdtemp>/out <input>` (timeout 60s) into a
   `tempfile.mkdtemp(prefix="check-acpi-aml-")` dir, removed via
   `atexit.register(shutil.rmtree, ..., ignore_errors=True)` on every exit
   path (normal, early FAIL, exception). `OSError`/`TimeoutExpired` →
   clean `FAIL aml ...` rc1.
3. `iasl -d` rc≠0 or missing `out.dsl` → clean
   `FAIL aml iasl -d could not disassemble AML input rc=<n>: <last line>`, rc1.
4. On success the disassembly text becomes `dsl_text` and the disassembled
   file becomes `compile_path` for the existing §1 iasl-compile gate; every
   downstream check (duplicates, Memory32Fixed, Interrupts, _CLS, IRQ
   completeness, PSUB, Moorea) runs on that text **unchanged**. The `.dsl`
   branch is byte-identical: same read, same `INFO input dsl=` line, same
   stdout (merged8 full-log diff vs pre-change baseline: identical).

Note: `-p <td>/out` (not `<td>/`) is load-bearing — a trailing-slash prefix
makes iasl write a hidden `<td>/.dsl`. The pre-existing Moorea helper
(`moorea_tables`, untouched, out of scope) uses the trailing-slash form.

Lines changed: **+30/−4, 4 hunks** (`git diff --stat scripts/check-acpi.py`):
(a) `import atexit`; (b) argparse help text; (c) input block lines ~728–756
(AML branch above, else-branch = old two lines verbatim);
(d) §1 compile target `str(dsl_path)` → `str(compile_path)`.

## 2. Inputs on disk (presence stated)

| Path | Present | Size | sha256 |
|---|---|---|---|
| `acpi/merged9/a71-merged9.aml` | yes | 16327 | `801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc` |
| `acpi/merged9/a71-merged9.dsl` | yes | 161533 | `c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b` |
| `acpi/merged6/a71-merged6.dsl` | yes | — | `428b5937c2ab305560e42d3512bdaffc411da2c9237eb7b1d0cfca12c3b142f8` |
| `acpi/merged7/a71-merged7.dsl` | yes | — | `315e300a32274bef2fd99cb8179890c2b3933fb4822915fd4f827ea54e514f8c` |
| `acpi/merged8/a71-merged8.dsl` | yes | — | `4109e684e25d4f231651739b20a1c625d8bd8737fc03b4eb548eb0c7f4aba4d4` |
| `acpi/merged6|7|8/*.aml` | **no** (only `.dsl` in those dirs) | — | — |

iasl present: `/usr/bin/iasl` —
`ASL+ Optimizing Compiler/Disassembler version 20251212`.

## 3. Test table (live, `nice -n 10 python3 scripts/check-acpi.py <in>`)

| Case | Input | rc | Counts | Log |
|---|---|---|---|---|
| baseline merged9 `.aml` (pre-fix checker) | `acpi/merged9/a71-merged9.aml` | 1 | `SUMMARY pass=4 fail=4 warn=2` | `logs/phase-checkaml1-baseline-merged9aml.log` |
| merged6 `.dsl` regression | `acpi/merged6/a71-merged6.dsl` | 0 | `SUMMARY pass=74 fail=0 warn=45` | `logs/phase-checkaml1-merged6.log` |
| merged7 `.dsl` regression | `acpi/merged7/a71-merged7.dsl` | 0 | `SUMMARY pass=74 fail=0 warn=45` | `logs/phase-checkaml1-merged7.log` |
| merged8 `.dsl` regression | `acpi/merged8/a71-merged8.dsl` | 0 | `SUMMARY pass=74 fail=0 warn=45` (stdout identical to pre-change baseline) | `logs/phase-checkaml1-merged8.log` |
| merged9 `.dsl` | `acpi/merged9/a71-merged9.dsl` | 0 | `SUMMARY pass=74 fail=0 warn=38` | `logs/phase-checkaml1-merged9.log` |
| **merged9 `.aml`** | `acpi/merged9/a71-merged9.aml` | **0** | **`SUMMARY pass=74 fail=0 warn=38`** | `logs/phase-checkaml1-merged9aml.log` |
| FUZZ1 minimized regression | rebuilt from `MINIMIZED_HEX acpi#40` (4371B, 4301-digit Interrupt), FUZZFIX1 invocation (empty PATH, min.dts) | 1 clean | `FAIL dsl-int ? line1 Interrupt() oversize/invalid integer (4301 digits) skipped`, `SUMMARY pass=3 fail=3 warn=4`, no Traceback | `logs/phase-checkaml1-fuzz1.log` |
| garbage `.aml` | 19B junk bytes `*.aml` | 1 clean | `FAIL aml iasl -d could not disassemble AML input rc=255: Binary file does not contain a valid standard ACPI table`, no Traceback, temp dir gone | `logs/phase-checkaml1-garbage-aml.log` |
| truncated `.aml` | first 512B of merged9 `.aml` | 1 clean | same `FAIL aml ... rc=255` clean rc1, no Traceback | `logs/phase-checkaml1-trunc-aml.log` |
| iasl-absent `.aml` | merged9 `.aml` with `PATH=<scratch>/emptybin` (simulated, `/usr/bin/python3` absolute) | 1 clean | `FAIL aml iasl not found on PATH; cannot disassemble .aml input (install acpica-tools)`, no Traceback | `logs/phase-checkaml1-noiasl-aml.log` |

Actual all-three `.dsl` regression counts: merged6/7/8 each
`SUMMARY pass=74 fail=0 warn=45` rc0 — unchanged from pre-change baselines
(history cited merged8 74/0/45; merged6/7 verified live at the same counts).

Merged9 `.aml` vs `.dsl` delta: **counts identical (74/0/38), fail=0, warn
delta 0**. Only cosmetic diffs (full-log diff):
disassembly expands descriptors to multi-line form (169508B vs 161533B
source), so `line<N>` numbers differ; `_CLS` detail renders constants as
iasl emits them (`{One, ...}` vs `{0x01, ...}`, still Package-of-3-ints
PASS); one iasl remark caret has different column padding. No check
changes status.

Checker temp dirs (`/tmp/check-acpi-aml-*`): verified absent after every
`.aml` run above (atexit cleanup).

## 4. Harness / seed

`scripts/test-checkaml1.py` (stdlib): validates this audit's tokens +
live checker sha `b66dba1d…44f`; live runs merged9 `.dsl` rc0
`SUMMARY pass=74 fail=0 warn=38` + merged9 `.aml` rc0 same counts (or
`SKIP aml-absent` token if the `.aml` is not on disk) + FUZZ1 minimized
clean rc1 (`FAIL dsl-int`, no Traceback) + garbage `.aml` clean rc1 +
iasl-absent (empty-PATH env) clean rc1; scratch self-cleaned and asserted
absent.
- Normal: PASS rc0 (`logs/phase-checkaml1-harness.log`).
- Seed `--seed`: flips the `check-acpi.py_sha256=` token to zeros in a tmp
  copy under `tmp/phase-checkaml1/` → FAIL rc1 (`logs/phase-checkaml1-seed.log`).
- Post-cleanup rerun PASS (`logs/phase-checkaml1-harness-postclean.log`),
  seed FAIL again post-cleanup (`logs/phase-checkaml1-seed-postclean.log`),
  scratch removal verified absent (`logs/phase-checkaml1-cleanup-final.log`).

## 5. Cleanup / incident note

Scratch `tmp/phase-checkaml1/` removed, verified absent (§4 log).
Incident during development (no lasting effect): a manual probe
`iasl -d acpi/merged9/a71-merged9.aml` without `-p` overwrote
`acpi/merged9/a71-merged9.dsl` with disassembly; immediately restored from
untouched `acpi/merged8/a71-merged8.dsl` + `patches/merged8-fixes.patch`
(MERGED9 §1 method) and verified sha256
`c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b` — exact
original. Merged9 `.aml` untouched throughout (`801873ca…a23dc`). No EDK2
build, no emulation.
