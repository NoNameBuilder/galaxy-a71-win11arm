# FUZZFIX25-AUDIT — minimal fixes for FUZZ25 alias/fifo/size violations in make-winpe-image.py + make-image-rehearsal.py

Caps compliance: Python stdlib only, `nice -n 10`, LIGHT only, no
QEMU/Wine/unicorn/AFL/syzkaller, no builds/compiles. Scratch only
`tmp/phase-fuzzfix25/` (removed post-run; harness asserts absent). No real
`out/` image ever written — every `--out`/`--work-dir` in scratch; real
`out/a71-winpe.img` stat spot unchanged in every run log
(`realout unchanged=True size=1677721600`). Sparse test sizes ≤64MiB.
Method/oracle per FUZZ25-AUDIT (seed 20261237, 100 cases/target).

## Targets / contracts / seeds

1. `scripts/make-winpe-image.py` — pre-fix sha256
   `61d55170d74d03366d2fcc08368f1952949447a3196344a72c30e14660ae5b65`;
   smallest valid `--size-mib 40 --esp-mib 16`, baseline rc0 size=41943040.
2. `scripts/make-image-rehearsal.py` — pre-fix sha256
   `f6546bf0a91e1023bf7c9b82b9030190f845bf6260971ff0405631caae735045`;
   smallest valid `--esp-mib 8 --win-mib 1`, baseline rc0 size=9471488.
   (`make-image-rehearsal.py` is the target; `rehearse-*.py` scripts are
   different files and untouched.)

Post-fix rc contract both scripts: {0 OK, 1 FAIL}; `--help` stays rc0.

## Pre-fix violations (FUZZ25-AUDIT; diagnostic runs, groups re-verified live)

winpe_cases=100 reh_cases=100 total_cases=200. Flagged 69 (winpe 30,
reh 39); code violations 66 (winpe 29, reh 37) in groups: argparse-rc2
(16), out-alias (winpe 11 + reh 9), fifo-open (winpe 5 + reh 7 hangs),
special-out/workfile symlink writes (winpe 4 + reh 6), work/input overlap
(reh 3), staging-collision (reh 3), size-lie (reh 1 flagged + 1
unflagged), pe-tree unbounded scan (winpe 1). Three flagged artifacts
(host close-flush timeout, load timeout, fuzzer `--help` false-flag) are
itemized in FUZZ25-AUDIT and are not code violations.

## Fixes per group (post-fix line numbers; every refusal is clean FAIL rc1 before any output write)

`scripts/make-winpe-image.py`:

- argparse-rc2: `_Parser(argparse.ArgumentParser)` at :37-40
  (`error()` → usage to stderr + `exit(1)`), used at :154. Stock rc2
  leaks (unknown/missing/non-int/float/positional/4301-digit) now rc1;
  `--help` unaffected rc0. Same FUZZFIX8 pattern.
- out-alias: guard block :200-216 before the tree scan — resolved `--out`
  must not alias files inside `--pe-dir`, `--fd`, or `--work-dir`
  (covers out==fd/BCD direct, symlink, hardlink via `samefile`, and
  `..` forms; out inside pe/work/pe-tree; out==work esp.fat/pe.fat/
  readme). Message token `overlaps`.
- fifo-open / special-out: :211-213 refuse `--out` that is a symlink, a
  non-regular existing file (fifo/device/dir), or a multi-link regular
  file (hardlink). Pre-seeded work files esp.fat/pe.fat/A71WINPE.txt
  get the same refusal at :217-220 (symlink/fifo/multi-link).
- pe-tree special scan: :221-232 refuses any fifo/device/socket in the
  PE tree (symlink-to-special resolved via stat; broken links skipped
  and still fail clean in staging). Runs before the rglob file count,
  which also bounds the pe_dot_root timeout for trees containing
  special files.
- size-lie: :201-203 caps total and ESP at 1048576 MiB each before the
  tree scan (huge lies already failed rc1 pre-fix via size/struct
  checks; the cap makes refusal explicit and early). Existing
  minimums at :186-189 unchanged.
