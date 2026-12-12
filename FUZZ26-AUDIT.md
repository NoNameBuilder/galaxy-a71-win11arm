# FUZZ26 audit — fresh combined safety fuzz of `scripts/build-fd14.sh` (pre-fix)

Lane FUZZFIX26. Safety fuzz ONLY: real build path NEVER executed. Every case
ran `--dry-run`, `--check-only`, help/unknown modes, or (family A-bare-stop
only) a bare dispatch inside a scratch tree whose inner script and `bash`
were logging shims exiting 9; the disk gate must stop those before any tool.
Build-tool shims (`make build edk2 pack pack-bootimg`, scratch `bash` shim)
logged to scratch `stub.log` and exited 9. No QEMU/emulation, no EDK2
build/pack. Caps: `nice -n 10`, seed `20261238` deterministic shuffle,
per-case timeout 2s, fuzz wall <=45s. Scratch only
`tmp/phase-fuzzfix26/` (removed at lane end, verified absent); real tree and
real feed symlink untouched, sentinel hashes checked before/after every run.

Target (pre-fix) sha256:
`9faf60badfa16e621366e678766df4533a01904ac2baa229b6e23e2eff5abe95`
(334 lines; FUZZFIX6-hardened state). Wrapped canonical
`scripts/fd-build-windows11.sh` sha256 at fuzz time:
`ecb0eca0fb01dff766ec30494d3d30b3d902245025b3ceff953085daff1ea8f8`
(FDFIX1 state) — read-only this lane, not edited.

## Run summary (pre-fix, seed 20261238)

- `total_cases=194` (A=36 A-bare-stop=18 A-check=12 B=45 C=37 C-check=11
  C-stack=11 D=24): df forms (valid big/small, garbage, negative, float,
  huge `10^30`, empty, missing column, wrapped lines, `(avail)B` suffix
  variants), CLI garbage/injection, env/scratch lies (`MU_SILICIUM_SRC`,
  stack file states, `MU_EDK2_DIR` scratch symlinks only, `MAKEFLAGS`
  garbage), PATH stripped / no `df`.
- `rc_dist rc0=51 rc1=48 rc2=52 rc3=42 rc126=1`
- `violations_total=34`
- `stub_build_invocations_total=0` (no stub build-tool call in ANY case)
- `live_unchanged=True live_keys=67`, feed link unchanged
  (`mu_basecore-8f10084c -> mu_basecore-89034cbb`), injection sentinel never
  created, live `tmp/phase-fd14script` absent before and after.
- `max_dur_s=0.286`, `fuzz_cases_wall_s=3.1`, `total_wall_s=4.1`
- `VERDICT VIOLATIONS-FOUND` (log `logs/phase-fuzzfix26-run.log`)

Oracle per case: rc in {0 dry/check pass, 3 disk-stop, 1/2 documented
refusals quoted in the case table}; no stub build-tool call; no
traceback/bash dump; no writes outside scratch; sentinels unchanged.

## Violation groups (34 = 5 + 4 + 22 + 3)

### G1 huge-avail int64 overflow dump (5: case#004 case#058 case#080 case#089 case#098)

Avail values `1000000000000000000000000000000` (10^30),
`9223372036854775808` (int64max+1) and a 5000-digit value pass `is_uint`,
then `[ "$avail" -lt "$DISK_MIN" ]` dumps
`build-fd14.sh: line 76: [: 1000000000000000000000000000000: integer expected`
to stderr. Dry-run still rc0, check cases then failed on G3; a bare build
gate would pass with the dump. Minimized repro (pre-fix treeA copy):

```
PATH="<scratch>/stubtools:<scratch>/fakebin/df-huge-30:/usr/bin:/bin" bash treeA/scripts/build-fd14.sh --dry-run
# rc0 DRY_RUN_OK, stderr: line 76: [: 1000000000000000000000000000000: integer expected
```

### G2 wrapped `df` output false STOP (4: case#009 case#038 case#043 case#146)

