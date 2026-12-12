# FUZZ2-AUDIT — Python-only mutational fuzz pass 2 on pack-bootimg.py + make-gpt.py (report only, no fixes)

Caps compliance: Python stdlib fuzzer only, host scripts via subprocess under
`nice -n 10`, per-case timeout 2s, fuzz cases wall 30.1s, total_wall_s=33.3
(cases + minimization, limit 45s). No QEMU, Wine, unicorn, AFL, syzkaller,
emulator, build, or compile anywhere. Pack BootShim `make` path unreachable:
seed Mu tree carries a prebuilt BootShim.bin and no Makefile. Scratch only
`tmp/phase-fuzz2/`, removed post-run (harness asserts absent). No git ops.
No target files modified.

## Targets, contracts, seeds

1. `scripts/pack-bootimg.py [--fd FD] [--out OUT] [--model N] [--mu-src DIR]
   [--work-dir DIR] [--bootshim-bin P] [--dtb P] [--ramdisk P]
   [--mkbootimg-py P]` — packs BootShim+FD (gzip mtime=0) + DTB via Mu
   mkbootimg header v1, self-checks output magic/kernel_size. Observed rc
   contract {0 OK, 1 explicit ERROR, 2 argparse/missing/model/work-dir}.
   Baseline (real, not counted): `--fd out/SILICIUM_UEFI-windows8.fd` with
   default Mu src, rc=0, out_bytes=1519616, `pack-bootimg: OK` (run log
   `baseline_pack_real`). Fuzz seed (scratch Mu tree derived from real
   inputs): a71.toml real except `uefi_fd.size 0x300000 -> 0x40`; BootShim.bin
   real 464B with quads at offset 8 patched to (0x9FC00000, 0x40) to match;
   DTB = first 64B of real a71.dtb; ramdisk = real 5B; mkbootimg.py = real
   copy, never mutated; FD = first 64B of real
   `out/SILICIUM_UEFI-windows8.fd`. Baseline tiny rc=0, out_bytes=6144.
   Tiny seed keeps the same code paths (toml load/access, shim header check,
   gzip, mkbootimg, self-check) at ~0.15s/success-case instead of ~0.5s real.
   Allocation: fd 22, toml 22, shim 22, dtb 11, ramdisk 11, cli 22.
2. `scripts/make-gpt.py <out> --size-mib N [--esp-mib N]` — creates sparse
   GPT image (ESP + Windows), no input file; only CLI values and the out
   path are mutable surface. Observed rc contract {0 OK, 1 too-small
   SystemExit, 2 argparse}. Baseline (not counted): scratch
   `g.img --size-mib 8 --esp-mib 1`, rc=0, out_bytes=8388608.
   Allocation: curated cli_value 55, random_pair 35, bad_cli/out_path 20.
   Generator guard: valid-predicted sizes ≤64 MiB (cap); huge lies are in
   ranges whose sector counts overflow `struct` Q packing at entry()
   before any file is created, so no giant sparse outputs were produced.

## Method / oracle

Deterministic RNG seed 20261213 (`random.Random(20261213)`). Mutation kinds:
bitflip, byteflip, truncate, insert, zero_span, length_lie (u32/u64 field
lies in binary inputs; size/base/header_version/model_count lies and type
lies in toml), bad_cli (model/fd/mu-src/work-dir/out values, unknown/missing
flags, 4301-digit ints). One component mutated per case, rest pristine seed.
Oracle per case: terminates ≤2s, rc in contract {0,1,2}, no `Traceback` in
stderr, effective output file ≤ cap. Caps checked every case:
pack_cap_bytes=4194304 gpt_cap_bytes=67108864. No hang (max dur pack 607ms,
gpt 170ms), no oversize, no badrc: all 38 violations are why=traceback.

## Results

- pack_cases=110 gpt_cases=110 total_cases=220
- violations_pack=22 violations_gpt=16 violations_total=38
- rc_dist_pack: rc=0x51, rc=1x40, rc=2x19. rc_dist_gpt: rc=0x50, rc=1x48, rc=2x12.
- distinct_signatures=14 distinct_root_causes=9
- VERDICT VIOLATIONS-FOUND

