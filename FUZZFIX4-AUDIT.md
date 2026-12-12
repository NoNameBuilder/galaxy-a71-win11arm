# FUZZFIX4-AUDIT — minimal fixes for FUZZ4-found tracebacks in make-winpe-image.py + make-image-rehearsal.py

Caps compliance: Python stdlib only, `nice -n 10`, ≤60s per run, LIGHT only.
No QEMU/Wine/unicorn/AFL/syzkaller, no builds/compiles. Scratch only
`tmp/phase-fuzzfix4/` (removed post-run; harness asserts absent). No real
`out/` image ever written — every `--out`/`--work-dir` in scratch, per
FUZZ4 method. Runs: repro prefix/postfix, baseline, fuzz rerun
fuzz_cases_wall_s=27.1 (≤45s), total well under limits.

## Targets / contracts / seeds (per FUZZ4-AUDIT)

1. `scripts/make-winpe-image.py --pe-dir DIR [--size-mib N] [--esp-mib N] ...`
   rc contract {0 OK, 1 FAIL, 2 argparse}. Synthetic seed PE tree (real
   tree absent): `EFI/Microsoft/Boot/bootmgfw.efi`, `BCD`,
   `sources/boot.wim`, 128B each. Smallest valid: `--size-mib 40 --esp-mib 16`.
2. `scripts/make-image-rehearsal.py [--esp-mib N] [--win-mib N] ...`
   rc contract {0, 1, 2}. Synthetic seeds: FD 128B, manifest 105B.
   Smallest valid: `--esp-mib 8 --win-mib 1`.

## Repro (pre-fix, minimized FUZZ4 hex, logs/phase-fuzzfix4-repro-prefix.log)

All 11 signatures confirmed `rc=1 traceback=True`, stderr head
`Traceback (most recent call last):` for every case:

| case | group | pre-fix tail |
|---|---|---|
| winpe#001 | winpe-copytree-self-recursion | `RecursionError: maximum recursion depth exceeded` (:199) |
| winpe#002 | winpe-screen-rmtree | `NotADirectoryError: [Errno 20]` on `work/pe-tree` (:198) |
| winpe#003 | winpe-copytree | `shutil.Error` extra-link (:199) |
| reh#003 | reh-readme-write | `IsADirectoryError: [Errno 21]` README.txt (:185) |
| reh#004 | reh-input-sha256-unreadable | `PermissionError: [Errno 13]` seed.fd (:67 via 174) |
| winpe#005 | winpe-workdir-mkdir | `FileExistsError: [Errno 17]` workfile (:193) |
| reh#007 | reh-workinput-mkdir | `NotADirectoryError: [Errno 20]` blocker/work/input (:179) |
| reh#011 | reh-input-sha256-dir | `IsADirectoryError: [Errno 21]` indir (:67 via 174) |
| winpe#015 | winpe-workdir-mkdir | `NotADirectoryError: [Errno 20]` blocker/work (:193) |
| reh#034 | reh-workinput-mkdir | `FileExistsError: [Errno 17]` work/input (:179) |
| reh#035 | reh-outparent-mkdir | `FileExistsError: [Errno 17]` blocker (:198) |

FUZZ4 counts: winpe_cases=100 reh_cases=100 total_cases=200,
violations_winpe=30 violations_reh=32 violations_total=62,
distinct_signatures=11. Root groups: winpe-copytree (12),
winpe-copytree-self-recursion (1), winpe-workdir-mkdir (12),
winpe-screen-rmtree (5), reh-input-sha256-dir (7),
reh-input-sha256-unreadable (3), reh-workinput-mkdir (14),
reh-readme-write (5), reh-outparent-mkdir (3).

## Fixes per group (post-fix line numbers; clean FAIL rc1, legitimate behavior identical)

`scripts/make-winpe-image.py` — one staging try at :200-239 plus one precheck:

- winpe-copytree-self-recursion (was :199 RecursionError): precheck at
  :193-196 — `screen.resolve().is_relative_to(pe_dir.resolve()) or
  pe_dir.resolve().is_relative_to(screen.resolve())` → `FAIL --work-dir
  overlaps --pe-dir ...`, return 1, before any copy. RecursionError also
  in the except tuple at :237 as backstop (e.g. symlink loops in tree).
- winpe-workdir-mkdir (was :193): `work.mkdir` now :201 inside try :200.
- winpe-screen-rmtree (was :198): `shutil.rmtree(screen)` now :203 same try.
- winpe-copytree (was :199): `shutil.copytree` now :204 same try.
  Except at :237-239: `except (OSError, shutil.Error, RecursionError)` →
  `FAIL cannot stage --pe-dir ...`, return 1. Same try also covers the
  synthesis/required-scan block now at :205-236 (same staging phase).

`scripts/make-image-rehearsal.py` — three small guards, existing try at :212 unchanged:

- reh-input-sha256-dir + reh-input-sha256-unreadable (was :67 via :174):
  try at :174-180 around snapshot sha256 :175 (+ stat prints :176-177) →
  `except OSError` → `FAIL cannot read input (FD/driver-manifest): ...`, return 1.
- reh-workinput-mkdir (was :179) + reh-readme-write (was :185): single try
  at :183-194 — `(work/input).mkdir` :184, `copy2` :187-188,
  `readme.write_text` :190, `os.utime` :191 → `except (OSError,
  shutil.Error)` → `FAIL cannot stage inputs in work dir ...`, return 1.