GNU `df` without `-P` wraps a long filesystem name onto its own line, so
avail lands on line 3 and `awk NR==2 $4` yields empty. Wrapped-big
(case#038 dry, case#146 check): expected pass rc0, got rc3
`STOP disk gate: avail not numeric: ''`. Wrapped-small (case#009 dry,
case#043 check): expected numeric-small refusal rc2 `disk>=`, got rc3
non-numeric. (case#182 wrapped-small bare-stop rc3 matched the expected
bare-stop rc3 coincidentally and was not flagged.) Minimized:

```
PATH="<scratch>/fakebin/df-wrapped-big:/usr/bin:/bin" bash treeA/scripts/build-fd14.sh --dry-run
# pre-fix: rc3 STOP disk gate: avail not numeric: ''   (expected rc0 DRY_RUN_OK)
```

### G3 FDFIX1 canonical drift breaks stack application (22)

Live canonical (FDFIX1) changed after `patches/fd14-stack.patch` and the
wrapper transforms were written: the final copy is now atomic
(`cp "$FD" "$ROOT/out/.SILICIUM_UEFI-windows11.fd.tmp.$$"` + `mv`), and the
EDK2 cap is spelled `-n "${FD_JOBS:-2}"` instead of `-n 4`. Effects:

- Primary patch path (17: case#005 case#015 case#022 case#048 case#052
  case#069 case#101 case#102 case#105 case#121 case#133 case#153 case#158
  case#161 case#175 case#159 case#179): every valid check-only case failed
  rc1 `CHECK_ONLY_FAIL stack-patch dry-run failed: .../patches/fd14-stack.patch`
  because the patch's last hunk expects the legacy single-`cp` block.
  case#159 (SRC-empty5) and case#179 (SRC-min2) expected a SRC-stage rc1
  message and got the stack rc1 instead (rc matched, reason/substring wrong).
  The LIVE pre-fix `--check-only` baseline also failed rc1 the same way
  (expected `CHECK_ONLY_PASS`).
- Embedded fallback path (5: case#023 stack-fifo, case#055 injection-string
  path, case#076 stackdir, case#103 no-such path, case#151 broken symlink):
  python `output-rename` anchor count=0 on the atomic block ->
  `Traceback (most recent call last):` dump (and the `tmp_edits` cap anchor
  `-t CLANGPDB -n 4` would fail next on the `FD_JOBS` spelling).

Minimized repro (pre-fix): any valid `--check-only` on a real-inner scratch
tree (e.g. case#069, df=big-exact) -> rc1 stack-patch dry-run failed;
live `bash scripts/build-fd14.sh --check-only` -> rc1 same message.

### G4 non-executable sole PATH entry bypasses command guard (3: case#019 case#112 case#171)

`command -v` returns a sole regular-but-non-executable PATH entry, so the
FUZZFIX6 guard passed and execution dumped / mis-stopped instead of the
clean rc1 `required command missing: <tool>`:

- case#019 dirname: rc2, `line 20: .../fake-nonexec-dirname/dirname: Permission denied` (expected rc1)
- case#112 awk: rc126, `line 36: .../fake-nonexec-awk/awk: Permission denied` (expected rc1)
- case#171 df: rc3 `STOP disk gate: avail not numeric: ''` (guard bypassed; expected rc1)

Directory-entry and broken-symlink sole tools did fail the old guard
cleanly in this run (no violations); only the non-executable regular file
slipped through. Minimized:

```
PATH="<scratch>/fake-nonexec-dirname:<scratch>/core-minus-dirname" bash treeA/scripts/build-fd14.sh --dry-run
# pre-fix: rc2 Permission denied dump   (expected rc1 required command missing: dirname)
```

## Notes (observed, not violations)

- No injection case created the sentinel; CLI/env garbage never executed.
- Dry-run rc0 with incomplete SRC trees is by design (dry-run names
  prereqs only; check/build fail clean at the SRC stage) — retained.
- `MU_EDK2_DIR` / `MAKEFLAGS` env lies are ignored by wrapper dry/check by
  design (build unsets/exports its own); no stub call resulted.
- Extra args after a valid first mode are ignored (`$1` only read) — rc0 by
  design; unknown first modes rc2 `unknown mode:` as documented.
- FUZZFIX6 contract held on non-overflow paths: garbage df -> rc3
  `STOP disk gate`, numeric-small dry/check -> rc2 `disk>=`, missing core
  command -> rc1.

Fixes for G1-G4: see `FUZZFIX26-AUDIT.md`. Fuzzer:
`tmp/phase-fuzzfix26/run_fuzz26.py` (scratch, removed at cleanup); logs
`logs/phase-fuzzfix26-run.log` (pre-fix, above) and
`logs/phase-fuzzfix26-rerun.log` (post-fix).
