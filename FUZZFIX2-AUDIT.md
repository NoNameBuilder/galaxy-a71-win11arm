# FUZZFIX2-AUDIT — fixes for FUZZ2-found bugs in pack-bootimg.py + make-gpt.py

Caps compliance: Python stdlib only, host scripts via subprocess under
`nice -n 10`, per-case timeout 2s on rerun. No QEMU, Wine, unicorn, AFL,
syzkaller, emulator, build, or compile anywhere (only `py_compile` syntax
check of the two edited scripts, pycache removed). Scratch only
`tmp/phase-fuzzfix2/`, removed post-run (harness asserts absent). Fix
surface only: `scripts/pack-bootimg.py`, `scripts/make-gpt.py`, plus this
audit, `scripts/test-fuzzfix2.py`, and `logs/phase-fuzzfix2-*.log`.

VERDICT FIXED

## Repro (pre-fix, minimized FUZZ2 hex rebuilt in scratch)

Tiny seed identical to FUZZ2-AUDIT: real a71.toml with `uefi_fd.size
0x300000 -> 0x40`, real BootShim.bin 464B with quads at offset 8 patched
to (0x9FC00000, 0x40), DTB = first 64B of real a71.dtb, real 5B ramdisk,
real mkbootimg.py copy, FD = first 64B of real
`out/SILICIUM_UEFI-windows8.fd`. Each case = one FUZZ2 minimized hex
(MINIMIZED_HEX pack#018/012/006/064/069/075, gpt#014/007/011 from
FUZZ2-AUDIT.md, `tmp/phase-fuzz2` path prefix re-rooted to
`tmp/phase-fuzzfix2`). Pre-fix result (`logs/phase-fuzzfix2-repro-pre.log`):

- pack#018 pack-toml-parse rc=1 traceback=True
- pack#012 pack-toml-missing-key rc=1 traceback=True
- pack#006 pack-toml-wrong-type rc=1 traceback=True
- pack#064 pack-shim-short rc=1 traceback=True
- pack#069 pack-workdir-mkdir rc=1 traceback=True
- pack#075 pack-outparent-mkdir rc=1 traceback=True
- gpt#014 gpt-struct-entry rc=1 traceback=True
- gpt#007 gpt-out-open rc=1 traceback=True
- gpt#011 gpt-out-parent-mkdir rc=1 traceback=True
- mode=pre cases=9 tracebacks=9

All 9 representative groups reproduced with rc=1 + Traceback pre-fix.

## Root causes and fixes (exact final line ranges)

Pack style for all new guards: `ERROR: ...` on stderr, rc=1 (existing
rc=2 paths for missing files / model range / unsupported params unchanged).
GPT style: `SystemExit` message, rc=1 (matches existing too-small contract;
argparse rc=2 unchanged).

1. pack-toml-parse (was `scripts/pack-bootimg.py:105`): uncaught
   `tomllib.load`. Fix lines 107-113: copy+load wrapped in
   `except (tomllib.TOMLDecodeError, UnicodeDecodeError, OSError)` ->
   `ERROR: cannot parse a71.toml ...` rc1.
2. pack-toml-missing-key (was :106-109): uncaught cfg indexing. Fix lines
   114-124: all cfg accesses (incl. `cfg.get("boot_shim"/"status")`) wrapped
   in `except (KeyError, TypeError, AttributeError)` ->
   `ERROR: missing/invalid key in a71.toml ...` rc1. TypeError/AttributeError
   also covers non-dict section values (e.g. `uefi_fd = 1`).
3. pack-toml-wrong-type (was :114/:126): typed values used unvalidated
   (`{fd_base:#x}` on str, `model < model_count` on str). Fix lines 125-136:
   `_is_int` = `isinstance(v, int) and not isinstance(v, bool)` required for
   fd_base, fd_size, header_version, and model_count when present;
   `isinstance(..., str)` for kernel_compression, `isinstance(..., bool)`
   for append_dtb and requires_kernel_header. Violation ->
   `ERROR: wrong type in a71.toml ...` rc1, before any `#x` formatting,
   model-range compare, or `make` int()/hex() use.
4. pack-shim-short (was :161): `struct.unpack_from("<QQ", shim, 8)` on
   <24B shim. Fix lines 189-192: when `requires_khdr`, `len(shim) < 24` ->
   `ERROR: BootShim.bin too short for kernel header ...` rc1, before unpack.
5. pack-workdir-mkdir (was :97): `--work-dir` as existing regular file ->
   FileExistsError. Fix lines 97-103: `work.mkdir` and `inputs.mkdir`
   wrapped in `except OSError` -> `ERROR: cannot create work dir ...` rc1
   (covers FileExistsError/NotADirectoryError/PermissionError). Same guard
   applied to the BootShim build subdir at lines 168-172 (same class).
6. pack-outparent-mkdir (was :192): `--out` under a regular-file parent.
   Fix lines 224-228: `out.parent.mkdir` wrapped in `except OSError` ->
   `ERROR: cannot create output parent dir ...` rc1.
