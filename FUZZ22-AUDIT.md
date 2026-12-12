# FUZZ22-AUDIT — fresh-seed Python-only fuzz of scripts/pack-bootimg.py (boot-image-header deep)

Caps compliance: LIGHT only, `nice -n 10`, per-case timeout 2s, fuzz case-wall
38.1s (≤45s; sum of per-case `dur_ms`, roundtrip repack invocations extra).
NO EMULATION/QEMU ever. NO builds (BootShim `make` branch unreachable: prebuilt
shim present in every Mu tree used). Synthetic FD payloads scratch-only
(≤4MiB written; larger sizes sparse `truncate` lies only, deleted per case).
NEVER wrote real `out/` imgs: every `--out`/`--work-dir` under scratch
`tmp/phase-fuzzfix22/cases/cNNN/` (deleted per case); real `out/` read-only
hash spots at start/end (`sentinel_unchanged=1`). Report+fix lane (fix in
FUZZFIX22-AUDIT.md).

## Target, hashes, interface

- `scripts/pack-bootimg.py` sha256 start (actual, == expected):
  `d57095fd35e75989a452451f036aea68aa5b577926cf1091f9fd08020533845a`.
  `scripts/flash-plan.py` sha256 `0009fe0fd5af7351ead7ff1e3615581c4628a96b1ca0defc4234d7aa0bd4a034`
  (read-only reference: `MAX_IMG_BYTES = 8*1024*1024  # known imgs <=1564672B`).
- CLI (pre-fix lines 49-64): `--fd --out --model --mu-src --work-dir
  --bootshim-bin --dtb --ramdisk --mkbootimg-py`. No page-size CLI: packer
  never passes `--pagesize`, so Mu `mkbootimg.py` default 2048 always applies
  (`choices=[2**i for i in range(11,15)]` in mkbootimg is unreachable via this
  packer; page-size lies 0/1/3/2048/2^31 are N/A here, stated).
- rc contract observed/quoted: 0 success (`pack-bootimg: OK`), 1 explicit
  `ERROR:` `sys.exit(1)`, 2 argparse / `fail_missing` / model-range /
  unsupported-param / work-dir-guard `sys.exit(2)`. Oracle rc ∈ {0,1,2}.
- Prior hardening re-checked (FUZZ2/FUZZFIX2): toml parse/missing-key/
  wrong-type guards, shim-short guard, workdir/outparent mkdir guards,
  FD-size equality (below), model range. Fresh seed re-verified all (below).

## Boot image header format (quoted, v1)

Packer delegates packing to Mu `mkbootimg.py --header_version 1` (defaults:
`pagesize 2048, base 0x10000000, kernel_offset 0x8000, ramdisk_offset
0x01000000, tags_offset 0x100`, os_version/patch 0, empty board/cmdline;
packer docstring lines 9-11). Header layout (mkbootimg `write_header`,
v1 branch): `magic 8s "ANDROID!"`, then u32 LE fields kernel_size,
kernel_addr, ramdisk_size, ramdisk_addr, second_size, second_addr,
tags_addr, page_size, header_version, os_version (offsets 8..47),
board 16s (48), cmdline 512s (64), id 32s = sha1(...) digest + 12 zero
bytes (576), extra_cmdline 1024s (608), recovery_dtbo_size u32 (1632),
recovery_dtbo_offset u64 (1636), header_size u32 = 1648 (1644, v1).
Padding rule (mkbootimg `pad_file`: `pad = (padding - (f.tell() &
(padding-1))) & (padding-1)` zero bytes): `pad_file(output, pagesize)`
after the 1648-byte header → 1 header page; `write_data` then writes
kernel, ramdisk, second, recovery_dtbo each `write_padded_file(...,
pagesize)`. Second/dtbo absent here, so total size rule validated in-lane:

    total = 2048 + ceil(kernel_size/2048)*2048 + ceil(ramdisk_size/2048)*2048

with zero padding in [1648,2048), after kernel, after ramdisk; no trailing
bytes beyond that rule. Expected field values: kernel_addr=0x10008000,
ramdisk_addr=0x11000000 (ramdisk>0 else 0), tags=0x10000100, second=0/0,
dtbo=0/0, page_size=2048, header_version=1, os_version=0, header_size=1648,
board/cmdline/extra all-zero, id = sha1(kernel || u32(kernel_size) ||
ramdisk || u32(ramdisk_size) || u32(0) || u32(0)).

Kernel construction (packer lines 211-219 pre-fix): kernel file =
`gzip(BootShim.bin || FD, compresslevel=9, mtime=0) || DTB`. Capacity rule
(pre-fix lines 154-157, the only size gate):

    if fd_src.stat().st_size != fd_size:
        print(f"ERROR: FD size ... != toml uefi_fd.size {fd_size}: ...")
        sys.exit(1)

i.e. FD size must exactly equal `a71.toml uefi_fd.size` (real value
0x300000 = 3145728). No truncation path exists (full `read_bytes`, kernel
size from mkbootimg `fstat`); oversize-vs-toml refuses rc1 — except the
hash-before-check ordering bug G3 below. FD *content* is opaque by design
(only size checked; gzip+mkbootimg treat it as bytes).