- overwrite close-flush (artifact #028): :310 unlinks the verified
  single-link regular `--out` before create, taking the fresh-inode
  path; standalone junk-out runtime drops 3.3s → 0.55–0.76s under the
  same host load, postfix case rc0.

`scripts/make-image-rehearsal.py`:

- argparse-rc2: `_Parser` at :29-32, used at :151 (same pattern).
- size-lie: :166-168 requires esp/win ≥1 MiB each and sum ≤1048576 MiB,
  before the tool check (win-mib=-1/0 rc0-wrong-size now clean rc1).
- fifo-open inputs: :177-180 inputs must `is_file()` (was `.exists()`);
  fifo fd/manifest and symlink-to-fifo refuse rc1 before the sha256
  snapshot open, so no hang. Message token `not a regular file`.
- out-alias / work-input overlap: :193-203 — resolved `--out` must not
  be inside work or equal fd/manifest (incl. `samefile` hardlink
  forms); fd/manifest inside work, or work inside an input's parent
  dir, refused. Special `--out` (symlink/fifo/device/multi-link)
  refused at :198-200, token `not a single-link regular file`.
- fifo-open / symlink work files: :204-207 refuse pre-seeded
  symlink/fifo/multi-link `work/input`, staged `input.fd`/`input.json`,
  `input/README.txt`, `work/esp.fat` (a regular-file `work/input`
  still fails clean in the existing staging try at :208-219).
- staging-collision: :210-211 fixed staged names `input/input.fd` and
  `input/input.json` replace basename-derived `fd.name`/`manifest.name`;
  same-basename fd/manifest and inputs named `README.txt` now stage
  intact alongside the generated readme (harness live-checks contents).

No other behavior changed: valid trees/inputs take identical paths;
baselines below are byte-size identical to FUZZ4/FUZZ25 baselines.

## Verification (logs/phase-fuzzfix25-run-*-postfix.log, -baseline.log)

| check | result |
|---|---|
| FUZZ25 rerun post-fix, seed 20261237, 200 cases | winpe_cases=100 reh_cases=100 total_cases=200 violations_total=0, VERDICT NONE-FOUND; winpe wall 38.6s rc {0:18, 1:82} maxdur 1.857s; reh wall 29.9s rc {0:37, 1:63} maxdur 0.529s; per-case ≤2s, no rc2, no Traceback, no sentinel/input changes, real out/ unchanged |
| baseline winpe (scratch, `--size-mib 40 --esp-mib 16`) | rc=0 size=41943040 |
| baseline reh (scratch, `--esp-mib 8 --win-mib 1`) | rc=0 size=9471488 |
| harness live spots | baselines rc0 exact sizes; out==fd alias refused rc1 with fd byte-identical (both scripts); fifo out / fifo fd refused rc1 fast within timeout guard; argparse bad flag/int rc1, `--help` rc0; same-basename staging contents intact |

Rerun uses the FUZZ25 case lists verbatim (same seed, same shuffle,
same builders; fuzzer oracle unchanged except the two documented
fuzzer-bug fixes noted in FUZZ25-AUDIT and the winpe unlink fix in the
target). Pre-fix groups above are anchored by the prefix logs and by
the harness live spots, which fail rc/timeout pre-fix by construction
(alias overwrite, fifo hang, rc2 leak, staging overwrite).

Host-load note: this pass ran at loadavg 22–35 (sibling lanes). Valid
winpe cases measure 0.3–0.7s in-run; the one systematic >2s case
(valid_out_overwrite pre-fix) is the ext4 close-flush artifact fixed
at :310, demonstrated standalone (junk-out 3.3s → 0.55–0.76s).

## New script sha256

- scripts/make-winpe-image.py sha256 1d755db9a1d91f3bfbe9d1a6523c3b6d7f9a6e0af112afaa695b2fc06b96a157
- scripts/make-image-rehearsal.py sha256 59945462c23e9ee8e3fac497671067610255cb37a0d749b918d4625181d60e21

## Limits

Seeds synthetic (no real PE tree/FD/manifest in workspace; opaque
payloads), valid sizes capped small vs production. Moderate-huge size
lies remain excluded by the generator guard; the 1048576 MiB caps bound
real invocations but a ≤1TiB sparse image is still attemptable by
design (production images are far smaller). A clean special-file-free
huge tree as `--pe-dir` would still scan/copy slowly (2s oracle);
single-shot cases only, so the rehearsal post-build re-sha at :292
(outside any try; inputs replaced by fifo/unreadable mid-build) remains
the known uncovered FUZZFIX4 sibling. Clean-rc1 refusals of
expect-rc0 cases (lowercase duplicate-EFI mmd failure, newline-name
mcopy failure, readonly-tree staging permission) are pre-existing,
unchanged by these fixes, and oracle-compliant. Harness sequence:
`--seed` writes a flipped-token audit copy in `tmp/phase-fuzzfix25/`
and exits 1 by design; remove scratch, then the default run validates
audits/logs/shas, runs live spots, auto-removes scratch, and PASSes.

## Deliverables

FUZZ25-AUDIT.md, FUZZFIX25-AUDIT.md (this file),
scripts/test-fuzzfix25.py, logs/phase-fuzzfix25-run-winpe-prefix.log,
logs/phase-fuzzfix25-run-reh-prefix.log,
logs/phase-fuzzfix25-run-winpe-postfix.log,
logs/phase-fuzzfix25-run-reh-postfix.log,
logs/phase-fuzzfix25-baseline.log, logs/phase-fuzzfix25-harness.log
(seed rc1 + post-cleanup PASS appended), fixed
scripts/make-winpe-image.py + scripts/make-image-rehearsal.py.
Scratch `tmp/phase-fuzzfix25/` removed (harness asserts absent).
Harness tokens: `winpe_cases=100 reh_cases=100 total_cases=200`,
`violations_total=0`, `VERDICT NONE-FOUND`, `size=41943040`,
`size=9471488`, `argparse-rc2`, `out-alias`, `fifo-open`,
`staging-collision`, `size-lie`, live sha256 of both scripts.
