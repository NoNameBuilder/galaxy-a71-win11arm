# FUZZFIX3-AUDIT — minimal fixes for FUZZ3-found tracebacks in stage-drivers.py + extract-stock-drivers.py

Caps compliance: Python stdlib only, `nice -n 10`, ≤60s per run, LIGHT only.
No QEMU/Wine/unicorn/AFL/syzkaller, no builds/compiles. Scratch only
`tmp/phase-fuzzfix3/` (removed post-run; harness asserts absent). Real
`vendor/` tree never modified — seeds are scratch copies/synthesized per
FUZZ3 method. FUZZ3 baseline reference: stage scratch baseline rc0 13 INFs
patched + `--verify` rc0 VERIFY PASS 13; extract synthetic baseline rc0
extracted 42 missing 0. Stage seed rebuilt per FUZZ3 method (patch hunks
reversed in decoded UTF-16LE text): `git apply -R` on vendor copies fails
for mcfg (later vendor fixes diverged inside its hunks), so each INF was
synthesized from its patch pre-image (context + removed lines, padded to
hunk line numbers; the 13 targets are disjoint across the 6 patches).
Extract seed rebuilt as FUZZ3 synthetic FV (65544B, `_FVH`@0x28, length@0x20,
header_len 56, ext 0, 42 drivers + 3 raw files, gzip-wrapped).

## Repro (pre-fix, minimized FUZZ3 hex, logs/phase-fuzzfix3-repro-prefix.log)

All 11 root groups confirmed `rc=1 traceback=True`, baselines rc0 clean:

| case | group | pre-fix |
|---|---|---|
| verify-parse `ff` (stage#004) | verify-manifest-parse | rc=1 Traceback |
| verify-shape `[]` (stage#013) | verify-manifest-shape | rc=1 Traceback (AttributeError :615) |
| verify entry missing sha256_after (stage#046 shape) | verify-manifest-shape | rc=1 Traceback (KeyError :636) |
| inf-decode `fffe3b` (stage#018) | stage-inf-decode | rc=1 Traceback (stage:119) |
| dsdt-hrv 4301-digit (stage#035) | stage-dsdt-hrv-int | rc=1 Traceback (stage:275) |
| dsdt is dir (stage#053 cli6) | stage-dsdt-dir-read | rc=1 Traceback |
| manifest is dir (stage#062 cli7) | stage-manifest-dir-write | rc=1 Traceback |
| manifest parent is file (stage#067 cli8) | stage-manifest-parent-mkdir | rc=1 Traceback |
| out is file (stage#080 cli12) | stage-out-rmtree-file | rc=1 Traceback |
| image missing / is dir (extract#042/#025) | ext-image-open | rc=1 Traceback |
| out is file / parent is file (extract#026/#009) | ext-out-mkdir | rc=1 Traceback |
| innerfv short gzip (extract#096) | ext-innerfv-unpack | rc=1 Traceback (extract:119) |

## Fixes per group (post-fix line numbers; clean FAIL/SystemExit rc1, legitimate behavior identical)

`scripts/stage-drivers.py`:

- verify-manifest-parse (was :614): try/except `(OSError, UnicodeDecodeError, ValueError)` around read+`json.loads` at :653-657 → print `VERIFY FAIL: manifest unparseable ...`, return 1. Covers invalid UTF-8, truncated JSON, 4301-digit int ValueError.
- verify-manifest-shape (was :615/:636): shape validation at :658-663 (manifest dict; `infs` list; every entry dict with str `path`) → `VERIFY FAIL: manifest bad shape`, return 1. At :684-685 `entries[rel].get("sha256_after")`/`.get("size")` → missing keys become HASH-MISMATCH bad row, rc1, no KeyError.
- stage-inf-decode (was :119): both UTF-16 branches of `decode_inf` wrapped at :119-122 and :126-129 → `SystemExit("FAIL: INF utf-16 decode failed: ...")` rc1. Also covers the manifest-scan decode at the staging loop.
- stage-dsdt-hrv-int (was :275, sibling :281): new `_hrv_int` at :283-287 catches ValueError (digit limit) → returns None (device `hrv: null`); call sites :293, :299. Stage then succeeds rc0 with the undecodable _HRV ignored.
- stage-dsdt-dir-read (was :286): `parse_dsdt` read wrapped :304-307 → `SystemExit("FAIL: cannot read DSDT ...")` on OSError.
- stage-manifest-dir-write (was :592) + stage-manifest-parent-mkdir (was :591): single try at :627-631 around parent mkdir + write_text → `SystemExit("FAIL: cannot write manifest ...")` on OSError.
- stage-out-rmtree-file (was :457): `fresh_tree` at :481-494 — inside `tmp/` only (outside-tmp guard unchanged): dir → rmtree, file/symlink → unlink, OSError → clean FAIL; mkdir also OSError-wrapped. Decision: unlink handled (staging proceeds rc0), not an error.
- Same-pattern siblings (state): `apply_patch` decoded-work cleanup :183-187 (file/symlink → unlink instead of rmtree); `ensure_pristine` src-parent mkdir :455-457 OSError → clean FAIL.

`scripts/extract-stock-drivers.py`:

- ext-innerfv-unpack (was :119): bounds check BEFORE `unpack_from` at :119 — `base >= 0 and base + 0x28 <= len(out)` gates the length read at :120; short payloads fall through to `no DXE firmware volume found` rc1.
- Sibling `files()` ext-unpack (was :130, noted in FUZZ3 limits): FIXED at :129-134 — `len(fv) < 0x36` → return (no files); `ext and ext + 20 > len(fv)` → return, before the `ext + 16` unpack at :135.
- ext-image-open (was :160): read wrapped :165-168 → `sys.exit("FAIL: cannot read image ...")` rc1.
- ext-out-mkdir (was :162): mkdir wrapped :170-173 → `sys.exit("FAIL: cannot create out dir ...")` rc1.

## Verification (logs/phase-fuzzfix3-repro-postfix.log, logs/phase-fuzzfix3-run.log)

| check | result |
|---|---|
| minimized cases post-fix | all 11 groups clean: rc1 no Traceback (verify-parse/shape/entry, inf-decode, dsdt-dir, manifest-dir/parent, ext-image x2, ext-out x2, ext-innerfv); dsdt-hrv rc0 no Traceback; out-is-file rc0 (unlink+recreate) no Traceback |
| FUZZ3 mutation rerun, RNG seed 20261214, 200 cases | stage_cases=100 extract_cases=100 total_cases=200 violations_stage=0 violations_extract=0 violations_total=0, fuzz_cases_wall_s=27.6 (≤45s), VERDICT NONE-FOUND; rc_dist stage {0:39, 1:55, 2:6}, extract {0:7, 1:93} |
| baseline stage (scratch seed) | rc0, `staged 13 INFs (13 patched)` |
| baseline verify | rc0, VERIFY PASS: 13 INFs match hashes |
| baseline extract (synthetic) | rc0, extracted 42 drivers, missing 0: none |

Rerun uses the FUZZ3 allocation (stage: verify_manifest 30, verify_inf 10,
stage_inf 20, stage_dsdt 15, stage_extra 10, stage_cli 15; extract:
image_gz 35, fv_structured 35, garbage 15, bad_path 15) and mutation kinds
(bitflip/byteflip/truncate/insert/insert_token/zero_span/length_lie,
manifest_huge_int/manifest_type_lie, dsdt_hrv_huge, FV structured lies,
curated CLI/bad-path variants) with `random.Random(20261214)`; oracle =
≤2s, rc in contract, no Traceback. Original FUZZ3 fuzzer lived in scratch
and was not delivered, so per-case streams are reconstructed, anchored by
the minimized hex cases above (all clean post-fix, all Traceback pre-fix).

## New script sha256 (supersedes stage pin 7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39; push lanes update)

- scripts/stage-drivers.py sha256 9d873d38645b322852cace8ef5da89005771c56230ccffe4cb45bbe6493e7bc5
- scripts/extract-stock-drivers.py sha256 c437d61a6c55d35d981f9087e33945dfe11641cb1eae6659f4673e691dc50916

## Deliverables

FUZZFIX3-AUDIT.md (this file), scripts/test-fuzzfix3.py,
logs/phase-fuzzfix3-repro-prefix.log, logs/phase-fuzzfix3-repro-postfix.log,
logs/phase-fuzzfix3-run.log, logs/phase-fuzzfix3-harness.log (seed rc1 +
post-cleanup PASS appended), fixed scripts/stage-drivers.py +
scripts/extract-stock-drivers.py. Scratch tmp/phase-fuzzfix3/ removed
(harness asserts absent). Harness tokens: `violations_total=0`,
`fuzz_cases_wall_s=27.6`, `VERDICT NONE-FOUND`, live sha256 of both scripts.