7. gpt-struct-entry (was `scripts/make-gpt.py:18` via :40-41): negative esp
   and >2^64-1 sector counts reached `struct.pack` Q. Fix lines 34-37
   (`esp_mib < 0` and `size_mib < 0` -> SystemExit rc1) and lines 44-45
   (`max(esp_last, win_first, win_last, total - 1) > 0xFFFFFFFFFFFFFFFF` ->
   `image too large` SystemExit rc1), both before `entry()` at lines 46-47.
   Choice on esp=0: NOT changed. esp=0 rc=0 kept, with inverted ESP entry
   [34,33] (FUZZ2 non-violation, no crash); only esp<0 is rejected.
8. gpt-out-open (was :47): `open(p, "wb")` on a directory. Fix lines 56-71:
   whole open/write block wrapped in `except (OSError, OverflowError)` ->
   `cannot write output ...` SystemExit rc1. OverflowError added after the
   first rerun attempt exposed it in this same write path
   (`f.truncate(total * SECTOR)` with size-mib 9007199254740992:
   `Python int too large to convert to C long`); IsADirectoryError is an
   OSError subclass and is covered.
9. gpt-out-parent-mkdir (was :46): `p.parent.mkdir` with regular-file
   parent. Fix lines 52-55: wrapped in `except OSError` ->
   `cannot create output parent dir ...` SystemExit rc1.

Legitimate-input behavior unchanged: guards only trigger on inputs that
previously raised Traceback or (for wrong-typed toml values that compared
equal, e.g. `header_version = true`) proceeded into a failing subprocess;
all baseline paths below produce identical outputs.

## Verification

| Check | Invocation / source | Result |
|---|---|---|
| Minimized post-fix (9 groups, FUZZ2 hex) | `logs/phase-fuzzfix2-repro-post.log` | all rc=1, no Traceback, mode=post cases=9 tracebacks=0 |
| FUZZ rerun, seed 20261213 | `logs/phase-fuzzfix2-rerun.log` | pack_cases=110 gpt_cases=110 total_cases=220, violations_pack=0 violations_gpt=0 violations_total=0, fuzz_wall_s=33.5 (pack_wall_s=24.2 gpt_wall_s=9.3) |
| Baseline real pack | `--fd out/SILICIUM_UEFI-windows8.fd` (default Mu src; --work-dir/--out redirected into scratch only) | rc=0, out_bytes=1519616 actual, `pack-bootimg: OK` (`logs/phase-fuzzfix2-baseline-pack-real.log`) |
| Baseline tiny pack | scratch seed mu/fd as in FUZZ2 | rc=0, tiny_out_bytes=6144 actual (`logs/phase-fuzzfix2-baseline-pack-tiny.log`) |
| Baseline GPT | `--size-mib 8 --esp-mib 1` | rc=0, gpt_out_bytes=8388608 actual |
| GPT esp=0 preserved | `--size-mib 8 --esp-mib 0` | rc=0, ESP=[34,33] inverted entry kept (choice stated in fix 7) |

Rerun details: same RNG seed 20261213 (`random.Random(20261213)`) and same
110+110 allocation as FUZZ2-AUDIT (pack fd22 toml22 shim22 dtb11 ramdisk11
cli22; gpt cli_value55 random_pair35 bad_cli/out_path20), oracle = rc in
{0,1,2}, no Traceback, output ≤ pack_cap_bytes=4194304 /
gpt_cap_bytes=67108864, timeout 2s. The original FUZZ2 fuzzer lived in
deleted scratch, so the rerun generator was reconstructed in scratch from
the FUZZ2-AUDIT method description (not a verbatim replay of the original
case stream). Exit-code dists actual: pack rc=0x52, rc=1x41, rc=2x17;
gpt rc=0x22, rc=1x75, rc=2x13. VERDICT NONE-FOUND on rerun.

## New script shas (verbatim)

- scripts/pack-bootimg.py sha256 d57095fd35e75989a452451f036aea68aa5b577926cf1091f9fd08020533845a
- scripts/make-gpt.py sha256 703006c05d3e121f4018a57ce48a404b1461d92832957f4a302c352a08bad6e0

## Deliverables

`FUZZFIX2-AUDIT.md` (this file), `scripts/test-fuzzfix2.py` (live harness:
parses FUZZ2 MINIMIZED_HEX, rebuilds the 9 cases in scratch, asserts clean
rc=1/no-Traceback + tiny/gpt baselines rc=0, checks audit/log/sha tokens,
internal seed flips, then removes scratch and asserts absent; `--seed`
writes flipped audit copy under scratch and FAILs rc1 by design),
`logs/phase-fuzzfix2-repro-pre.log`, `logs/phase-fuzzfix2-repro-post.log`,
`logs/phase-fuzzfix2-rerun.log`,
`logs/phase-fuzzfix2-baseline-pack-real.log`,
`logs/phase-fuzzfix2-baseline-pack-tiny.log`,
`logs/phase-fuzzfix2-harness.log`,
fixed `scripts/pack-bootimg.py`, fixed `scripts/make-gpt.py`.
Harness tokens: `pack_cases=110 gpt_cases=110 total_cases=220`,
`violations_pack=0 violations_gpt=0 violations_total=0`,
`mode=pre cases=9 tracebacks=9`, `mode=post cases=9 tracebacks=0`,
`VERDICT FIXED`, `out_bytes=1519616`, `tiny_out_bytes=6144`,
`gpt_out_bytes=8388608`, `fuzz_wall_s=33.5`.
