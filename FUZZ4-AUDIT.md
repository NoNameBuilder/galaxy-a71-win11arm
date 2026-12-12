# FUZZ4-AUDIT — Python-only mutational fuzz pass 4 on make-winpe-image.py + make-image-rehearsal.py (report only, no fixes)

Caps compliance: Python stdlib fuzzer only, host scripts via subprocess under
`nice -n 10`, per-case timeout 2s, fuzz_cases_wall_s=34.1, total_wall_s=36.2
(cases + minimization, limit 45s). No QEMU, Wine, unicorn, AFL, syzkaller,
emulator, build, or compile anywhere. The fuzzer subprocessed only the two
target scripts; those scripts spawn their own documented mtools/mkfs.fat host
tools internally (image formatting/population, not a build/compile). Scratch
only `tmp/phase-fuzz4/`, removed post-run (harness asserts absent). No git
ops. No target files modified; no real `out/` image ever written (all `--out`
and `--work-dir` targets inside scratch).

## Targets, contracts, seeds

1. `scripts/make-winpe-image.py --pe-dir DIR [--out IMG] [--size-mib N]
   [--esp-mib N] [--fd P] [--work-dir DIR]` — WinPE GPT image builder (ESP +
   `pe` FAT32 partitions, PE tree copied verbatim via mtools). Observed rc
   contract {0 OK, 1 FAIL, 2 argparse}. No real PE tree exists in this
   workspace, so the seed tree is synthetic and minimal (builder treats PE
   files as opaque sha256+mcopy payloads and only checks presence at the
   three REQUIRED paths): `EFI/Microsoft/Boot/bootmgfw.efi` 128B, BCD 128B,
   `sources/boot.wim` 128B, plus a 128B `fd.bin`. Smallest valid invocation
   per interface (interface minimums total>=40, ESP>=16, pe>=8):
   `--size-mib 40 --esp-mib 16`. Baseline (not counted): rc=0,
   out_bytes=41943040. Allocation drawn: bad_cli 12, content_badsize 10,
   size_pair 10, work_file 8, required_is_dir 6, missing_required 5,
   screen_file 5, fd_missing 4, pe_missing 4, pe_file 4, unreadable_file 4,
   work_parent_file 4, broken_symlink 3, broken_symlink_required 3,
   out_dir 3, empty_pe 2, extra_weird 2, lowercase 2, out_parent_file 2,
   unreadable_dir 2, content_length_lie 1, content_zero_span 1,
   deep_tree 1, fd_dir 1, work_inside_pe 1.
2. `scripts/make-image-rehearsal.py [--out IMG] [--fd P] [--manifest P]
   [--esp-mib N] [--win-mib N] [--work-dir DIR]` — rehearsal GPT/ESP image
   (not bootable, no ISO). Observed rc contract {0 OK, 1 FAIL, 2 argparse}.
   Defaults point at `out/SILICIUM_UEFI-windows3.fd` and
   `out/driver-manifest.json`, both absent in this tree, so seeds are
   synthetic in scratch: FD 128B, manifest 105B JSON-shaped text (both
   treated as opaque snapshot+copy payloads; manifest content is never
   parsed). Production sizes (512+256 MiB) are too large for the fuzz
   wall, so the smallest valid invocation used is `--esp-mib 8
   --win-mib 1` (8 MiB FAT32 accepted by mkfs.fat). Baseline (not
   counted): rc=0, out_bytes=9471488. Allocation drawn: bad_cli 24,
   size_pair 13, content_man 4, fd_dir 4, fd_missing 6, input_file 4,
   manifest_missing 4, readme_dir 5, same_path 5, work_parent_file 7,
   content_fd 3, fd_oversize 3, manifest_dir 3, out_dir 3,
   out_parent_file 3, work_file 3, manifest_unreadable 2, staged_fd_dir 2,
   fd_readme_name 1, fd_unreadable 1.

## Method / oracle

