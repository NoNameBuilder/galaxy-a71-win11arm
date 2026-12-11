# SHAFIX28 audit — test-verify2.py + test-winpechk.py stale-token fixes (host-only)

Lane SHAFIX28 (light). Host-only harness edits, ONLY the 2 chosen
`scripts/test-*.py` edited; no QEMU/emulation, no builds/compiles,
no mutating git ops (read-only `git show`/`rev-parse` only).
Scratch only `tmp/phase-shafix28/`, deleted at end, verified absent
(`logs/phase-shafix28-cleanup.log`); harness scratch
`tmp/phase-{verify2,winpechk,winpebuild}/` also removed, verified
absent. No websearch needed (all tokens grounded locally).

Selection: `test-verify2.py` is the named last SHAFIX24-window
leftover (exact filename confirmed via `ls scripts/` grep verify2).
Candidate 2 = first FAIL-STATE harness after `test-verifydrv.py`
in HARNSWEEP-AUDIT.md order, run-confirmed (max 6 candidates;
`logs/phase-shafix28-candidates.log`):

| candidate | rc | class |
|---|---|---|
| test-verify2.py | 1 | stale-token (named pick; repro below) |
| test-winpebuild.py | 124 | timeout at 120s (artifact/sha PASS, killed in seed copy) — recorded, not edited |
| test-winpechk.py | 1 | stale-token (picked candidate 2) |

`test-winpeploy.py` (next after winpechk) was not run: first
suitable FAIL-STATE harness found. Excluded as instructed: all
SHAFIX21–27-fixed harnesses, push57/push58 (SHAFIX26
obsolete-by-design, untouched), build-sim/clone-live,
`test-prodreh.py`, env-fixture class.

HEAD start=`160bfcc865c3c85c14a55ebf688e5e352a8e9616`,
mid=`18a124567a8a9a280763d909247298d36da66da6`,
end=`d37c81d6b0be1e7de5f022f63584bde6cf9806d4` (moved twice mid-lane
via sibling landings incl. PUSH63; relevant blobs re-verified
unchanged at every HEAD, blob-pin pattern applies)
(`logs/phase-shafix28-head-{start,mid,end}.log`).

## Ground truth (`logs/phase-shafix28-groundtruth.log`)

