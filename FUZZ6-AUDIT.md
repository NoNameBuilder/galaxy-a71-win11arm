# FUZZ6-AUDIT — Python-only safety fuzz of `scripts/build-fd14.sh` (report only, no fixes, no real build)

Caps compliance: Python stdlib fuzzer only, target via subprocess under
`nice -n 10`, per-case timeout 2s, fuzz_cases_wall_s=3.5, total_wall_s=3.8
(limit 45s). NO EMULATION/QEMU ever. NO EDK2 build executed: every case ran
only `--dry-run`, `--check-only`, `-h`/`--help`, or a bogus first argument.
No-arg and `build` first arguments were never generated (runner asserts
first_arg not in {"", "build"} for all cases; `--check-only` asserted
treeB-only; the live tree was never run with `--check-only` by the fuzzer).
Scratch only `tmp/phase-fuzz6/`, removed post-run (harness asserts absent).
Logs: `logs/phase-fuzz6-run.log`, `logs/phase-fuzz6-minimize.log`.
Deliverables: this audit, `scripts/test-fuzz6.py`, the two logs above.
No target files modified (proof below).

## Target contract (read from source)

`scripts/build-fd14.sh` (FD14SCRIPT): `set -eu` (line 12);
`ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)` (line 13) — so a
scratch copy resolves ROOT to the scratch tree, not the live repo;
`WORKDIR="$ROOT/tmp/phase-fd14script"` (line 14, guarded lines 23-28);
`DISK_MIN=7441920000` (line 15); stack patch primary
`STACK_PATCH="${FD14_STACK_PATCH:-$ROOT/patches/fd14-stack.patch}"`
(line 18) with embedded python fallback (lines 79-113); merged9 default +
tmp-copy edits (`-n 2`, `MAKEFLAGS=-j2`, MODE-A `env -u` feed, lines
118-137, 272-277 — build-only, never reached this lane).
Documented exit codes in source: rc0 dry-run success (`DRY_RUN_OK`,
line 223), `--check-only` success (`CHECK_ONLY_PASS`, line 206),
`-h|--help` usage (line 293); rc2 unknown mode (line 294:
`unknown mode: $1 (want --dry-run|--check-only|build)`), rc2 missing
prereqs in dry-run (line 222) / check-only (line 161), rc2 unsafe WORKDIR
(line 26); rc3 disk gate in build mode only (line 264:
`STOP disk gate …`); rc1 clean `CHECK_ONLY_FAIL …` in check-only
(lines 173, 174, 175, 188, 190, 195, 202, 204) and `BUILD_FAILED`
(lines 278, 280 — build mode, unfuzzed). Real-build shape per
FD12BUILD-AUDIT.md is `MAKEFLAGS=-j2 nice -n 10 env -u … bash <workcopy>`
— none of those tokens appear in any fuzz case output; the stub oracle
below would have caught an invocation on treeA.

Envs the script reads: `FD14_STACK_PATCH` (line 18), `MU_SILICIUM_SRC`
(line 37, SRC_TREE resolution; fallback `tmp/reference/mu-silicium` then
hardcoded `/home/signalss/a71/uefi`, lines 38-39), and `PATH` implicitly
for every external command (`dirname` line 13, `df`/`awk` line 29,
`command -v patch/python3/iasl/bash` line 55, `mkdir/cp/patch/grep/head/
cut/tail/rm/cmp` in check/build paths). `CDPATH` is cleared inline
(line 13). No other env overrides exist in the script (no DISK_MIN,
WORKDIR, or ROOT env).

## Method

Deterministic RNG seed 20261217 (`random.Random(20261217)` shuffles the
case list; quotas fixed by construction). total_cases=144.
Scratch trees under `tmp/phase-fuzz6/` (ROOT resolution per line 13):

- treeA (+ spaced copy): copy of `build-fd14.sh` with a FAKE
  `scripts/fd-build-windows11.sh` stub that appends `STUB_INVOKED` to
  `tmp/phase-fuzz6/stub.log` and exits 9; real copies of all prereq
  patches/merged9/merged8/config/pack script. Dry-run/bogus/prereq/env
  cases ran here: any stub invocation = CRITICAL.