## Method

Deterministic RNG seed 20261234 (`random.Random(20261234)` for spec choices;
per-case content `Random(20261234+idx)`). 183 cases:

| cat | n | setup/expect |
|---|---|---|
| real_size_lie | 22 | real Mu toml (3145728), FD sizes 0,1,63,2048,3138560,3145727,3145729,4194304 + rng → rc1, no out |
| real_size_lie_sparse | 3 | sparse 100MiB / 512MiB / 2GiB vs real toml → rc1 |
| tiny_success | 52 | scratch Mu (toml `uefi_fd.size` + shim quads at offset 8 patched to FD size, DTB=first 64B of real a71.dtb, real 5B ramdisk/shim/mkbootimg), sizes 0..200000 (boundary 0,1,63,64,65,2047,2048,2049,4095,65536…) contents zeros/pattern/rand/ff/text → rc0 |
| tiny_success_big | 3 | matched 3138560 zeros, 3145728 zeros, 3145728 pattern → rc0 |
| tiny_mismatch | 14 | toml S vs FD S±1/±2048/+1000 → rc1 no out |
| garbage_matched | 12 | exact-size bitflip/ff/rand payloads → rc0 (opaque by design) |
| missing_dir_fd | 8 | missing, dir, empty arg, symlink→missing/dir, missing subpath, fifo, /dev/null → rc2 missing-list |
| self_overwrite_fd | 10 | `--out`==`--fd` aliases (direct, `./`, rel-vs-abs, `sub/../`, symlink-out, symlink-fd, hardlink, abs-vs-rel) + mismatch/missing controls |
| self_overwrite_other | 5 | `--out`==dtb/ramdisk/toml/mkbootimg/bootshim scratch-Mu inputs |
| out_semantics | 9 | missing parents, parent=file, parent chain via file, out=dir, out exists (sentinel), symlink→file/dir, empty out, mismatch+missing parent |
| cli_model | 20 | unknown flag, positional, missing value, `--model` -1/2/3/2^31-1/2^31/2^63-1/10^25/5000-digit/abc/1.5/01/1/0, dup flags, `--fd=` form, `-h` |
| toml_lie | 12 | header_version 0/2/99, fd_size str/float/negative, shim mismatch/short, shim-short+requires=false, model_count str, compression zip, append_dtb false |
| probe_oserror | 7 | chmod 000 FD/dtb/ramdisk/bootshim, preseeded work `inputs/a71.dtb` dir, preseeded work `a71-kernel` dir, `--bootshim-bin` dir |
| roundtrip | 6 | pack → extract embedded FD (FD12BUILD method: header parse, kernel at 2048, gzip member via zlib wbits=31, strip 464B shim prefix, DTB = gzip unused_data) → repack → identical fields+bytes |

Oracle per case: ≤2s; rc ∈ {0,1,2}; no `Traceback` in stderr (packer stdout/
stderr captured; mkbootimg child inherits stderr); no writes outside scratch
outs (sentinel real-file hashes before/after); no silent truncation.
Validation B per rc0 (96 rc0 packs validated pre-fix, 0 BAD-OUTPUT): every
header field vs expected above, id sha1, kernel gunzips EOL with unused_data
== DTB exactly, shim prefix byte-equal, embedded FD bytes == input FD sha,
ramdisk segment == input, all padding zero, total == formula, no trailing
garbage. Validation C: roundtrip 6/6 `rt_bytes_identical=1` (full-byte
idempotent, header fields included).

Log: `logs/phase-fuzzfix22-run-pre.log`.

## Results (pre-fix)

- total_cases=183, case_wall_s=38.1, rc_dist={0: 97, 1: 57, 2: 28, -99: 1}
- violations_total=20: SELF-OVERWRITE 13, TRACEBACK 6, TIMEOUT 1
- VERDICT VIOLATIONS-FOUND

### G1 SELF-OVERWRITE (13 cases: 114-121 FD aliases, 124-128 other inputs)

Minimized repro (pattern FD 4096B, tiny matched Mu):

    pack-bootimg.py --fd <F> --out <F> --mu-src <tiny-mu> --work-dir <scratch>

rc=0, valid img (total=6144, ksize=779) written — and `<F>` destroyed
(sha replaced by img sha). All alias forms collide: direct, `./in.fd`,
rel-vs-abs, `sub/../in.fd`, `--out` symlink→FD, `--fd` symlink→out-target,
hardlink (distinct path, same inode), abs-out vs rel-fd. Same class for
`--out` == dtb/ramdisk/a71.toml/mkbootimg.py/BootShim.bin scratch inputs
(cases 124-128): rc0, input file replaced by boot img. Root cause: no
same-file guard anywhere; inputs are fully copied/read before mkbootimg
writes `--out`, so pack succeeds while destroying the input the user named.
Controls behaved: direct_mismatch rc1 (size gate first), missing-FD
self-path rc2 (missing list).

### G2 TRACEBACK-OSError (6 cases: 170-175)

Unguarded `OSError` on copy/read/write paths outside the FUZZFIX2 guards:

