# FUZZFIX6-AUDIT — fixes for FUZZ6-found bugs in `scripts/build-fd14.sh`

Caps compliance: LIGHT only, NO EMULATION/QEMU ever, NO EDK2 build executed
(dry-run/check-only + FUZZ6 stub method only; real-tree `--check-only` writes
only its fixed scratch copy dir `tmp/phase-fd14script/check`, deleted after,
verified absent). Python stdlib only under `nice -n 10`, fuzz rerun wall
3.0s (≤45s). Scratch only `tmp/phase-fuzzfix6/` during work, removed
post-run (harness asserts absent). Fix scope: `scripts/build-fd14.sh` only.
Logs: `logs/phase-fuzzfix6-repro.log`, `logs/phase-fuzzfix6-rerun.log`,
`logs/phase-fuzzfix6-baseline.log`, `logs/phase-fuzzfix6-harness.log`.

Pre-fix script sha256:
`21a42c530f8fe095593dc6990d3e602718fb0fb97d3f69d53eb02f698b33b697`.
Post-fix line numbers below refer to the fixed script.

## Repro table (minimized, pre-fix → post-fix)

Scratch trees per FUZZ6 method (treeA stub inner script logging
`STUB_INVOKED`; treeB real inner copy). Full quoted output:
`logs/phase-fuzzfix6-repro.log` (PRE section then POST-FIX section).

| Group | Case | Injection | Pre-fix | Post-fix |
|---|---|---|---|---|
| 1 incomplete-SRC cp | case#014/#036 | treeB `--check-only`, `MU_SILICIUM_SRC`=src-min equivalent (Sec.c + PlatformHelper.S only) | rc1, `cp: cannot stat '.../src spaced/Mu_Basecore/EmbeddedPkg/Library/PrePiLib/PrePiLib.c': No such file or directory` | rc1, `CHECK_ONLY_FAIL SRC incomplete, missing: ...PrePiLib.c ...Gcd.c ...DxeMain.c` (no dump) |
| 2 df-garbage disk-bypass CRITICAL | case#027/#136 (+#066/#113/#143) | fake `df` avail=`garbage` first in PATH | rc0 `CHECK_ONLY_PASS` / `DRY_RUN_OK` with `[: garbage: integer expected` — disk gate silently bypassed | rc3, `STOP disk gate: avail not numeric: 'garbage'` (gate closed) |
| 3 PATH-missing dirname | case#062/#098 | `PATH=/nonexistent/bin` or `PATH=""`, `--dry-run` | rc127, `line 13: dirname: command not found` | rc1, `STOP CHECK_ONLY_FAIL required command missing: dirname` (no rc127 leak) |
| 4 empty stack patch | case#133 | `FD14_STACK_PATCH`=0-byte file, treeB `--check-only` | rc1, `line 172: [: : integer expected` then `CHECK_ONLY_FAIL stack order ... violated` | rc1, `CHECK_ONLY_FAIL stack-patch empty: .../empty.patch` (no integer dump) |
| 5 garbage stack patch | case#126 | `FD14_STACK_PATCH`=non-patch garbage file, treeB `--check-only` | rc1, `patch: **** Only garbage was found in the patch input.` + integer dump, masked by `\| tail -1` | rc1, `CHECK_ONLY_FAIL stack-patch dry-run failed: .../garbage.patch` (no patch dump, no integer dump) |