Root-cause groups (count): pack-toml-parse 9, pack-toml-missing-key 6,
pack-toml-wrong-type 4, pack-shim-short 1, pack-workdir-mkdir 1,
pack-outparent-mkdir 1, gpt-struct-entry 12, gpt-out-open 3,
gpt-out-parent-mkdir 1. Full stderr heads (220 chars) in
`logs/phase-fuzz2-run.log`; full representative tracebacks in
`logs/phase-fuzz2-minimize.log`.

Violations verbatim (stderr_head shown to first line; full head in run log):

- case pack#006 kind=length_lie/type_lie rc=1 why=traceback sig=pack-bootimg.py:126|ValueError stderr_head='Traceback (most recent call last):'
- case pack#012 kind=truncate rc=1 why=traceback sig=pack-bootimg.py:108|KeyError stderr_head='Traceback (most recent call last):'
- case pack#016 kind=length_lie/type_lie rc=1 why=traceback sig=pack-bootimg.py:126|ValueError stderr_head='Traceback (most recent call last):'
- case pack#018 kind=zero_span rc=1 why=traceback sig=pack-bootimg.py:105|tomllib.TOMLDecodeError stderr_head='Traceback (most recent call last):'
- case pack#023 kind=length_lie/type_lie rc=1 why=traceback sig=pack-bootimg.py:114|TypeError stderr_head='Traceback (most recent call last):'
- case pack#024 kind=bitflip rc=1 why=traceback sig=pack-bootimg.py:105|UnicodeDecodeError stderr_head='Traceback (most recent call last):'
- case pack#026 kind=length_lie/type_lie rc=1 why=traceback sig=pack-bootimg.py:126|ValueError stderr_head='Traceback (most recent call last):'
- case pack#029 kind=truncate rc=1 why=traceback sig=pack-bootimg.py:106|KeyError stderr_head='Traceback (most recent call last):'
- case pack#032 kind=length_lie/type_lie rc=1 why=traceback sig=pack-bootimg.py:107|KeyError stderr_head='Traceback (most recent call last):'
- case pack#033 kind=bitflip rc=1 why=traceback sig=pack-bootimg.py:105|tomllib.TOMLDecodeError stderr_head='Traceback (most recent call last):'
- case pack#045 kind=length_lie/type_lie rc=1 why=traceback sig=pack-bootimg.py:106|KeyError stderr_head='Traceback (most recent call last):'
- case pack#047 kind=byteflip rc=1 why=traceback sig=pack-bootimg.py:105|tomllib.TOMLDecodeError stderr_head='Traceback (most recent call last):'
- case pack#051 kind=length_lie/type_lie rc=1 why=traceback sig=pack-bootimg.py:108|KeyError stderr_head='Traceback (most recent call last):'
- case pack#056 kind=bitflip rc=1 why=traceback sig=pack-bootimg.py:105|UnicodeDecodeError stderr_head='Traceback (most recent call last):'
- case pack#057 kind=length_lie/type_lie rc=1 why=traceback sig=pack-bootimg.py:109|KeyError stderr_head='Traceback (most recent call last):'
- case pack#064 kind=truncate rc=1 why=traceback sig=pack-bootimg.py:161|struct.error stderr_head='Traceback (most recent call last):'
- case pack#069 kind=bad_cli rc=1 why=traceback sig=pack-bootimg.py:97|FileExistsError stderr_head='Traceback (most recent call last):'
- case pack#071 kind=insert rc=1 why=traceback sig=pack-bootimg.py:105|UnicodeDecodeError stderr_head='Traceback (most recent call last):'
- case pack#075 kind=bad_cli rc=1 why=traceback sig=pack-bootimg.py:192|FileExistsError stderr_head='Traceback (most recent call last):'
- case pack#076 kind=truncate rc=1 why=traceback sig=pack-bootimg.py:105|tomllib.TOMLDecodeError stderr_head='Traceback (most recent call last):'
- case pack#097 kind=insert rc=1 why=traceback sig=pack-bootimg.py:105|UnicodeDecodeError stderr_head='Traceback (most recent call last):'
- case pack#110 kind=length_lie rc=1 why=traceback sig=pack-bootimg.py:105|UnicodeDecodeError stderr_head='Traceback (most recent call last):'
- case gpt#007 kind=bad_cli/out_path rc=1 why=traceback sig=make-gpt.py:47|IsADirectoryError stderr_head='Traceback (most recent call last):'
- case gpt#011 kind=bad_cli/out_path rc=1 why=traceback sig=make-gpt.py:46|FileExistsError stderr_head='Traceback (most recent call last):'
- case gpt#014 kind=cli_value rc=1 why=traceback sig=make-gpt.py:18|struct.error stderr_head='Traceback (most recent call last):'
- case gpt#015 kind=cli_value rc=1 why=traceback sig=make-gpt.py:18|struct.error stderr_head='Traceback (most recent call last):'
- case gpt#016 kind=bad_cli/out_path rc=1 why=traceback sig=make-gpt.py:47|IsADirectoryError stderr_head='Traceback (most recent call last):'
- case gpt#018 kind=cli_value rc=1 why=traceback sig=make-gpt.py:18|struct.error stderr_head='Traceback (most recent call last):'
- case gpt#022 kind=bad_cli/out_path rc=1 why=traceback sig=make-gpt.py:47|IsADirectoryError stderr_head='Traceback (most recent call last):'
- case gpt#043 kind=cli_value rc=1 why=traceback sig=make-gpt.py:18|struct.error stderr_head='Traceback (most recent call last):'
- case gpt#062 kind=random_pair rc=1 why=traceback sig=make-gpt.py:18|struct.error stderr_head='Traceback (most recent call last):'
- case gpt#075 kind=cli_value rc=1 why=traceback sig=make-gpt.py:18|struct.error stderr_head='Traceback (most recent call last):'
- case gpt#083 kind=cli_value rc=1 why=traceback sig=make-gpt.py:18|struct.error stderr_head='Traceback (most recent call last):'
- case gpt#086 kind=cli_value rc=1 why=traceback sig=make-gpt.py:18|struct.error stderr_head='Traceback (most recent call last):'
- case gpt#101 kind=cli_value rc=1 why=traceback sig=make-gpt.py:18|struct.error stderr_head='Traceback (most recent call last):'
- case gpt#102 kind=cli_value rc=1 why=traceback sig=make-gpt.py:18|struct.error stderr_head='Traceback (most recent call last):'
- case gpt#108 kind=cli_value rc=1 why=traceback sig=make-gpt.py:18|struct.error stderr_head='Traceback (most recent call last):'
- case gpt#110 kind=bad_cli/out_path rc=1 why=traceback sig=make-gpt.py:18|struct.error stderr_head='Traceback (most recent call last):'

