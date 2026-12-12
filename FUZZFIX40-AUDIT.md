# FUZZFIX40-AUDIT — minimal fixes + rerun for FUZZ40 findings

Lane FUZZFIX40 fix phase (same lane as `FUZZ40-AUDIT.md` — read that
first for the agreement matrix, classes A/B/C, and both bug classes).
Only `scripts/capture-pit.sh` changed. `scripts/pit-parse.py` untouched
(sha below identical start/end); no parser-side violation was found, so
no spec-only parser item is raised.

## Shas (start/end)

```text
capture-pit.sh start 9a3c57d92fee12897b2ebc256ec9156daeaa15feac136cafae7f67f5eacae376
capture-pit.sh end   51c38c40f1e14975dfb9a32edf28d6ae9301260afbedbd81ab0236315d8a0270
pit-parse.py   start/end b09d0adbac8338c331a41252283bfa41dc00b10e8fb355cbe99ba7489183a930
```

## Fixes (minimal, in `scripts/capture-pit.sh`)

1. **Int64 overflow in BOOT_bytes + gate (FUZZ40 A-diverge ×3,
   A-bytes-mismatch ×9).** Bash `$((PARSED_INT * 4096))` and
   `[ BOOT_BYTES -ge IMG_SIZE ]` wrap for parser-legal ≤20-digit counts
   (u64max → `-4096` → false rc3 TOO-SMALL; wrapped-positive values
   printed false bytes on PIT-GO). Fix at
   `scripts/capture-pit.sh:202-207`: exact product via python3 big int
   (`int(os.environ["CAP_N"]) * 4096`, stderr suppressed, digit-shape
   revalidated fail-closed rc2). Fix at `scripts/capture-pit.sh:219`:
   size-gate compare via python3 exact ints (`CAP_BB`/`CAP_IS`), so a
   >int64 `BOOT_bytes` compares correctly instead of wrapping.
2. **NUL-byte bash warning dump (FUZZ40 bash-dump ×2).**
   `PIT_OUT="$(python3 pit-parse.py ...)"` captured the verbatim BOOT
   line; a NUL in it made bash print `warning: command substitution:
   ignored null byte in input` (`line 181`) to stderr. Fix at
   `scripts/capture-pit.sh:130,143,181-198`: parser output goes to a
   `mktemp` file in OUT_DIR (`PIT_TMP`, fallback `.pit-parse.$$`,
   removed by the EXIT trap alongside `TMP_OUT`), is printed with
   `cat`, and `parsed_int` is extracted from the file with `sed` (only
   digits enter `$()`). Parser rc is the direct `$?` of the parser
   invocation; rc2 → `PIT-STOP rc2` exit 2 unchanged.

Unchanged: FUZZFIX5 canon+inode collision guard (`REFUSE rc1: --out and --img are the same file`), FUZZFIX19 temp-file
capture + 1048576-byte cap + failed-parseable-not-installed policy,
parser invocation contract, printed output lines (`BOOT ...`,
`BOOT_bytes=parsed_int*4096=<exact>`, `PIT-GO`/`PIT-STOP*`).

## Minimized post-fix probes

`logs/phase-fuzzfix40-minimize.log`:

```text
MIN u64max rc=0 BOOT_bytes=75557863725914323415040 warn=False pitgo=True
MIN 2pow51 rc=0 BOOT_bytes=9223372036854775808 warn=False pitgo=True
MIN valid16384 rc=0 BOOT_bytes=67108864 warn=False pitgo=True
MIN nul-line rc=0 BOOT_bytes=67108864 warn=False pitgo=True
MIN underscore rc=2 BOOT_bytes=None warn=False pitgo=False
leftover_temps= []
MIN_RESULT PASS
```

Parser-verdict spot table (unchanged parser): `logs/phase-fuzzfix40-verify.log`
— underscore/hex/float/plus/minus/21-digit/offset-17/truncated rc2;
valid/u64max/offset-16/duplicates rc0; `VERIFY_RESULT PASS`,
`leftover_temps= []`.

## Rerun (same seed 20261252, same 167 cases)

Pre-fix (`logs/phase-fuzzfix40-fuzz.log`): `violations_total=14 violation_cases=11`, `VERDICT VIOLATIONS-FOUND`, `wall_s=25.1`.

`logs/phase-fuzzfix40-fuzz-rerun.log`:

```text
fuzz40_cases=167 classA=121 classB=32 classC=14 seed=20261252
stub_flash_calls_total=0 stub_printpit_calls_total=137
violations_total=0 violation_cases=0 violations_by_kind={}
rc_dist={0: 70, 1: 28, 2: 54, 3: 2, 4: 13} timeouts=0 img_changed_cases=0
max_dur=0.462 wall_s=32.4
VERDICT NONE-FOUND
```

Agreement post-fix: 121/121 class-A verdicts and printed `BOOT_bytes`
exact vs parser (rc3 ×2 are the modelled TOO-SMALL cases: parser-found
value ×4096 < 4096B img). Classes B/C unchanged clean. Sentinel proof:
`img_changed_cases=0` pre- and post-fix; every case hashes its scratch
img (or absence) before/after.

## Baselines (verbatim)

`logs/phase-fuzzfix40-baselines.log` — `scripts/test-pitcapture1.py`
stub tests (a)–(d) plus `scripts/test-fuzzfix19.py` minimized spots
(valid PIT-GO rc0; same-path refuse rc1):

```text
RESULT PASS: 0 failure(s), 27 checks
IMG sentinel before: c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82
IMG sentinel after: c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82
```

(The pitcapture baseline passes the real bisect img as `--img` for a
read-only size stat; sentinel hash above proves it byte-unchanged.
All fuzz `--out`/`--img` targets were scratch copies.)

## Harness / seed / cleanup

`scripts/test-fuzzfix40.py` (stdlib, `nice -n 10`): validates both
audits + `logs/phase-fuzzfix40-*.log` tokens, then live spot-checks
with a stub heimdall first in PATH — underscore dump is NOT PIT-GO
(rc2, no `PIT-GO` token), valid stub PIT-GO rc0, same-path refuse rc1
with img sha unchanged and stub never called; flash calls 0. `--seed`
writes a token-flipped copy under `tmp/phase-fuzzfix40/` which must
FAIL rc1 (run pre-cleanup). Post-cleanup default run prints `PASS`
with scratch absent before and after.

## Deliverables

`FUZZ40-AUDIT.md`, this file, fixed `scripts/capture-pit.sh`,
`scripts/test-fuzzfix40.py`, `logs/phase-fuzzfix40-*.log`.
Scratch `tmp/phase-fuzzfix40/` absent at lane end (verified).