Group-2 pre-fix bypass quoted (case#027 shape, check mode):
`err1='.../treeB/scripts/build-fd14.sh: line 67: [: garbage: integer expected'`,
`out_last='CHECK_ONLY_PASS'`, rc=0 — the 7441920000 disk gate passed on
garbage. Group-2 post-fix: rc=3 STOP in both dry-run and check-only.

## Root causes (pre-fix lines, FUZZ6 groups)

1. incomplete-SRC-cp: `prereq_check` verified only 2 of the 5 SRC files
   `check_only` copies (Sec.c orig line 57, PlatformHelper.S orig line 58
   vs copy loop orig lines 179-185); `cp` dumped under `set -e`.
2. df-garbage-integer-disk-bypass: `[ "$avail" -lt "$DISK_MIN" ]` (orig
   line 67; same shape orig line 263 build gate) on non-numeric `avail`
   printed `integer expected`, tested false, gate passed rc0.
3. path-missing-dirname: `dirname` at orig line 13 with no `command -v`
   guard → rc127 cascade before any clean error path.
4. empty-stack-patch-order-integer: 0-byte patch is a no-op for `patch`
   (orig line 146); missing anchors made `line_of` (orig lines 167-170)
   return empty; `[ "" -lt ... ]` (orig line 172) dumped `integer expected`.
5. garbage-stack-patch-masked: `patch` failure inside `prepare_workcopy`
   (orig line 146) called via `workcopy=$(prepare_workcopy ... | tail -1)`
   (orig line 164) with no pipefail — failure masked, untransformed copy
   reached the order check.

## Fixes (post-fix lines in `scripts/build-fd14.sh`)

No behavior change on valid paths (verified below: dry rc0, check PASS,
bash -n rc0, same 144-case pass profile except the invalid-input rcs).

- Group 3 (PATH/coreutils guard), lines 13-19: before ROOT resolution,
  `for _need in dirname df awk cp mkdir rm grep head cut tail cmp patch
  python3 bash` with `command -v` guard → stderr
  `STOP CHECK_ONLY_FAIL required command missing: <cmd>`, exit 1. Builtins
  only, so it works with `PATH=""`.
- Group 2 (numeric gate helper), line 37 `is_uint() { [[ "$1" =~ ^[0-9]+$ ]]; }`;
  line 36 `disk_avail` df stderr suppressed (`2>/dev/null`, kills the
  `mock-df-failure` leak); line 75 (prereq_check) and line 297 (build_all
  gate): non-numeric avail → `STOP disk gate: avail not numeric: '<v>'`,
  exit 3. Numeric-but-small avail unchanged (prereq MISSING rc2 in
  dry/check, STOP rc3 in build).
- Group 1 (SRC completeness), lines 199-210: precheck loop over exactly the
  5 copied rels collects missing paths; any missing →
  `CHECK_ONLY_FAIL SRC incomplete, missing:<list>`, exit 1, before any cp.
  Copy loop lines 211-220 cp stderr suppressed with clean
  `CHECK_ONLY_FAIL SRC copy failed <rel>` rc1 guard.
- Groups 4+5 (stack patch), `prepare_workcopy` lines 153-161: cp stderr
  suppressed/guarded (line 154); `[ -s "$STACK_PATCH" ]` else
  `CHECK_ONLY_FAIL stack-patch empty: ...` rc1 (lines 156-157);
  `patch --batch --dry-run ... >/dev/null 2>&1` on the stage copy before
  use else `CHECK_ONLY_FAIL stack-patch dry-run failed: ...` rc1
  (lines 158-159); real apply stderr-suppressed/guarded (lines 160-161).
  Callers no longer mask failures: lines 179-183 (check_only) and
  lines 305-309 (build_all) capture `prepare_workcopy` output directly
  (no `| tail -1` pipeline), `||` → `CHECK_ONLY_FAIL prepare-workcopy
  failed` / `BUILD_FAILED ...` rc1, plus workcopy-exists check.
  Defense in depth lines 191-193: all four `line_of` results must satisfy
  `is_uint` else clean `CHECK_ONLY_FAIL stack order ... violated` rc1 —
  `[ -lt ]` never sees non-numeric input.
- Adjacent same-shape hardening (no valid-path change): trace/cnt/merged8
  `patch` applies in check_only now `2>/dev/null` (lines 221-224, and
  merged8 apply), so patch stderr cannot leak as a dump before the clean
  `CHECK_ONLY_FAIL ... apply` rc1 message.

## Verification

Minimized (logs/phase-fuzzfix6-repro.log POST-FIX section): G1 rc1 SRC
incomplete listing; G2 rc3 `STOP disk gate` in both `--dry-run` and
`--check-only`; G3 rc1 required-command-missing for both `PATH=/nonexistent/bin`
and `PATH=""`; G4 rc1 `stack-patch empty`; G5 rc1 `stack-patch dry-run
failed`. Stub invocations in repro: 0.

FUZZ6 rerun (`logs/phase-fuzzfix6-rerun.log`): replay of the 144 FUZZ6
cases parsed from `logs/phase-fuzz6-run.log` (seed=20261217; paths
translated tmp/phase-fuzz6 -> tmp/phase-fuzzfix6; the 7 cases whose log
lines are display-truncated — #005 #006 #008 #060 #085 #107 #114 —
substituted with equivalent long/values; same oracle patterns, same
treeA-stub/treeB-real method), post-fix script:

- total_cases=144
- rc_dist rc0=63 rc1=8 rc2=68 rc3=5 (pre-fix: rc0=68 rc1=5 rc127=2 rc2=69;
  delta is exactly: 5 df-garbage-family rc0->rc3 STOP, 2 PATH-missing
  rc127->rc1 clean, 1 restricted-PATH rc2->rc1 clean (case#071, earlier
  guard), 4 already-rc1 dump cases now clean rc1)
- violations_total=0
- stub_build_invocations_total=0
- live_patches_hashed=58 live_unchanged=True live_keys=63
- fd_build_sha256=f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e
- fuzz_cases_wall_s=3.0, total_wall_s=3.0, max_dur_s=0.208
- VERDICT PASS

Baselines on the fixed script (logs/phase-fuzzfix6-baseline.log):
`bash -n scripts/build-fd14.sh` rc=0; live `--dry-run` rc=0 `DRY_RUN_OK`;
scratch-treeB `--check-only` CHECK_ONLY_PASS (also live, next section).

## REAL-TREE section (hard proof on the live tree)

Run against the live repo script (no stub trees), quoted from
`logs/phase-fuzzfix6-baseline.log`:

1. `bash scripts/build-fd14.sh --dry-run` live rc=0:
   `DRY_RUN_OK prereqs present, stack_mech=patch-file:/home/signalss/galaxy-a71-win11arm/patches/fd14-stack.patch`
   (dry-run only, no build execution).
2. `bash scripts/build-fd14.sh --check-only` live rc=0: `CHECK_ONLY_PASS`
   (writes only `tmp/phase-fd14script/check`; that dir was absent before,
   created by check-only, then deleted — verified absent after cleanup).
3. Disk gate with real `df`, gate-pass line quoted verbatim:
   `DISK avail_B=47321391104 gate_B=7441920000`
   (47321391104 bytes available at baseline run time vs 7441920000 gate;
   free bytes drift over time, gate line shape is the proof).

Live dry/check both pass post-fix; no non-stub failure found.

## Limits

- Build dispatch still never executed (caps): build-mode disk gate fixed
  at line 297 by the same `is_uint` helper (FUZZ6 group-2 same-shape note),
  covered by inspection + `bash -n`, not by a build run.
- Rerun is a faithful replay from the FUZZ6 log case list (original fuzz
  generator was not a delivered file); truncation substitutions are listed
  above. Oracle/dump patterns are FUZZ6's.
- Early-guard rc for restricted PATH missing patch/python3/bash is now
  rc1 clean (was rc2 clean listing); valid PATHs unaffected. `iasl` stays
  a prereq-only rc2 check (not in the early list).

## New script sha256

new_sha256=9faf60badfa16e621366e678766df4533a01904ac2baa229b6e23e2eff5abe95
(`scripts/build-fd14.sh`, `sha256sum` verified; harness re-hashes live.)

## Deliverables

`FUZZFIX6-AUDIT.md` (this file), `scripts/test-fuzzfix6.py`,
`logs/phase-fuzzfix6-repro.log`, `logs/phase-fuzzfix6-rerun.log`,
`logs/phase-fuzzfix6-baseline.log`, `logs/phase-fuzzfix6-harness.log`,
fixed `scripts/build-fd14.sh`. Scratch `tmp/phase-fuzzfix6/` removed;
harness asserts absent (post-cleanup PASS). Harness tokens:
total_cases=144, violations_total=0, stub_build_invocations_total=0,
VERDICT PASS.