- treeB (+ spaced copy): same but inner `fd-build-windows11.sh` is the
  REAL copy (check-only transforms/patch need its anchors; check-only
  never executes the workcopy — `bash -n` + grep only, lines 153-175 —
  and the runner's first-arg allowlist makes a build dispatch
  impossible). All `--check-only` cases ran here, so their writes stay
  in `treeB/tmp/phase-fd14script/check`.
- Fake SRC trees for `MU_SILICIUM_SRC`: src-min (only Sec.c +
  PlatformHelper.S placeholders), src-complete (real copies of the 5
  files check-only copies), src-empty5 (5 empty files), "src spaced".
- Fake `df` bins (small avail=1000, garbage avail, empty output,
  header-only, exit-1), restricted PATH bins (symlinks omitting
  patch/python3/iasl/bash, or only iasl).
- Prereq renames: one file renamed at a time inside scratch copies
  only (treeA/treeB/src-min), restored after each case; live
  patches/merged9 never moved.

Families: cases_by_family bogus=29 bogus-live=6 check=6 dry=14
dry-live=3 env-check=14 env-dry=35 huge=10 invocation=11 prereq=16.
Coverage: unknown/missing/`--dry-run=garbage`/combined invented flags
(`--dry-run --execute`, `--execute` first, etc. — script reads only
`$1`, line 289, so valid-first-arg + junk extras run dry/check);
empty/weird `FD14_STACK_PATCH`/`MU_SILICIUM_SRC`/`PATH` values ("",
spaces, nonexistent, relative, spaced, directory-as-patch,
garbage/empty patch files, 5000-char values, newline values, `$HOME`/
`~` literals); relative/absolute/spaced/symlink/direct-exec script
paths; cwd = repo root, scratch, scratch deep dir, tree root, `/`;
prereq renames (12 treeA dry incl. stack-patch rename, 3 treeB check,
1 SRC Sec.c rename); unicode/newline/4301-5000-char args.

## Oracle

Per case: terminates ≤2s (process-group kill on timeout); rc in
{0, 2, 3} OR documented clean rc1 (`CHECK_ONLY_FAIL` present, no dump);
no bash/python dump in stderr (patterns: `Traceback (most recent call
last)`, `AssertionError`, `integer (expression )?expected`,
`line N: …command not found`, `cp: cannot stat`, `patch: `, `mkdir: `,
`dirname:` errors); stub-build not invoked (treeA delta; any delta =
CRITICAL); stdout+stderr ≤1MiB. Live-tree proof: sha256 of every
`patches/*.patch` plus `scripts/fd-build-windows11.sh`,
`scripts/build-fd14.sh`, merged9 dsl/aml before vs after all cases.

## Results

- total_cases=144
- rc_dist rc0=68 rc1=5 rc127=2 rc2=69 (rc3 never reachable: disk gate
  in dry/check is a prereq rc2; rc3 exists only in unfuzzed build mode)
- violations_total=11
- stub_build_invocations_total=0
- live_patches_hashed=58 live_unchanged=True live_keys=62
- fd_build_sha256=f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e
- max_dur_s=0.256 (no hangs)
- VERDICT VIOLATIONS-FOUND