- reh-outparent-mkdir (was :198): try at :206-210 around
  `out.parent.mkdir` :207 → `except OSError` →
  `FAIL cannot create output dir ...`, return 1.

No other behavior changed: valid trees/inputs take identical paths
(baselines below rc0, sizes identical to FUZZ4 baselines).

## Verification (logs/phase-fuzzfix4-repro-postfix.log, -baseline.log, -run.log)

| check | result |
|---|---|
| minimized cases post-fix (11 cases) | all clean: rc=1, traceback=False, FAIL line, no Traceback (winpe#001 overlaps precheck; others cannot-stage / cannot-read / cannot-create-output-dir) |
| FUZZ4 mutation rerun, RNG seed 20261215, 200 cases | winpe_cases=100 reh_cases=100 total_cases=200 violations_winpe=0 violations_reh=0 violations_total=0, fuzz_cases_wall_s=27.1 (≤45s), VERDICT NONE-FOUND; rc_dist winpe {0:9, 1:82, 2:9}, reh {0:19, 1:69, 2:12}; max dur winpe=0.258s reh=0.292s |
| baseline winpe (scratch, `--size-mib 40 --esp-mib 16`) | rc=0 traceback=False size=41943040 (FUZZ4 baseline out_bytes=41943040) |
| baseline reh (scratch, `--esp-mib 8 --win-mib 1`) | rc=0 traceback=False size=9471488 (FUZZ4 baseline out_bytes=9471488) |

Rerun uses the FUZZ4 allocation verbatim (winpe: bad_cli 12,
content_badsize 10, size_pair 10, work_file 8, required_is_dir 6,
missing_required 5, screen_file 5, fd_missing 4, pe_missing 4, pe_file 4,
unreadable_file 4, work_parent_file 4, broken_symlink 3,
broken_symlink_required 3, out_dir 3, empty_pe 2, extra_weird 2,
lowercase 2, out_parent_file 2, unreadable_dir 2, content_length_lie 1,
content_zero_span 1, deep_tree 1, fd_dir 1, work_inside_pe 1; reh:
bad_cli 24, size_pair 13, work_parent_file 7, fd_missing 6, readme_dir 5,
same_path 5, content_man 4, fd_dir 4, input_file 4, manifest_missing 4,
content_fd 3, fd_oversize 3, manifest_dir 3, out_dir 3, out_parent_file 3,
work_file 3, manifest_unreadable 2, staged_fd_dir 2, fd_readme_name 1,
fd_unreadable 1) and mutation kinds (bitflip/byteflip/truncate/insert/
zero_span/length_lie incl. 4301-digit runs, structural tree mutations,
bad paths, size lies incl. Q-overflow, bad CLI) with
`random.Random(20261215)`, shuffled per target; oracle = ≤2s, rc in
{0,1,2}, no Traceback, stdout+stderr ≤1000000 B, produced files
≤67108864 B. Original FUZZ4 fuzzer lived in scratch and was not
delivered, so per-case streams are reconstructed, anchored by the
minimized hex cases above (all Traceback pre-fix, all clean post-fix).

## New script sha256

- scripts/make-winpe-image.py sha256 61d55170d74d03366d2fcc08368f1952949447a3196344a72c30e14660ae5b65
- scripts/make-image-rehearsal.py sha256 f6546bf0a91e1023bf7c9b82b9030190f845bf6260971ff0405631caae735045

## Limits

Seeds synthetic (no real PE tree/FD/manifest in workspace; inputs opaque
hashed/copied payloads), valid sizes capped small (winpe 40 MiB,
reh 9 MiB) vs production — exercised paths are presence/type/path/size
checks plus mtools/mkfs.fat population. Minimized set is
representative-per-signature (11 cases, FUZZ4/FUZZFIX3 precedent).
Known uncovered sibling: rehearsal post-build re-sha at :267 sits
outside any try — a mid-build change of inputs to unreadable/dir
during the build itself was not a FUZZ4 case and is not fixed here
(one root cause = one guard; snapshot side at :174-180 is fixed).
Winpe `pe_dir.rglob` count at :189 uses pathlib glob, which ignores
scandir errors (unreadable-dir cases in rerun stayed clean via the
staging try). Harness sequence: `--seed` writes flipped copy in
tmp/phase-fuzzfix4/, FAIL rc1 by design; remove scratch, then default
run PASSes (live-minimized + baselines, scratch auto-removed).

## Deliverables

FUZZFIX4-AUDIT.md (this file), scripts/test-fuzzfix4.py,
logs/phase-fuzzfix4-repro-prefix.log, logs/phase-fuzzfix4-repro-postfix.log,
logs/phase-fuzzfix4-baseline.log, logs/phase-fuzzfix4-run.log,
logs/phase-fuzzfix4-harness.log (seed rc1 + post-cleanup PASS appended),
fixed scripts/make-winpe-image.py + scripts/make-image-rehearsal.py.
Scratch tmp/phase-fuzzfix4/ removed (harness asserts absent).
Harness tokens: `violations_total=0`, `fuzz_cases_wall_s=27.1`,
`VERDICT NONE-FOUND`, live sha256 of both scripts.