Deterministic RNG seed 20261215 (`random.Random(20261215)`). Mutation kinds:
bitflip, byteflip, truncate, insert, zero_span, length_lie (digit-run lies
incl. 4301-digit runs) on seed file contents; structural tree mutations
(missing/renamed/dir-instead-of-file required files, lowercase tree,
broken symlinks, unreadable files/dirs, weird/deep extra files); curated
path setups (input is a directory, work/out parents are regular files,
staged-tree file/dir collisions, `--work-dir` inside `--pe-dir`); size
lies (below-minimum, negative, zero, ESP>total, huge/Q-overflow,
4301-digit CLI ints); bad CLI values (unknown/missing/non-integer flags).
One component mutated per case, rest pristine seed. Oracle per case:
terminates ≤2s, rc in contract {0,1,2}, no `Traceback` in stderr,
stdout+stderr ≤ cap and produced files ≤ cap. Caps checked every case:
winpe_cap_bytes=67108864 reh_cap_bytes=67108864 stdout_cap_bytes=1000000.
Generator guard: valid-predicted sizes ≤64 MiB; larger lies are only in
ranges that fail the winpe size checks, fail argparse, or overflow GPT
`struct` Q packing inside the target's try block before file creation.
No hang (max dur winpe 0.502s, reh 0.402s), no oversize, no badrc: all 62
violations are why=traceback.

## Results

- winpe_cases=100 reh_cases=100 total_cases=200
- violations_winpe=30 violations_reh=32 violations_total=62
- rc_dist_winpe: rc=0x10, rc=1x78, rc=2x12. rc_dist_reh: rc=0x25, rc=1x51, rc=2x24.
- distinct_signatures=11 distinct_root_causes=11
- VERDICT VIOLATIONS-FOUND

Violations verbatim (stderr_head is first stderr line for every case:
`Traceback (most recent call last):`; full sig + tail in run log):