- case 170 FD chmod 000: `sha256(fd_src)` pre-fix line 147 →
  `PermissionError: [Errno 13] Permission denied: '.../in.fd'`
- cases 171/172/173 dtb/ramdisk/BootShim chmod 000: unwrapped
  `shutil.copyfile` pre-fix lines 204/205/162 → same PermissionError tail.
- case 174 preseeded `work/inputs/a71.dtb` as directory: copyfile line 204 →
  `IsADirectoryError: [Errno 21] Is a directory: '.../work/inputs/a71.dtb'`
- case 175 preseeded `work/a71-kernel` as directory: `kernel.write_bytes`
  pre-fix line 219 → IsADirectoryError on `.../work/a71-kernel`.

All rc=1 with `Traceback` in stderr (oracle violation). Control 176
(`--bootshim-bin` dir, no Makefile in tiny Mu) rc2 clean via missing list.

### G3 TIMEOUT hash-before-size-check (1 case: 018)

Sparse FD 2147483648B vs real toml 3145728: killed at 2014ms (2s timeout).
Root cause: pre-fix line 147 `sha256(fd_src)` hashes the whole FD *before*
the line-154 size refusal, so a huge sparse lie is read in full before
refusal (512MiB sibling passed at 925ms; 100MiB at ~0.1s class). Refusal
itself is correct (rc1 by size) — only the ordering wastes unbounded reads.

### Non-violations (hardened classes re-verified)

FD size lies (incl 3138560 «FD-16B», 3145729, 0, 1, 4MiB) rc1 clean with no
out created — no SILENT-TRUNCATE anywhere (capacity rule above; 96/96 rc0
packs embedded==input). Tiny mismatches rc1. Garbage/truncated-content
payloads at exact size rc0 valid (FD content opaque by design, quoted).
Missing/dir/fifo//dev/null/empty FD rc2. `--out` parent missing → created
rc0; parent=file / chain-via-file rc1 clean (FUZZFIX2 guard); out=dir rc1;
out exists → overwritten rc0 (state: overwrite-always semantics);
out symlink→file rc0 follows link; empty `--out` rc1.
`--model`: -1/2/3/2147483647/2147483648/2^63-1/10^25/5000-digit/abc/1.5 all
rc2 clean (5000-digit hits Python int digit limit inside argparse → rc2, no
traceback); 01/1/0 rc0 valid; dup `--fd`/`--out` last-wins rc0; `-h` rc0
help. Toml lies: hv 0/2/99 rc2, fd_size str/float rc1, negative rc1,
shim mismatch rc1, shim 1B+requires=true rc1 (FUZZFIX2), shim 1B+
requires=false rc0 by design (check skipped), model_count/invalid-compression/
append_dtb rc2/rc1 per existing guards. Roundtrip pack-of-pack 6/6
byte-identical (sizes 0,1,2049,4096,65536,100000).

## Baselines (pre-fix, `logs/phase-fuzzfix22-baseline-pre.log`)

Params match FD12BUILD (packer defaults only `--fd/--out/--work-dir` given;
header v1, gzip mtime=0, pagesize 2048 via mkbootimg defaults):

| FD (3145728B) | img size | img sha256 | ksize |
|---|---|---|---|
| FD12 embedded FD extracted from `out/Mu-a71-boot12-fd12.img` (sha `853c87ce…bb9dd7`) | **1564672** | `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` (byte-identical repack of FD12BUILD img) | 1559137 |
| synthetic pattern (sha `ef9ae35e…241`) | 405504 | `4b2de899…6b2` | 401020 |
| synthetic zeros | 397312 | `a6d7331a…207` | 391559 |

Synthetic sizes differ from 1564672 only by gzip entropy of the chosen FD
content (formula/total validated exactly in-lane); the FD12BUILD img class
1564672 is reproduced byte-identically from its extracted FD.

## Limits

Tiny-Mu seed patches toml `uefi_fd.size` + shim quads (FUZZ2 method) so
varied FD sizes reach the pack path; DTB there is a 64B real slice (packer/
mkbootimg treat DTB as opaque appended bytes; full real DTB exercised in
real-Mu lies + baselines). Matched-huge FD (>toml) never generated per caps
(written payloads ≤4MiB; sparse huge are mismatch-only probes). BootShim
`make` build branch not exercised (no-build cap; prebuilt shim present).
Symlink-loop inputs not generated. `validation valid=1` count 96 lines
includes roundtrip first packs per runner accounting (97 rc0 − 1 help).

## Deliverables

`FUZZ22-AUDIT.md` (this file), `FUZZFIX22-AUDIT.md`, `scripts/test-fuzzfix22.py`,
`logs/phase-fuzzfix22-run-pre.log`, `logs/phase-fuzzfix22-baseline-pre.log`,
`logs/phase-fuzzfix22-run-post.log`, `logs/phase-fuzzfix22-baseline-post.log`,
`logs/phase-fuzzfix22-harness.log`, fixed `scripts/pack-bootimg.py`.
Tokens: `total_cases=183`, `violations_total=20`, `VERDICT VIOLATIONS-FOUND`.