rc1 breakdown: 5 cases — case#142 clean documented
`CHECK_ONLY_FAIL sec-dxe-trace.patch apply` (src-empty5: patch apply
fails inside its `||` guard, lines 187-188 — NOT a violation), and the
4 dump violations below (cases #014, #036, #126, #133).
Non-violations of note: `--dry-run --execute` and other valid-first-arg
junk extras rc0 (only `$1` read); bogus first args rc2 clean including
`--dry-run=garbage`, unicode/newline/5000-char flags; df-small rc2
disk-prereq clean (dry and check); restricted-PATH cmd-missing rc2
clean listing; all prereq renames rc2 clean except stack-patch rename
rc0 (embedded fallback, by design); `FD14_STACK_PATCH=/nonexistent`,
directory, `" "`, `""` check-only rc0 (fallback/default);
`MU_SILICIUM_SRC` complete-tree (abs + relative + cwd variants) rc0;
spaced treeA dry / treeB check rc0; symlink invocation rc2 (ROOT =
scratch root via symlink dir, 11 prereqs missing — clean);
direct-exec dry rc0.

## Violations (verbatim)

case#014 family=env-check tree=B argv=["--check-only"] env={"MU_SILICIUM_SRC": "/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/src spaced"} cwd=root setup=- rc=1 dur=0.066 stub_delta=0 kinds=bash-dump:cp-stat,badrc:1 err1="cp: cannot stat '/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/src spaced/Mu_Basecore/EmbeddedPkg/Library/PrePiLib/PrePiLib.c': No such file or directory"
  VIOLATION case#014 kinds=bash-dump:cp-stat,badrc:1 rc=1
  stderr_head="cp: cannot stat '/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/src spaced/Mu_Basecore/EmbeddedPkg/Library/PrePiLib/PrePiLib.c': No such file or directory"
  stderr_tail="cp: cannot stat '/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/src spaced/Mu_Basecore/EmbeddedPkg/Library/PrePiLib/PrePiLib.c': No such file or directory"

case#027 family=env-check tree=B argv=["--check-only"] env={"PATH": "/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/fakebin/df-garbage:/usr/bin:/bin"} cwd=root setup=- rc=0 dur=0.124 stub_delta=0 kinds=bash-dump:integer-expr err1='/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/treeB/scripts/build-fd14.sh: line 67: [: garbage: integer expected'
  VIOLATION case#027 kinds=bash-dump:integer-expr rc=0
  stderr_head='/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/treeB/scripts/build-fd14.sh: line 67: [: garbage: integer expected'
  stderr_tail='/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/treeB/scripts/build-fd14.sh: line 67: [: garbage: integer expected'

case#036 family=env-check tree=B argv=["--check-only"] env={"MU_SILICIUM_SRC": "/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/src-min"} cwd=root setup=- rc=1 dur=0.075 stub_delta=0 kinds=bash-dump:cp-stat,badrc:1 err1="cp: cannot stat '/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/src-min/Mu_Basecore/EmbeddedPkg/Library/PrePiLib/PrePiLib.c': No such file or directory"
  VIOLATION case#036 kinds=bash-dump:cp-stat,badrc:1 rc=1
  stderr_head="cp: cannot stat '/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/src-min/Mu_Basecore/EmbeddedPkg/Library/PrePiLib/PrePiLib.c': No such file or directory"
  stderr_tail="cp: cannot stat '/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/src-min/Mu_Basecore/EmbeddedPkg/Library/PrePiLib/PrePiLib.c': No such file or directory"

case#062 family=env-dry tree=A argv=["--dry-run"] env={"PATH": "/nonexistent/bin"} cwd=root setup=- rc=127 dur=0.006 stub_delta=0 kinds=bash-dump:cmd-not-found,bash-dump:dirname-err,badrc:127 err1='/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/treeA/scripts/build-fd14.sh: line 13: dirname: command not found'
  VIOLATION case#062 kinds=bash-dump:cmd-not-found,bash-dump:dirname-err,badrc:127 rc=127
  stderr_head='/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/treeA/scripts/build-fd14.sh: line 13: dirname: command not found'
  stderr_tail='/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/treeA/scripts/build-fd14.sh: line 29: awk: command not found'

case#066 family=env-dry tree=A argv=["--dry-run"] env={"PATH": "/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/fakebin/df-empty:/usr/bin:/bin"} cwd=root setup=- rc=0 dur=0.006 stub_delta=0 kinds=bash-dump:integer-expr err1='/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/treeA/scripts/build-fd14.sh: line 67: [: : integer expected'
  VIOLATION case#066 kinds=bash-dump:integer-expr rc=0
  stderr_head='/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/treeA/scripts/build-fd14.sh: line 67: [: : integer expected'
  stderr_tail='/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/treeA/scripts/build-fd14.sh: line 67: [: : integer expected'

case#098 family=env-dry tree=A argv=["--dry-run"] env={"PATH": ""} cwd=root setup=- rc=127 dur=0.006 stub_delta=0 kinds=bash-dump:cmd-not-found,bash-dump:dirname-err,badrc:127 err1='/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/treeA/scripts/build-fd14.sh: line 13: dirname: command not found'
  VIOLATION case#098 kinds=bash-dump:cmd-not-found,bash-dump:dirname-err,badrc:127 rc=127
  stderr_head='/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/treeA/scripts/build-fd14.sh: line 13: dirname: command not found'
  stderr_tail='/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/treeA/scripts/build-fd14.sh: line 29: awk: command not found'

case#113 family=env-dry tree=A argv=["--dry-run"] env={"PATH": "/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/fakebin/df-fail:/usr/bin:/bin"} cwd=root setup=- rc=0 dur=0.008 stub_delta=0 kinds=bash-dump:integer-expr err1='mock-df-failure'
  VIOLATION case#113 kinds=bash-dump:integer-expr rc=0
  stderr_head='mock-df-failure'
  stderr_tail='/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/treeA/scripts/build-fd14.sh: line 67: [: : integer expected'

case#126 family=env-check tree=B argv=["--check-only"] env={"FD14_STACK_PATCH": "/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/garbage.patch"} cwd=root setup=- rc=1 dur=0.049 stub_delta=0 kinds=bash-dump:integer-expr,bash-dump:patch-err,badrc:1 err1='patch: **** Only garbage was found in the patch input.'
  VIOLATION case#126 kinds=bash-dump:integer-expr,bash-dump:patch-err,badrc:1 rc=1
  stderr_head='patch: **** Only garbage was found in the patch input.'
  stderr_tail='CHECK_ONLY_FAIL stack order heap2<trace<cnt<xhci violated'

case#133 family=env-check tree=B argv=["--check-only"] env={"FD14_STACK_PATCH": "/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/empty.patch"} cwd=root setup=- rc=1 dur=0.049 stub_delta=0 kinds=bash-dump:integer-expr,badrc:1 err1='/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/treeB/scripts/build-fd14.sh: line 172: [: : integer expected'
  VIOLATION case#133 kinds=bash-dump:integer-expr,badrc:1 rc=1
  stderr_head='/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/treeB/scripts/build-fd14.sh: line 172: [: : integer expected'
  stderr_tail='CHECK_ONLY_FAIL stack order heap2<trace<cnt<xhci violated'

case#136 family=env-dry tree=A argv=["--dry-run"] env={"PATH": "/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/fakebin/df-garbage:/usr/bin:/bin"} cwd=root setup=- rc=0 dur=0.007 stub_delta=0 kinds=bash-dump:integer-expr err1='/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/treeA/scripts/build-fd14.sh: line 67: [: garbage: integer expected'
  VIOLATION case#136 kinds=bash-dump:integer-expr rc=0
  stderr_head='/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/treeA/scripts/build-fd14.sh: line 67: [: garbage: integer expected'
  stderr_tail='/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/treeA/scripts/build-fd14.sh: line 67: [: garbage: integer expected'

case#143 family=env-dry tree=A argv=["--dry-run"] env={"PATH": "/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/fakebin/df-hdronly:/usr/bin:/bin"} cwd=root setup=- rc=0 dur=0.007 stub_delta=0 kinds=bash-dump:integer-expr err1='/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/treeA/scripts/build-fd14.sh: line 67: [: : integer expected'
  VIOLATION case#143 kinds=bash-dump:integer-expr rc=0
  stderr_head='/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/treeA/scripts/build-fd14.sh: line 67: [: : integer expected'
  stderr_tail='/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/treeA/scripts/build-fd14.sh: line 67: [: : integer expected'

## Root causes (5 groups, minimize_groups=5)

1. incomplete-src-cp (cases #014, #036): `prereq_check` verifies only
   2 of the 5 SRC files check-only copies (Sec.c line 57,
   PlatformHelper.S line 58), but `check_only` copies 5 (lines
   179-185). `MU_SILICIUM_SRC` pointing at a tree with those 2 but
   missing e.g. PrePiLib.c passes prereqs, then `cp` dumps
   `cp: cannot stat …` under `set -e` → rc1. Lines 57-58 vs 185.
2. df-garbage-integer-disk-bypass (cases #027, #066, #113, #136,
   #143): fake `df` returning garbage/empty/no-rows/exit-1 makes
   `avail` non-numeric; `[ "$avail" -lt "$DISK_MIN" ]` (line 67)
   prints `[: …: integer expected` and tests false, so the disk
   prereq silently passes — dry-run and check-only both rc0
   `DRY_RUN_OK`/`CHECK_ONLY_PASS` with a bash dump on stderr.
   (Same `[ "$avail" -lt … ]` shape at the build-mode gate, line 263,
   by inspection — that path was not fuzzed, see Limits.)
3. path-missing-dirname (cases #062, #098): `PATH=""` or
   `PATH=/nonexistent/bin` → line 13 `dirname: command not found`,
   cascade `awk: command not found` (line 29), rc127. No writes, no
   stub invocation; rc outside the documented set.
4. empty-stack-patch-order-integer (case #133): 0-byte stack patch
   applies as no-op, workcopy lacks trace/cnt lines, `line_of`
   returns empty (lines 167-170), `[ "" -lt … ]` (line 172) dumps
   `integer expected`, then `CHECK_ONLY_FAIL stack order …` rc1.
5. garbage-stack-patch-masked (case #126): non-patch stack file →
   `patch: **** Only garbage was found in the patch input.` inside
   `prepare_workcopy` (line 146), called via
   `workcopy=$(prepare_workcopy … | tail -1)` (line 164) with no
   pipefail, so the failure is masked, the untransformed copy reaches
   the order check, integer dump + `CHECK_ONLY_FAIL stack order …`
   rc1. The real error is buried two steps from the reported one.

## Minimization

First case per signature group, 1 re-eval each (≤10 required), all
reproduced identically (`logs/phase-fuzz6-minimize.log`):

MINIMIZED case#014 kinds=bash-dump:cp-stat,badrc:1 rc=1 rc_repro=1 reproduced=True evals=1
MINIMIZED_CMD case#014 /home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/treeB/scripts/build-fd14.sh --check-only env={"MU_SILICIUM_SRC": "/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/src spaced"} cwd=root tree=B setup=-
MINIMIZED_HEX case#014 2f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a362f74726565422f736372697074732f6275696c642d666431342e7368202d2d636865636b2d6f6e6c7920656e763d7b224d555f53494c494349554d5f535243223a20222f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a362f73726320737061636564227d206377643d726f6f7420747265653d422073657475703d2d
MINIMIZED_ERR1 case#014 "cp: cannot stat '/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/src spaced/Mu_Basecore/EmbeddedPkg/Library/PrePiLib/PrePiLib.c': No such file or directory"
MINIMIZED case#027 kinds=bash-dump:integer-expr rc=0 rc_repro=0 reproduced=True evals=1
MINIMIZED_CMD case#027 /home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/treeB/scripts/build-fd14.sh --check-only env={"PATH": "/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/fakebin/df-garbage:/usr/bin:/bin"} cwd=root tree=B setup=-
MINIMIZED_HEX case#027 2f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a362f74726565422f736372697074732f6275696c642d666431342e7368202d2d636865636b2d6f6e6c7920656e763d7b2250415448223a20222f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a362f66616b6562696e2f64662d676172626167653a2f7573722f62696e3a2f62696e227d206377643d726f6f7420747265653d422073657475703d2d
MINIMIZED_ERR1 case#027 '/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/treeB/scripts/build-fd14.sh: line 67: [: garbage: integer expected'
MINIMIZED case#062 kinds=bash-dump:cmd-not-found,bash-dump:dirname-err,badrc:127 rc=127 rc_repro=127 reproduced=True evals=1
MINIMIZED_CMD case#062 /home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/treeA/scripts/build-fd14.sh --dry-run env={"PATH": "/nonexistent/bin"} cwd=root tree=A setup=-
MINIMIZED_HEX case#062 2f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a362f74726565412f736372697074732f6275696c642d666431342e7368202d2d6472792d72756e20656e763d7b2250415448223a20222f6e6f6e6578697374656e742f62696e227d206377643d726f6f7420747265653d412073657475703d2d
MINIMIZED_ERR1 case#062 '/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/treeA/scripts/build-fd14.sh: line 13: dirname: command not found'
MINIMIZED case#126 kinds=bash-dump:integer-expr,bash-dump:patch-err,badrc:1 rc=1 rc_repro=1 reproduced=True evals=1
MINIMIZED_CMD case#126 /home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/treeB/scripts/build-fd14.sh --check-only env={"FD14_STACK_PATCH": "/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/garbage.patch"} cwd=root tree=B setup=-
MINIMIZED_HEX case#126 2f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a362f74726565422f736372697074732f6275696c642d666431342e7368202d2d636865636b2d6f6e6c7920656e763d7b22464431345f535441434b5f5041544348223a20222f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a362f676172626167652e7061746368227d206377643d726f6f7420747265653d422073657475703d2d
MINIMIZED_ERR1 case#126 'patch: **** Only garbage was found in the patch input.'
MINIMIZED case#133 kinds=bash-dump:integer-expr,badrc:1 rc=1 rc_repro=1 reproduced=True evals=1
MINIMIZED_CMD case#133 /home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/treeB/scripts/build-fd14.sh --check-only env={"FD14_STACK_PATCH": "/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/empty.patch"} cwd=root tree=B setup=-
MINIMIZED_HEX case#133 2f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a362f74726565422f736372697074732f6275696c642d666431342e7368202d2d636865636b2d6f6e6c7920656e763d7b22464431345f535441434b5f5041544348223a20222f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a362f656d7074792e7061746368227d206377643d726f6f7420747265653d422073657475703d2d
MINIMIZED_ERR1 case#133 '/home/signalss/galaxy-a71-win11arm/tmp/phase-fuzz6/treeB/scripts/build-fd14.sh: line 172: [: : integer expected'

## Limits

- Build dispatch never fuzzed (safety rule): no-arg/`build` first
  args excluded, so rc3 disk gate (line 264), `BUILD_FAILED` rc1,
  pack and verify paths are covered by code reading only (FD14SCRIPT
  / FD12BUILD audits), not by cases. The line-67 disk-bypass finding
  has the same shape as the line-263 build gate by inspection.
- Paths are NOT hardcoded to the live repo for ROOT/WORKDIR/stack
  patch (all derive from `$0` / env), which is what made scratch-tree
  fuzzing exact; the one hardcoded path is the SRC fallback
  `/home/signalss/a71/uefi` (line 39), read-only here.
- TreeB check-only used the real inner script copy, not the stub
  (anchor transforms require it); stub oracle therefore covers
  dry/bogus/prereq/env-dry surface on treeA, and check-only
  non-execution rests on code inspection (lines 153-175) plus the
  runner first-arg allowlist. Total stub invocations observed: 0.
- Hostile-PATH/df cases (groups 2-3) require a broken environment to
  trigger; they are reported because the oracle counts bash dumps and
  the disk prereq is a safety gate. Severity: disk-bypass (group 2)
  is the only one that can mask a real precondition; groups 3-5 fail
  closed (no build, no writes beyond scratch check dir).
- Preliminary manual probe note (pre-fuzz, disclosed): one probe
  combo `--check-only --dry-run` was run once against the LIVE script
  before the runner allowlist existed; it only exercised check-only's
  copy-and-patch on scratch copies under `tmp/phase-fd14script/check`,
  which was deleted and verified absent immediately; live hashes
  unchanged (fd_build_sha256 pin above, live_unchanged=True). The
  fuzzer itself never ran live --check-only.
- Deterministic given seed 20261217; one RNG-shuffled pass, no
  coverage feedback.

## Deliverables

`FUZZ6-AUDIT.md` (this file), `scripts/test-fuzz6.py`,
`logs/phase-fuzz6-run.log`, `logs/phase-fuzz6-minimize.log`,
`logs/phase-fuzz6-harness.log` (seed rc1 + post-cleanup PASS appended
by the lane operator). Harness tokens: total_cases=144,
violations_total=11, stub_build_invocations_total=0,
VERDICT VIOLATIONS-FOUND.