- case winpe#001 kind=work_inside_pe rc=1 why=traceback sig=make-winpe-image.py:199|RecursionError
- case winpe#002 kind=screen_file rc=1 why=traceback sig=make-winpe-image.py:198|NotADirectoryError
- case winpe#003 kind=broken_symlink rc=1 why=traceback sig=make-winpe-image.py:199|shutil.Error
- case reh#003 kind=readme_dir rc=1 why=traceback sig=make-image-rehearsal.py:185|IsADirectoryError
- case reh#004 kind=fd_unreadable rc=1 why=traceback sig=make-image-rehearsal.py:67|PermissionError
- case winpe#005 kind=work_file rc=1 why=traceback sig=make-winpe-image.py:193|FileExistsError
- case winpe#006 kind=work_file rc=1 why=traceback sig=make-winpe-image.py:193|FileExistsError
- case winpe#007 kind=broken_symlink rc=1 why=traceback sig=make-winpe-image.py:199|shutil.Error
- case reh#007 kind=work_parent_file rc=1 why=traceback sig=make-image-rehearsal.py:179|NotADirectoryError
- case winpe#009 kind=work_file rc=1 why=traceback sig=make-winpe-image.py:193|FileExistsError
- case winpe#010 kind=broken_symlink rc=1 why=traceback sig=make-winpe-image.py:199|shutil.Error
- case reh#011 kind=manifest_dir rc=1 why=traceback sig=make-image-rehearsal.py:67|IsADirectoryError
- case reh#014 kind=readme_dir rc=1 why=traceback sig=make-image-rehearsal.py:185|IsADirectoryError
- case winpe#015 kind=work_parent_file rc=1 why=traceback sig=make-winpe-image.py:193|NotADirectoryError
- case reh#015 kind=work_parent_file rc=1 why=traceback sig=make-image-rehearsal.py:179|NotADirectoryError
- case reh#016 kind=work_parent_file rc=1 why=traceback sig=make-image-rehearsal.py:179|NotADirectoryError
- case winpe#018 kind=work_file rc=1 why=traceback sig=make-winpe-image.py:193|FileExistsError
- case reh#022 kind=work_file rc=1 why=traceback sig=make-image-rehearsal.py:179|NotADirectoryError
- case winpe#023 kind=work_parent_file rc=1 why=traceback sig=make-winpe-image.py:193|NotADirectoryError
- case reh#025 kind=work_parent_file rc=1 why=traceback sig=make-image-rehearsal.py:179|NotADirectoryError
- case winpe#026 kind=broken_symlink_required rc=1 why=traceback sig=make-winpe-image.py:199|shutil.Error
- case winpe#027 kind=work_file rc=1 why=traceback sig=make-winpe-image.py:193|FileExistsError
- case winpe#028 kind=screen_file rc=1 why=traceback sig=make-winpe-image.py:198|NotADirectoryError
- case reh#033 kind=fd_dir rc=1 why=traceback sig=make-image-rehearsal.py:67|IsADirectoryError
- case winpe#034 kind=work_parent_file rc=1 why=traceback sig=make-winpe-image.py:193|NotADirectoryError
- case reh#034 kind=input_file rc=1 why=traceback sig=make-image-rehearsal.py:179|FileExistsError
- case reh#035 kind=out_parent_file rc=1 why=traceback sig=make-image-rehearsal.py:198|FileExistsError
- case reh#038 kind=manifest_unreadable rc=1 why=traceback sig=make-image-rehearsal.py:67|PermissionError
- case reh#040 kind=input_file rc=1 why=traceback sig=make-image-rehearsal.py:179|FileExistsError
- case winpe#041 kind=work_file rc=1 why=traceback sig=make-winpe-image.py:193|FileExistsError
- case winpe#043 kind=unreadable_dir rc=1 why=traceback sig=make-winpe-image.py:199|shutil.Error
- case winpe#044 kind=screen_file rc=1 why=traceback sig=make-winpe-image.py:198|NotADirectoryError
- case reh#049 kind=fd_dir rc=1 why=traceback sig=make-image-rehearsal.py:67|IsADirectoryError
- case winpe#050 kind=unreadable_file rc=1 why=traceback sig=make-winpe-image.py:199|shutil.Error
- case reh#050 kind=fd_dir rc=1 why=traceback sig=make-image-rehearsal.py:67|IsADirectoryError
- case winpe#052 kind=screen_file rc=1 why=traceback sig=make-winpe-image.py:198|NotADirectoryError
- case reh#054 kind=out_parent_file rc=1 why=traceback sig=make-image-rehearsal.py:198|FileExistsError
- case reh#056 kind=work_file rc=1 why=traceback sig=make-image-rehearsal.py:179|NotADirectoryError
- case winpe#058 kind=work_parent_file rc=1 why=traceback sig=make-winpe-image.py:193|NotADirectoryError
- case reh#059 kind=input_file rc=1 why=traceback sig=make-image-rehearsal.py:179|FileExistsError
- case winpe#060 kind=work_file rc=1 why=traceback sig=make-winpe-image.py:193|FileExistsError
- case reh#060 kind=readme_dir rc=1 why=traceback sig=make-image-rehearsal.py:185|IsADirectoryError
- case winpe#062 kind=broken_symlink_required rc=1 why=traceback sig=make-winpe-image.py:199|shutil.Error
- case reh#064 kind=work_parent_file rc=1 why=traceback sig=make-image-rehearsal.py:179|NotADirectoryError
- case reh#067 kind=readme_dir rc=1 why=traceback sig=make-image-rehearsal.py:185|IsADirectoryError
- case winpe#071 kind=unreadable_file rc=1 why=traceback sig=make-winpe-image.py:199|shutil.Error
- case winpe#073 kind=unreadable_file rc=1 why=traceback sig=make-winpe-image.py:199|shutil.Error
- case reh#075 kind=manifest_dir rc=1 why=traceback sig=make-image-rehearsal.py:67|IsADirectoryError
- case reh#076 kind=work_parent_file rc=1 why=traceback sig=make-image-rehearsal.py:179|NotADirectoryError
- case winpe#077 kind=unreadable_file rc=1 why=traceback sig=make-winpe-image.py:199|shutil.Error
- case reh#078 kind=input_file rc=1 why=traceback sig=make-image-rehearsal.py:179|FileExistsError
- case winpe#080 kind=unreadable_dir rc=1 why=traceback sig=make-winpe-image.py:199|shutil.Error
- case reh#080 kind=work_file rc=1 why=traceback sig=make-image-rehearsal.py:179|NotADirectoryError
- case reh#082 kind=work_parent_file rc=1 why=traceback sig=make-image-rehearsal.py:179|NotADirectoryError
- case reh#088 kind=fd_dir rc=1 why=traceback sig=make-image-rehearsal.py:67|IsADirectoryError
- case reh#090 kind=readme_dir rc=1 why=traceback sig=make-image-rehearsal.py:185|IsADirectoryError
- case reh#091 kind=manifest_unreadable rc=1 why=traceback sig=make-image-rehearsal.py:67|PermissionError
- case winpe#094 kind=screen_file rc=1 why=traceback sig=make-winpe-image.py:198|NotADirectoryError
- case winpe#095 kind=broken_symlink_required rc=1 why=traceback sig=make-winpe-image.py:199|shutil.Error
- case winpe#096 kind=work_file rc=1 why=traceback sig=make-winpe-image.py:193|FileExistsError
- case reh#096 kind=out_parent_file rc=1 why=traceback sig=make-image-rehearsal.py:198|FileExistsError
- case reh#099 kind=manifest_dir rc=1 why=traceback sig=make-image-rehearsal.py:67|IsADirectoryError

