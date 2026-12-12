# FUZZFIX22-AUDIT — fixes for FUZZ22-found bugs in scripts/pack-bootimg.py

Caps compliance: LIGHT only, `nice -n 10`, per-case timeout 2s. NO
EMULATION/QEMU ever. NO builds. Scratch only `tmp/phase-fuzzfix22/`
(per-case dirs deleted in-runner; whole scratch removed by harness at end,
verified absent). Real `out/` read-only (hash spots unchanged). Fix surface:
`scripts/pack-bootimg.py` only, plus this audit, `FUZZ22-AUDIT.md`,
`scripts/test-fuzzfix22.py`, `logs/phase-fuzzfix22-*.log`.

VERDICT FIXED

## Shas

- start: `d57095fd35e75989a452451f036aea68aa5b577926cf1091f9fd08020533845a`
- end (fixed `scripts/pack-bootimg.py`):
  `a024c9fa1476e9c0047d72d6c3f6793104a37944252caa460a0733c5cdbabe91`

## Fixes (exact final line ranges, 292 lines total)

Style matches existing guards: `ERROR: ...` stderr, rc1.

1. **G1 SELF-OVERWRITE** (FUZZ22 cases 114-121, 124-128): lines 83-106,
   inserted after FD auto-choice, before any write (workdir creation and
   missing-list). `--out` resolved against cwd, canonicalized with
   `Path.resolve()` (catches absolute/relative, `./`, `sub/../`, symlink in
   either direction); compared against resolved `fd_src, toml_src, dtb_src,
   ramdisk_src, mkbootimg_src, bootshim_prebuilt`. Hardlink belt: when
   paths differ, `(st_dev, st_ino)` equality refuses too (FUZZFIX5 pattern).
   Symlink-loop resolve errors (`RuntimeError`) fall back to raw path.
   Refusal verbatim: `ERROR: --out is the same file as input {inp}:
   {out_resolved}; refusing to overwrite input`, rc1. Runs before the
   missing check, so `--out`==missing-FD also refuses rc1 (was rc2).
2. **G3 TIMEOUT hash-before-size** (case 018): lines 172-181. The toml
   equality check (`fd_src.stat().st_size != fd_size` → rc1, quoted in
   FUZZ22-AUDIT) moved *before* `sha256(fd_src)`; the hash is now wrapped:
   `ERROR: cannot read FD {fd_src}: {e}` rc1 on `OSError`. Sparse 2GiB lie:
   2014ms-timeout → rc1 in 200ms (post log case 018).
3. **G2 TRACEBACK-OSError** (cases 170-175): three `except OSError` → rc1
   guards mirroring the FUZZFIX2 copy/mkdir style:
   - lines 190-195 prebuilt BootShim copyfile (`cannot copy BootShim.bin`);
   - lines 237-243 dtb/ramdisk/mkbootimg copyfiles (`cannot copy pack inputs`);
   - lines 252-260 combined/gzip/kernel blob build (`cannot build kernel
     blob in {work}`), covering preseeded-dir writes at the former
     lines 213/215/219.
   FD chmod-000 is covered by fix 2's hash guard (first read of FD).
   Guards trigger only on inputs that previously raised Traceback; all
   legitimate paths byte-identical (baselines below).

## Rerun (same seed 20261234, `logs/phase-fuzzfix22-run-post.log`)

| metric | pre-fix | post-fix |
|---|---|---|
| total_cases | 183 | 183 |
| case_wall_s (sum dur_ms) | 38.1 | 41.9 |
| max dur | 2014ms (TIMEOUT) | 520ms |
| rc_dist | {0:97, 1:57, 2:28, -99:1} | {0:84, 1:72, 2:27} |
| violations_total | 20 | 0 |
| VERDICT | VIOLATIONS-FOUND | NONE-FOUND |

Spot rows post-fix (`logs/phase-fuzzfix22-run-post.log`): cases 114-121
(FD aliases incl hardlink) rc1, input sha unchanged; 122 mismatch rc1;
123 missing-self rc1; 124-128 other-input aliases rc1; 170-175 probes rc1
tb=0; 176 rc2; 018 sparse 2GiB rc1 200ms, 017 512MiB rc1 102ms, 016 100MiB
rc1 79ms. Validation B post-fix: 83 rc0 packs `valid=1` (84 rc0 − 1 help),
0 BAD-OUTPUT; roundtrip 6/6 byte-identical. Sentinel real files unchanged
(`sentinel_unchanged=1` both runs).

## Baselines (post-fix, `logs/phase-fuzzfix22-baseline-post.log`)

Identical to pre-fix (guards do not affect legitimate packs):

| FD 3145728B | img | sha256 |
|---|---|---|
| FD12-extracted FD | 1564672 | `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` |
| synthetic pattern | 405504 | `4b2de89939213424a3d77c3a859ac55582e5b90100ad93ed984d9381b568a6b2` |
| embedded==FD | PASS (in-lane validation, gunzip+shim strip) | — |

## Harness

`scripts/test-fuzzfix22.py` (stdlib, `nice -n 10`): live spots in scratch —
valid tiny pack with independent header parse + embedded==FD
(`VALID_PACK_EMBEDDED_EQ_FD=PASS`), oversize FD 4097-vs-toml-4096 refuse
(`OVERSIZE_REFUSE=PASS`, rc1, no Traceback, no out), self-overwrite direct +
hardlink refuse with FD sha unchanged (`SELF_OVERWRITE_REFUSE=PASS`),
audit/log/sha token checks, sentinel `out/` hash spots. `--seed` flips one
byte of the expected FD before embedded comparison → FAIL rc1 with
`SEED_FLIP_TOKEN=FLIPPED` by design. Harness removes scratch and asserts
absent before exiting (`SCRATCH_ABSENT=PASS`); post-cleanup rerun PASS.
Log: `logs/phase-fuzzfix22-harness.log` (seed rc1 + PASS appended).

## Deliverables

`FUZZ22-AUDIT.md`, `FUZZFIX22-AUDIT.md` (this file),
`scripts/test-fuzzfix22.py`, `logs/phase-fuzzfix22-run-pre.log`,
`logs/phase-fuzzfix22-baseline-pre.log`, `logs/phase-fuzzfix22-run-post.log`,
`logs/phase-fuzzfix22-baseline-post.log`, `logs/phase-fuzzfix22-harness.log`,
fixed `scripts/pack-bootimg.py`.
Tokens: `violations_total=20` (pre), `violations_total=0` (post),
`VERDICT NONE-FOUND`, `img size=1564672`, end sha
`a024c9fa1476e9c0047d72d6c3f6793104a37944252caa460a0733c5cdbabe91`.