Root causes (representative traceback tails verbatim):

- pack-toml-parse (pack#018, also UnicodeDecodeError cases): uncaught
  `tomllib.load` at `scripts/pack-bootimg.py:105`.
  Tail: `tomllib.TOMLDecodeError: Expected '=' after a key in a key/value pair (at line 24, column 19)`.
  Same call site raises UnicodeDecodeError on invalid-UTF-8 byte mutations.
- pack-toml-missing-key (pack#012): uncaught cfg indexing
  `scripts/pack-bootimg.py:106-109`. Tail: `KeyError: 'boot_image'`
  (line 108; truncated toml missing later sections/first keys hit 106/107/109).
- pack-toml-wrong-type (pack#006): typed values used unvalidated —
  `scripts/pack-bootimg.py:126` prints `{fd_base:#x}` / `{fd_size:#x}`.
  Tail: `ValueError: Unknown format code 'x' for object of type 'str'`
  (toml `size = "64"` / `base = "0x9FC00000"` / float size). Sibling case
  pack#023: `TypeError` at line 114 comparing int model against
  `model_count = "2"`.
- pack-shim-short (pack#064): `struct.unpack_from("<QQ", shim, 8)` at
  `scripts/pack-bootimg.py:161` needs ≥24 bytes when
  `requires_kernel_header` is true. Tail: `struct.error: unpack_from requires
  a buffer of at least 24 bytes for unpacking 16 bytes at offset 8 (actual
  buffer size is 16)`.
- pack-workdir-mkdir (pack#069): `--work-dir` naming an existing regular
  file reaches `work.mkdir(...)` at `scripts/pack-bootimg.py:97`.
  Tail: `FileExistsError: [Errno 17] File exists:` (scratch workfile path).
- pack-outparent-mkdir (pack#075): `--out` under a regular-file parent
  reaches `out.parent.mkdir(...)` at `scripts/pack-bootimg.py:192`.
  Tail: `FileExistsError: [Errno 17] File exists:` (scratch blocker path).
- gpt-struct-entry (gpt#014 huge size 99999999999999999999999999; gpt#083
  esp=-1 sibling): no range validation of `--size-mib`/`--esp-mib` before
  `entry()` packs first/last as unsigned Q at `scripts/make-gpt.py:18`
  (called lines 40-41). Negative esp (win_last>win_first passes the
  too-small check) and >2^64-1 sector counts both raise:
  `struct.error: 'Q' format requires 0 <= number <= 18446744073709551615`.
- gpt-out-open (gpt#007 outdir; siblings gpt#016 out="" and gpt#022 out="."):
  `open(p, "wb")` at `scripts/make-gpt.py:47`.
  Tail: `IsADirectoryError: [Errno 21] Is a directory:` (scratch outdir).
- gpt-out-parent-mkdir (gpt#011): `p.parent.mkdir(...)` at
  `scripts/make-gpt.py:46` with a regular-file parent.
  Tail: `FileExistsError: [Errno 17] File exists:` (scratch blocker).

Non-violations of note: pack FD byte flips at correct size rc=0 (FD content
only size-checked vs toml, then gzip+mkbootimg opaque); FD truncate/insert
rc=1 clean size mismatch; `--out` existing directory rc=1 clean (mkbootimg
fails without traceback, pack prints ERROR); 4301-digit `--model` /
`--size-mib` rc=2 clean via argparse; toml header_version=2,
kernel_compression="zip", append_dtb=false, model_count=0/-1 rc=2 clean;
make-gpt too-small pairs rc=1 clean SystemExit, esp=0 rc=0 with inverted
ESP entry [34,33] (no validation, but no crash).

## Minimization

First case per root-cause group, ≤5 evals including verify (≤10 required):
file cases tried truncations 1/2, 1/4, 1/20 (min 1B) of the mutated file
keeping same group signature; CLI cases tried relative-path / short-path /
canonical-value argv forms. All minimized cases re-verified viol=True rc=1
(`logs/phase-fuzz2-minimize.log`). File hex = mutated input file bytes
(role in parentheses); CLI hex = space-joined argv after the script name.

- MINIMIZED pack#018 group=pack-toml-parse role=toml bytes=89
MINIMIZED_HEX pack#018 230a2320446576696365205374617475730a230a5b7374617475735d0a6d6f64656c5f636f756e74203d20320a0a230a2320426f6f74205368696d20436f6e666967730a230a5b626f6f745f7368696d5d0a72657175697265
- MINIMIZED pack#012 group=pack-toml-missing-key role=toml bytes=9
MINIMIZED_HEX pack#012 230a23204465766963
- MINIMIZED pack#006 group=pack-toml-wrong-type role=toml bytes=356
MINIMIZED_HEX pack#006 230a2320446576696365205374617475730a230a5b7374617475735d0a6d6f64656c5f636f756e74203d20320a0a230a2320426f6f74205368696d20436f6e666967730a230a5b626f6f745f7368696d5d0a72657175697265735f6b65726e656c5f686561646572203d20747275650a0a230a23205545464920464420436f6e666967730a230a5b756566695f66645d0a62617365203d20307839464330303030300a73697a65203d20223634220a0a230a2320416e64726f696420426f6f7420496d616765204b65726e656c20436f6e666967730a230a5b626f6f745f696d6167655f6b65726e656c5d0a6b65726e656c5f636f6d7072657373696f6e203d2022677a6970220a617070656e645f6474622020202020202020203d20747275650a0a230a2320416e64726f696420426f6f7420496d61676520436f6e666967730a230a5b626f6f745f696d6167655d0a6865616465725f76657273696f6e203d20310a
- MINIMIZED pack#064 group=pack-shim-short role=shim bytes=1
MINIMIZED_HEX pack#064 81
- MINIMIZED pack#069 group=pack-workdir-mkdir args=['--fd', 'tmp/phase-fuzz2/pack/seed.fd', '--mu-src', 'tmp/phase-fuzz2/pack/mu', '--work-dir', 'tmp/phase-fuzz2/pack/workfile', '--out', 'tmp/phase-fuzz2/pack/out.img'] bytes=142
MINIMIZED_HEX pack#069 2d2d666420746d702f70686173652d66757a7a322f7061636b2f736565642e6664202d2d6d752d73726320746d702f70686173652d66757a7a322f7061636b2f6d75202d2d776f726b2d64697220746d702f70686173652d66757a7a322f7061636b2f776f726b66696c65202d2d6f757420746d702f70686173652d66757a7a322f7061636b2f6f75742e696d67
- MINIMIZED pack#075 group=pack-outparent-mkdir args=['--fd', 'tmp/phase-fuzz2/pack/seed.fd', '--mu-src', 'tmp/phase-fuzz2/pack/mu', '--work-dir', 'tmp/phase-fuzz2/pack/work', '--out', 'tmp/phase-fuzz2/pack/blocker/out.img'] bytes=146
MINIMIZED_HEX pack#075 2d2d666420746d702f70686173652d66757a7a322f7061636b2f736565642e6664202d2d6d752d73726320746d702f70686173652d66757a7a322f7061636b2f6d75202d2d776f726b2d64697220746d702f70686173652d66757a7a322f7061636b2f776f726b202d2d6f757420746d702f70686173652d66757a7a322f7061636b2f626c6f636b65722f6f75742e696d67
- MINIMIZED gpt#014 group=gpt-struct-entry args=['tmp/phase-fuzz2/gpt/m.img', '--size-mib', '8', '--esp-mib', '-1'] bytes=51
MINIMIZED_HEX gpt#014 746d702f70686173652d66757a7a322f6770742f6d2e696d67202d2d73697a652d6d69622038202d2d6573702d6d6962202d31
- MINIMIZED gpt#007 group=gpt-out-open args=['tmp/phase-fuzz2/gpt/outdir', '--size-mib', '8', '--esp-mib', '1'] bytes=51
MINIMIZED_HEX gpt#007 746d702f70686173652d66757a7a322f6770742f6f7574646972202d2d73697a652d6d69622038202d2d6573702d6d69622031
- MINIMIZED gpt#011 group=gpt-out-parent-mkdir args=['tmp/phase-fuzz2/gpt/blocker/out.img', '--size-mib', '8', '--esp-mib', '1'] bytes=60
MINIMIZED_HEX gpt#011 746d702f70686173652d66757a7a322f6770742f626c6f636b65722f6f75742e696d67202d2d73697a652d6d69622038202d2d6573702d6d69622031

Minimized shapes: pack#012 hex decodes to `#\n# Devic` (valid empty-ish
toml -> KeyError at first cfg access); pack#064 hex `81` is a 1-byte shim
(<24B header check); pack#006 is the full tiny toml carrying `size = "64"`.

## Limits

Tiny pack seed is derived, not real geometry: toml size and shim quads
patched to 0x40, DTB is a 64B head slice (pack treats DTB/FD/ramdisk as
opaque bytes, so paths exercised are the toml/shim checks + gzip +
mkbootimg + self-check; real-geometry pack verified once as baseline).
mkbootimg.py itself never mutated (external Mu helper; pack surfaces its
failure as clean rc=1). GPT valid-predicted sizes capped at 64 MiB by
generator guard; huge-success middle range (e.g. 100 GiB sparse request)
not exercised — overflow lies crash at entry() before file creation.
14 frame|exc signatures grouped into 9 root causes by call site/mechanism;
minimization is representative-per-group (FUZZ1 precedent), not per case.
No coverage feedback, no grammar beyond toml/CLI specials. Wall times are
host-load dependent (host load >13 from parallel lanes during run).

## Deliverables

`FUZZ2-AUDIT.md` (this file), `scripts/test-fuzz2.py`,
`logs/phase-fuzz2-run.log`, `logs/phase-fuzz2-minimize.log`,
`logs/phase-fuzz2-harness.log` (seed rc1 + post-cleanup PASS appended).
Harness tokens: `pack_cases=110 gpt_cases=110 total_cases=220`,
`violations_pack=22 violations_gpt=16 violations_total=38`,
`VERDICT VIOLATIONS-FOUND`.
