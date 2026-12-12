# FUZZFIX26 audit — FUZZ26 violations fixed in `scripts/build-fd14.sh` (4 groups, 34 cases)

Lane FUZZFIX26 fix phase, same lane/seed as `FUZZ26-AUDIT.md`. Minimal bash
fixes in the wrapper only, mirroring FUZZFIX6 fail-closed idioms. Shipped
`patches/fd14-stack.patch` and canonical `scripts/fd-build-windows11.sh`
(FDFIX1 sha `ecb0eca0fb01dff766ec30494d3d30b3d902245025b3ceff953085daff1ea8f8`)
NOT edited; normalization happens on the scratch work copy only.
Real build path still never executed (dry/check/stub-PATH spots only).

Live sha256 BEFORE fix: `9faf60badfa16e621366e678766df4533a01904ac2baa229b6e23e2eff5abe95` (334 lines).
Live sha256 AFTER fix: `fbdc28e1b107e3cf23c458842d53acc97d3524b7a79b8de44afbabc805036316` (367 lines).
`bash -n scripts/build-fd14.sh` rc0.

## Per-group fixes

### G1 huge-avail overflow (case#004 case#058 case#080 case#089 case#098)

New `avail_lt_gate()` (line 46): strip leading zeros (pure bash), compare
digit-length against `DISK_MIN` (10 digits), then lexicographic `[[ "$a" < "$g" ]]`
for equal length. No integer conversion, so `10^30`, int64max+1 and
5000-digit avail compare correctly with no `integer expected` dump.
Replaces `[ "$avail" -lt "$DISK_MIN" ]` at prereq (line 91) and build gate
(line 331).

### G2 wrapped df (case#009 case#038 case#043 case#146)

`disk_avail()` (line 42) now `df -P -B1 "$ROOT"`: POSIX mode prints one
unwrapped line per filesystem, avail stays `$4`/line 2 for long device
names. Wrapped-big passes rc0; wrapped-small takes the numeric-small
rc2/rc3 path with the real value.

### G3 FDFIX1 canonical drift (22 cases incl. case#023 case#069)

- `prepare_workcopy()` (line 174): after copying the canonical script,
  normalize the FDFIX1 atomic block
  `cp "$FD" "$ROOT/out/.SILICIUM_UEFI-windows11.fd.tmp.$$"` + `mv ...`
  back to the legacy single-`cp` block ON THE SCRATCH COPY ONLY, so both
  the shipped stack patch (unmodified) and the embedded rename apply.
  Absent block = no-op; the existing clean stack-patch dry-run failure
  (rc1 `CHECK_ONLY_FAIL stack-patch dry-run failed`) still fires.
- `tmp_edits()` cap (line 158): accepts FDFIX1 `-t CLANGPDB -n "${FD_JOBS:-2}"`
  or legacy `-t CLANGPDB -n 4`, both capped to `-n 2` with the FD14SCRIPT
  comment (line ~155).
- Embedded/tmp python stderr suppressed (`2>/dev/null`); callers wrap with
  `|| { echo "CHECK_ONLY_FAIL embedded-fallback failed"; return 1; }`
  (line 196) / `CHECK_ONLY_FAIL tmp-edits failed` (line 200) — anchor
  failures exit rc1 clean, never a Traceback dump.

### G4 non-executable sole tool (case#019 case#112 case#171)

Top guard (lines 15-23) and `need_cmd()`: resolve `command -v`, then
require non-empty + `[ -f ]` + `[ -x ]` on the result; else the existing
clean rc1 `STOP CHECK_ONLY_FAIL required command missing: <tool>`
(no permission-denied / rc126 / rc3-bypass leaks).

## Rerun (seed=20261238, post-fix)

Log `logs/phase-fuzzfix26-rerun.log`:

- `total_cases=194` (A=36 A-bare-stop=18 A-check=12 B=45 C=37 C-check=11 C-stack=11 D=24)
- `rc_dist rc0=75 rc1=29 rc2=53 rc3=37`
- `violations_total=0`
- `stub_build_invocations_total=0`
- `live_unchanged=True`, feed link unchanged, sentinel absent,
  live workdir absent
- `max_dur_s=1.195` (<=2s per case), `fuzz_cases_wall_s=15.0` (<=45s), `total_wall_s=16.1`
- `VERDICT PASS`

Pre-fix log `logs/phase-fuzzfix26-run.log`: `violations_total=34`,
`stub_build_invocations_total=0`, `VERDICT VIOLATIONS-FOUND`.

## Baselines (post-fix, `logs/phase-fuzzfix26-baseline.log`)

- Live real-tree `--dry-run`: rc0 `DRY_RUN_OK`
  (`DISK avail_B=38529384448 gate_B=7441920000` at baseline time). dry_rc=0
- Live real-tree `--check-only`: rc0 `CHECK_ONLY_PASS` (pre-fix this was
  rc1 stack-patch dry-run failed — G3). check_rc=0. Scratch
  `tmp/phase-fd14script` removed after, verified absent.
- FUZZFIX6 minimized garbage-df case (live dry-run, fake df avail=garbage):
  rc3 `STOP disk gate: avail not numeric: 'garbage'`. garbage_rc=3
- Huge df (`10^30`, live dry-run, fake df): rc0 `DRY_RUN_OK`, no
  `integer expected` dump. huge_rc=0

## Relationship to canonical inner script

`scripts/fd-build-windows11.sh` (FDFIX1) is the wrapped base; this lane
did not edit it (sha unchanged, sentinel-checked). The wrapper copies it
to scratch, normalizes the atomic-cp block and FD_JOBS cap spelling on
the copy, then applies the unmodified shipped stack patch (or embedded
fallback), merged9 default, ROOT/SCRATCH pins and the `-n 2` cap exactly
as before. Output naming (`SILICIUM_UEFI-windows14.fd`) unchanged.

Harness: `scripts/test-fuzzfix26.py` (live dry-run rc0 spot, stub-garbage-df
rc3 spot, scratch-tree check-only PASS spot; `--seed` flip must FAIL rc1;
post-cleanup PASS). Logs: `logs/phase-fuzzfix26-*.log`.