- `scripts/stage-drivers.py` worktree sha256 =
  `git show HEAD:scripts/stage-drivers.py` sha256 =
  `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  (at start, mid and end HEADs). Live allowlist is the evolved
  3-entry tuple; `test-verify2` already expects it and 110 INFs.
- Vendor: 110 INFs on disk, `&SUBSYS_SEC07150` total 20 (110/20 as
  established in SHAFIX25/27). `out/driver-manifest.json`: 109
  entries, schema 1. `scripts/validate.py`: rc1, sole fail
  `iso-present`, `PASS drivers-present … 110 INFs`.
- `scripts/make-winpe-image.py` worktree = HEAD blob =
  `594a157e34da860a002205067ece6080a909e66c99667ef5e4264053f32b4e49`.
  The builder now reverse-synthesizes bootmgfw.efi from
  BOOTAA64.EFI when the tree lacks bootmgfw (:202 guard
  `bootmgfw is None and boot_aa64 is not None`, :207
  `shutil.copy2(boot_aa64, dest)`, :208 SYNTH print), in addition
  to synthesizing BOOTAA64.EFI from bootmgfw (:227). This is the
  landed behavior the stale winpechk assert denied.
- Live WinPE zip recorded tokens all still match (repro log):
  `winpe_desktop_NODRIVERS.zip` size 611718614, sha
  `d60f2f01…`, 63 entries / 53 files, boot.wim/bootaa64/BCD
  sizes+hash recorded — sole repro fail is the builder assert.

## Repro (pre-fix, `nice -n 10 timeout 120`, rc=1 both picks, verbatim FAILs)

`logs/phase-shafix28-repro-test-verify2.log`:
```
FAIL  live-sha-070ccd46  7b45ef9cee6bdc29...
FAILURES: live-sha-070ccd46
```
(its `iso-present` line is validate.py subprocess output, not a
harness FAILS entry; `validate-iso-fail-sole` PASS.)

`logs/phase-shafix28-repro-test-winpechk.log`:
```
FAIL  builder-no-reverse-synth-bootmgfw
FAILURES: builder-no-reverse-synth-bootmgfw
```
(all other live-zip/seed checks PASS.)

## Fixes (minimal, ground-truth landed state)

- `test-verify2.py`: `POST_SHA` bumped `070ccd46…` → `7b45ef9c…`
  (HEAD-blob pin, +ponytail comment), check renamed
  `live-sha-7b45ef9c`, docstring updated. No other asserts touched
  (allowlist line, 110-INF validate token and 109 real-verify
  already current, per repro).
- `test-winpechk.py`: `builder-no-reverse-synth-bootmgfw`
  replaced by positive `builder-reverse-synth-bootmgfw-from-bootaa64`
  asserting the landed guard + `shutil.copy2(boot_aa64, dest)`
  (+ponytail comment); docstring builder paragraph updated to the
  two-way synthesis. No other asserts touched.

Untouched: all other asserts, live stage-drivers/make-winpe-image
scripts, patches, vendor trees, push57/58 harnesses.

## Verification (nice -n 10, timeout 120)

| Run | verify2 | winpechk | Logs |
|---|---|---|---|
| default post-fix | PASS rc0 (`ALL PASS`) | PASS rc0 (`ALL PASS`) | `logs/phase-shafix28-harness-test-{verify2,winpechk}.log` |
| seed | `--seed-only` FAIL rc1 expected (`SEED-ONLY RESULT: FAIL (expected: seeded verify rc=1…)`) | `--seed-only` PASS rc0 by design (internal seed sub-checks detect the removed-boot.wim zip, `SEED-DETECTED`); flip under scratch `tmp/phase-shafix28/flip-winpechk/` (flipped `seed-removed-bootwim-fails-inventory` expectation `detected`→`not detected`, real builder symlinked) FAIL rc1 `FAILURES: seed-removed-bootwim-fails-inventory` | `logs/phase-shafix28-seed-test-{verify2,winpechk}.log`, `logs/phase-shafix28-seedflip-winpechk.log` |
| default post-cleanup | PASS rc0 | PASS rc0 | `…-harness-test-{verify2,winpechk}-postclean.log` |
| seed post-cleanup | `--seed-only` FAIL rc1 expected | flip FAIL rc1 expected | `…-seed-test-verify2-postclean.log`, `…-seedflip-winpechk-postclean.log` |
| default post-move (HEAD `d37c81d6…`) | PASS rc0 | PASS rc0 | `…-harness-test-{verify2,winpechk}-postmove.log` |

Internal seed sub-checks in default runs also PASS (verify2
`seed-fixture-fails`, winpechk `SEED-DETECTED`).

## Cleanup / NO-QEMU

- `tmp/phase-shafix28/` deleted, verified absent; harness scratch
  `tmp/phase-{verify2,winpechk}/` self-removed by the harnesses
  and `tmp/phase-winpebuild/` (left by the timeout-killed repro)
  removed by this lane — all verified absent, `SCRATCH_ABSENT_OK`
  (`logs/phase-shafix28-cleanup.log`). Post-cleanup/post-move runs
  above ran after first deletion; flip dir recreated under lane
  scratch for the post-cleanup seed run, then deleted again;
  final deletion after them, no scratch recreated since.
- Harnesses invoke only read-only `--verify` on tmp fixtures,
  read-only vendor/out/Downloads-zip reads, and `validate.py`;
  no QEMU/build invoked by this lane.
- Remaining pool (honest, segment only): SHAFIX24-window stale
  leftovers are now all fixed (val6035/vendorpop SHAFIX25,
  verify3/verifydrv SHAFIX27, verify2 here). After verifydrv in
  HARNSWEEP order: winpebuild timeout (recorded above, not
  edited), winpechk fixed here, winpeploy next unchecked. No
  global estimate claimed beyond the sweep's 58 stale total.
- Deliverables: edited `scripts/test-verify2.py`,
  `scripts/test-winpechk.py`, this audit,
  `logs/phase-shafix28-*.log` (head-start/mid/end, groundtruth,
  candidates, repro ×3, harness ×2, seed ×2, seedflip ×2,
  postclean harness ×2 + seed/seedflip ×2, postmove harness ×2,
  cleanup).
