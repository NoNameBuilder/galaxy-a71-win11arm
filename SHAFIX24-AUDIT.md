# SHAFIX24 audit — test-touchint.py + test-ukeint.py stale-token fixes (host-only)

Lane SHAFIX24 (light). Host-only harness edits, ONLY the 2 chosen
`scripts/test-*.py` edited; no QEMU, no builds/compiles, no mutating git
ops (read-only `git show`/`rev-parse` only). Scratch only
`tmp/phase-shafix24/`, deleted at end, verified absent
(`logs/phase-shafix24-cleanup.log`); harness scratch
`tmp/phase-{touchint,ukeint}/` also removed, verified absent.

Selection: walk HARNSWEEP order after `test-touchhunt.py` (fixed
SHAFIX23), excluding all SHAFIX1–23-fixed harnesses,
build-sim/clone-live, `test-prodreh.py`, and the env-fixture class.
Checked 8 candidates (run-confirm each, `nice -n 10`, timeout 60s,
own `logs/phase-shafix24-repro-*.log`;
`logs/phase-shafix24-candidates.log`):

| candidate | rc | class |
|---|---|---|
| test-touchint.py | 1 | stale-token |
| test-touchwin.py | 1 | env-fixture (perfect3/merged5 DSL missing) — recorded, not edited |
| test-ukeint.py | 1 | stale-token |
| test-val6035.py | 1 | stale-token (checked, unfixed) |
| test-vendorpop.py | 1 | stale-token (checked, unfixed) |
| test-verify2.py | 1 | stale-token (+ iso env) (checked, unfixed) |
| test-verify3.py | 1 | stale-token (+ iso env) (checked, unfixed) |
| test-verifydrv.py | 1 | stale-token (checked, unfixed) |

First two stale-token FAILs in order = `test-touchint.py`,
`test-ukeint.py` (touchwin env-fixture skipped between them).

HEAD start=`fa0bdd5e615c6729b820bdfd1f1c2b77f85eda0c`,
end=`cdf131e57fe0677df196d11bda4c353bb37bf728` (moved mid-lane via
sibling landing; relevant blob unchanged, blob-pin pattern applies)
(`logs/phase-shafix24-head-{start,end}.log`).

## Ground truth (`logs/phase-shafix24-groundtruth.log`)

- `scripts/stage-drivers.py` worktree sha256 =
  `git show HEAD:scripts/stage-drivers.py` sha256 =
  `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  (re-verified at final HEAD `cdf131e5…`).
- Live allowlist is the evolved 3-entry tuple (landed): `if rel in
  ("tas256X_win/tas256X_win.inf", "fingertips556a/FingerTipS556A.inf",
  "uke_ufs/uke_ufs.inf"):` (:630) and `EXTRA-IGNORED … (allowlisted
  tas256X_win/fingertips556a/uke_ufs)` (:640).
- Historical patches unchanged: touchfix patch is the 2-entry line;
  ukefix patch is the 3-entry line (+ full allowlisted print).

## Repro (pre-fix, nice -n 10, rc=1 both, verbatim FAILs)

`logs/phase-shafix24-repro-test-touchint.py.log`:
```
FAIL  live-post-sha  7b45ef9cee6bdc29...
FAIL  live-allowlist-line  touchfix line present
FAIL  seed-block-found  allowlist block not in live text
FAILURES: live-post-sha, live-allowlist-line, seed-block-found
```

`logs/phase-shafix24-repro-test-ukeint.py.log`:
```
FAIL  live-post-sha  7b45ef9cee6bdc29...
FAILURES: live-post-sha
```

## Fixes (minimal, ground-truth landed state)

- `test-touchint.py`: `POST_SHA` bumped `5471eb7c…` → `7b45ef9c…`
  (HEAD-blob pin, +ponytail comment); `ALLOW_LINE`/`BLOCK` updated to
  the evolved 3-entry tuple so live-line and seed strip work again;
  new `PATCH_LINE` keeps the historical 2-entry line for
  `patch-file-tokens` (touchfix patch unchanged); `live-tokens`
  extended with `uke_ufs/uke_ufs.inf` and full
  `allowlisted tas256X_win/fingertips556a/uke_ufs` (+ponytail comments).
- `test-ukeint.py`: `POST_SHA` bumped `070ccd46…` → `7b45ef9c…`
  (HEAD-blob pin, +ponytail comment); allowlist line already evolved,
  seed already worked — only the pin was stale.

Untouched: all other asserts, live scripts, patches, vendor trees.

## Verification (nice -n 10, timeout 60s)

| Run | touchint | ukeint | Logs |
|---|---|---|---|
| default post-fix | PASS rc0 | PASS rc0 | `logs/phase-shafix24-harness-{touchint,ukeint}.log` |
| seed | no CLI seed mode (internal seed in default run: `seed-fixture-fails` PASS); tmp-copy flip under scratch `tmp/phase-shafix24/flip-touchint/` (flipped `seed-fixture-fails` expectation `rc==1`→`rc==0`, symlinked live stage-drivers/patches) FAIL rc1 `FAILURES: seed-fixture-fails` | no CLI seed mode (internal seed PASS); flip under `…/flip-ukeint/` same flip FAIL rc1 `FAILURES: seed-fixture-fails` | `logs/phase-shafix24-seedflip-{touchint,ukeint}.log` |
| default post-cleanup | PASS rc0 | PASS rc0 | `…-harness-{touchint,ukeint}-postclean.log` |
| seed post-cleanup | flip FAIL rc1 expected | flip FAIL rc1 expected | `…-seedflip-{touchint,ukeint}-postclean.log` |
| default post-move (HEAD `cdf131e5…`) | PASS rc0 | PASS rc0 | `…-harness-{touchint,ukeint}-postmove.log` |

## Cleanup / NO-QEMU

- `tmp/phase-shafix24/` deleted, verified absent; harness scratch
  `tmp/phase-{touchint,ukeint}/` also removed, verified absent
  (`logs/phase-shafix24-cleanup.log`). Post-cleanup runs above ran
  after first deletion; final deletion after them.
- Harnesses invoke only read-only `--verify` on tmp fixtures / file
  reads; no QEMU/build invoked.
- Remaining pool (honest, segment only): HARNSWEEP after-touchhunt
  stale segment had 9 stale entries (touchint, ukeint, val6035,
  vendorpop, verify2, verify3, verifydrv, winpechk, winpeploy);
  2 fixed here, 7 remain (val6035, vendorpop, verify2, verify3,
  verifydrv checked stale above, plus winpechk/winpeploy unchecked
  in this lane; winpebuild timeout between verifydrv/winpechk not
  run). No global estimate claimed beyond the sweep's 58 stale total.
- Deliverables: edited `scripts/test-touchint.py`,
  `scripts/test-ukeint.py`, this audit, `logs/phase-shafix24-*.log`
  (head-start/end, groundtruth, candidates, repro ×8, harness ×2,
  seedflip ×2, postclean harness/seedflip ×4, postmove harness ×2,
  cleanup).