Root causes (count; representative tail verbatim in run/minimize logs):

- winpe-copytree (12): uncaught `shutil.copytree(pe_dir, screen)` at
  `scripts/make-winpe-image.py:199`, before the try block at line 235.
  Broken-symlink entries (extra link x3, required-file link x3),
  unreadable required files (x4) and an unreadable tree directory (x2)
  all raise `shutil.Error` aggregating the per-file OSError.
- winpe-copytree-self-recursion (1): `--work-dir` inside `--pe-dir` makes
  copytree recurse into its own staged tree (`work/pe-tree/work/...`).
  Tail: `RecursionError: maximum recursion depth exceeded` at
  `scripts/make-winpe-image.py:199` (winpe#001).
- winpe-workdir-mkdir (12): `work.mkdir(parents=True, exist_ok=True)` at
  `scripts/make-winpe-image.py:193` outside the try block —
  FileExistsError x8 when `--work-dir` is an existing regular file,
  NotADirectoryError x4 when its parent is a regular file.
- winpe-screen-rmtree (5): `shutil.rmtree(screen)` at
  `scripts/make-winpe-image.py:198` when `work/pe-tree` pre-exists as a
  regular file. Tail: `NotADirectoryError: [Errno 20] Not a directory:`.
- reh-input-sha256-dir (7): inputs are only `.exists()`-checked, then
  hashed at `scripts/make-image-rehearsal.py:174`; `open()` inside
  `sha256` at `scripts/make-image-rehearsal.py:67` raises
  IsADirectoryError when `--fd` (x4) or `--manifest` (x3) is a directory.
- reh-input-sha256-unreadable (3): same call chain
  (`scripts/make-image-rehearsal.py:67` via line 174) — PermissionError
  on chmod-0 FD (x1) / manifest (x2).
- reh-workinput-mkdir (14): `(work / "input").mkdir(parents=True,
  exist_ok=True)` at `scripts/make-image-rehearsal.py:179` outside the
  try block (line 200) — NotADirectoryError x10 (`--work-dir` is a file
  x3, its parent is a file x7), FileExistsError x4 (`work/input`
  pre-exists as a regular file).
- reh-readme-write (5): `readme.write_text(...)` at
  `scripts/make-image-rehearsal.py:185` when `work/input/README.txt`
  pre-exists as a directory — IsADirectoryError, outside the try block.
- reh-outparent-mkdir (3): `out.parent.mkdir(parents=True,
  exist_ok=True)` at `scripts/make-image-rehearsal.py:198` when the
  `--out` parent is a regular file — FileExistsError, also outside the
  try block (contrast winpe, whose identical line 261 sits inside its
  try and fails clean).

Non-violations of note: all path setups that land inside a target try
block fail clean rc=1 (winpe out-is-dir / out-parent-file caught at
lines 235-294; rehearsal out-is-dir caught at lines 200-247; rehearsal
oversize FD 2MiB into 1 MiB ESP caught from mcopy). Size lies fail
clean: winpe below-minimum/ESP-too-big pairs rc=1 at the size check,
4301-digit `--size-mib`/`--esp-mib` rc=2 via argparse; rehearsal esp=0
mkfs.fat failure rc=1 caught, negative and Q-overflow sizes rc=1 caught
at GPT entry packing inside the try, 4301-digit rc=2. Content mutations
are opaque on both targets (reh content_fd/content_man 7/7 rc=0; winpe
valid-CLI content 2/2 rc=0 — contents are only hashed/copied). Rehearsal
`--fd` == `--manifest` same path 5/5 rc=0 (copy2 onto itself succeeds;
staged FD ends up truncated/empty yet copied without error).
`staged_fd_dir` 2/2 rc=0 (copy2 into an existing directory copies
inside it). Winpe missing-required 5/5 and required-is-dir 6/6 clean
rc=1 naming the missing file; extra weird filenames 2/2 rc=0
(space/dash/unicode/long names handled by mtools); 30-level deep tree
rc=0; lowercase tree rc=0.

## Minimization

First case per root-cause group (frame|exc), 1 eval each including
verify (≤10 required; all reproduced with identical signature,
`logs/phase-fuzz4-minimize.log`). No file-content violations occurred,
so no truncation-minimized file hexes exist this pass; minimized hex =
space-joined argv after the script name, with the case's scratch setup
ops (regular-file blocker, pre-created directory, broken symlink,
chmod-0, work-inside-pe) described in the group text above. CLI hexes
carry absolute scratch paths by construction.

- MINIMIZED winpe#001 root=winpe-copytree-self-recursion kind=work_inside_pe bytes=272 evals=1
MINIMIZED_HEX winpe#001 2d2d70652d646972202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f77696e70652d3030312f7065202d2d6f7574202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f77696e70652d3030312f6f75742e696d67202d2d73697a652d6d6962203430202d2d6573702d6d6962203136202d2d776f726b2d646972202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f77696e70652d3030312f70652f776f726b
- MINIMIZED winpe#002 root=winpe-screen-rmtree kind=screen_file bytes=269 evals=1
MINIMIZED_HEX winpe#002 2d2d70652d646972202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f77696e70652d3030322f7065202d2d6f7574202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f77696e70652d3030322f6f75742e696d67202d2d73697a652d6d6962203430202d2d6573702d6d6962203136202d2d776f726b2d646972202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f77696e70652d3030322f776f726b
- MINIMIZED winpe#003 root=winpe-copytree kind=broken_symlink bytes=269 evals=1
MINIMIZED_HEX winpe#003 2d2d70652d646972202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f77696e70652d3030332f7065202d2d6f7574202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f77696e70652d3030332f6f75742e696d67202d2d73697a652d6d6962203430202d2d6573702d6d6962203136202d2d776f726b2d646972202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f77696e70652d3030332f776f726b
- MINIMIZED reh#003 root=reh-readme-write kind=readme_dir bytes=352 evals=1
MINIMIZED_HEX reh#003 2d2d6f7574202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f7265682d3030332f6f75742e696d67202d2d6664202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f7265682d3030332f696e2f736565642e6664202d2d6d616e6966657374202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f7265682d3030332f696e2f6d616e2e6a736f6e202d2d6573702d6d69622038202d2d77696e2d6d69622031202d2d776f726b2d646972202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f7265682d3030332f776f726b
- MINIMIZED reh#004 root=reh-input-sha256-unreadable kind=fd_unreadable bytes=352 evals=1
MINIMIZED_HEX reh#004 2d2d6f7574202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f7265682d3030342f6f75742e696d67202d2d6664202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f7265682d3030342f696e2f736565642e6664202d2d6d616e6966657374202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f7265682d3030342f696e2f6d616e2e6a736f6e202d2d6573702d6d69622038202d2d77696e2d6d69622031202d2d776f726b2d646972202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f7265682d3030342f776f726b
- MINIMIZED winpe#005 root=winpe-workdir-mkdir kind=work_file bytes=273 evals=1
MINIMIZED_HEX winpe#005 2d2d70652d646972202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f77696e70652d3030352f7065202d2d6f7574202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f77696e70652d3030352f6f75742e696d67202d2d73697a652d6d6962203430202d2d6573702d6d6962203136202d2d776f726b2d646972202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f77696e70652d3030352f776f726b66696c65
- MINIMIZED reh#007 root=reh-workinput-mkdir kind=work_parent_file bytes=360 evals=1
MINIMIZED_HEX reh#007 2d2d6f7574202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f7265682d3030372f6f75742e696d67202d2d6664202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f7265682d3030372f696e2f736565642e6664202d2d6d616e6966657374202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f7265682d3030372f696e2f6d616e2e6a736f6e202d2d6573702d6d69622038202d2d77696e2d6d69622031202d2d776f726b2d646972202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f7265682d3030372f626c6f636b65722f776f726b
- MINIMIZED reh#011 root=reh-input-sha256-dir kind=manifest_dir bytes=346 evals=1
MINIMIZED_HEX reh#011 2d2d6f7574202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f7265682d3031312f6f75742e696d67202d2d6664202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f7265682d3031312f696e2f736565642e6664202d2d6d616e6966657374202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f7265682d3031312f696e646972202d2d6573702d6d69622038202d2d77696e2d6d69622031202d2d776f726b2d646972202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f7265682d3031312f776f726b
- MINIMIZED winpe#015 root=winpe-workdir-mkdir kind=work_parent_file bytes=277 evals=1
MINIMIZED_HEX winpe#015 2d2d70652d646972202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f77696e70652d3031352f7065202d2d6f7574202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f77696e70652d3031352f6f75742e696d67202d2d73697a652d6d6962203430202d2d6573702d6d6962203136202d2d776f726b2d646972202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f77696e70652d3031352f626c6f636b65722f776f726b
- MINIMIZED reh#034 root=reh-workinput-mkdir kind=input_file bytes=352 evals=1
MINIMIZED_HEX reh#034 2d2d6f7574202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f7265682d3033342f6f75742e696d67202d2d6664202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f7265682d3033342f696e2f736565642e6664202d2d6d616e6966657374202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f7265682d3033342f696e2f6d616e2e6a736f6e202d2d6573702d6d69622038202d2d77696e2d6d69622031202d2d776f726b2d646972202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f7265682d3033342f776f726b
- MINIMIZED reh#035 root=reh-outparent-mkdir kind=out_parent_file bytes=360 evals=1
MINIMIZED_HEX reh#035 2d2d6f7574202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f7265682d3033352f626c6f636b65722f6f75742e696d67202d2d6664202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f7265682d3033352f696e2f736565642e6664202d2d6d616e6966657374202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f7265682d3033352f696e2f6d616e2e6a736f6e202d2d6573702d6d69622038202d2d77696e2d6d69622031202d2d776f726b2d646972202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a342f63617365732f7265682d3033352f776f726b

## Limits

Seeds are synthetic, not real geometry: no PE tree, FD, or
driver-manifest exists in this workspace, and both builders treat those
inputs as opaque hashed/copied payloads, so the exercised paths are the
presence/type/size/path checks plus mtools/mkfs.fat population — not
real Windows PE contents or production image sizes (winpe valid sizes
capped at 64 MiB by the generator guard, rehearsal ESP at 8–16 MiB vs
production 512 MiB; moderate-huge size lies that would create oversize
sparse images were excluded by the guard, leaving only fail-fast,
argparse-rejected, and Q-overflow lies). Valid-CLI content mutations
were few (winpe 2, rehearsal 7) because each success path costs
~0.3–0.5s under host load; the 10 winpe content_badsize cases exit at
the size check before file contents are read. Kinds with zero RNG draws
this pass (winpe bootaa_only, fd_valid, screen_symlink; rehearsal
same_basename, out_nested beyond baseline) are uncovered here.
Minimization is representative-per-group (FUZZ1–FUZZ3 precedent), one
verify eval per group, not per case; no file-content violation occurred,
so no truncation-minimized hexes exist. The work_inside_pe case builds
a ~1000-deep scratch tree before RecursionError (cleaned with the
scratch dir). A preliminary run at a heavier mix exceeded the 45s wall
and was discarded; all numbers above are from the final compliant run.
No coverage feedback, no grammar beyond the path/size specials above.

## Deliverables

`FUZZ4-AUDIT.md` (this file), `scripts/test-fuzz4.py`,
`logs/phase-fuzz4-run.log`, `logs/phase-fuzz4-minimize.log`,
`logs/phase-fuzz4-harness.log` (seed rc1 + post-cleanup PASS appended).
Harness tokens: `winpe_cases=100 reh_cases=100 total_cases=200`,
`violations_winpe=30 violations_reh=32 violations_total=62`,
`VERDICT VIOLATIONS-FOUND`.

