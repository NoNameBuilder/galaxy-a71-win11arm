# SHAFIX23 audit — test-taswimint.py + test-touchhunt.py stale-token fixes (host-only)

Lane SHAFIX23 (light). Host-only harness edits, ONLY the 2 chosen
`scripts/test-*.py` edited (filenames confirmed via `ls scripts/ | grep`:
`test-taswimint.py`, `test-touchhunt.py`, exact as SHAFIX22 named them);
no QEMU, no builds/compiles, no mutating git ops (read-only
`git show`/`rev-parse` only). Scratch only `tmp/phase-shafix23/`, deleted
at end, verified absent (`logs/phase-shafix23-cleanup.log`); harness
scratch `tmp/phase-{taswimint,touchhunt}/` also removed, verified absent.

Selection: SHAFIX22 checked-8 stale-token unfixed pair, in order
(`test-taswimint.py`, then `test-touchhunt.py`); sdslot/sensors/testguide
(env-class) skipped per instructions. Both repro FAIL rc1 (below), so
both edited; no wander beyond the two.

HEAD start=`a43b0f201d6ba649189affeeb5feccfe6ef5e472`,
end=`fa0bdd5e615c6729b820bdfd1f1c2b77f85eda0c` (moved mid-lane via
sibling PUSH57, twice; relevant blob unchanged, blob-pin pattern applies)
(`logs/phase-shafix23-head-{start,end}.log`).

## Ground truth (`logs/phase-shafix23-groundtruth.log`)

- `scripts/stage-drivers.py` live sha256 =
  `git show HEAD:scripts/stage-drivers.py` sha256 =
  `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  (re-verified at final HEAD `fa0bdd5e…`).
- Live allowlist is the evolved tuple form (landed, per SHAFIX22):
  `if rel in ("tas256X_win/tas256X_win.inf", "fingertips556a/FingerTipS556A.inf", "uke_ufs/uke_ufs.inf"):` (:630)
  and `EXTRA-IGNORED … (allowlisted tas256X_win/fingertips556a/uke_ufs)` (:640).
- touchhunt vendor census live: `vendor/drivers` = 110 INFs, HIDClass =
  `['fingertips556a/FingerTipS556A.inf', 'Drivers/SOC/LED/qchwnled7150.inf']`
  (FingerTipS556A.inf present, UTF-16, `Class = HIDClass`);
  `tmp/phase-drivers2/moorea-pristine` = 109 INFs, HIDClass =
  `['Drivers/SOC/LED/qchwnled7150.inf']` only. `vendor/drivers` is
  untracked in git (live extraction), so census is live-tree pinned.

## Repro (pre-fix, nice -n 10, rc=1 both, verbatim FAILs)

`logs/phase-shafix23-repro-taswimint.log`:
```
FAIL  live-post-sha  7b45ef9cee6bdc29...
FAIL  seed-block-found  allowlist block not in live text
FAILURES: live-post-sha, seed-block-found
```

`logs/phase-shafix23-repro-touchhunt.log`:
```
FAIL bsp-vendor-census infs=110 hidclass=['fingertips556a/FingerTipS556A.inf', 'Drivers/SOC/LED/qchwnled7150.inf']
RESULT FAIL (30/31)
```

## Fixes (minimal, ground-truth landed state)

- `test-taswimint.py`: `POST_SHA` bumped `01e368c6…` → `7b45ef9c…`
  (HEAD-blob pin, +ponytail comment); seed `BLOCK` updated to the evolved
  tuple-allowlist branch so seed strip works again (+ponytail comment);
  `live-tokens` extended with `fingertips556a/FingerTipS556A.inf`,
  `uke_ufs/uke_ufs.inf`, `allowlisted tas256X_win/fingertips556a/uke_ufs`.
- `test-touchhunt.py`: BSP census expectations made per-tree —
  vendor `(110, [fingertips556a/FingerTipS556A.inf, Drivers/SOC/LED/qchwnled7150.inf])`,
  moorea-pristine `(109, [Drivers/SOC/LED/qchwnled7150.inf])` — compared
  sorted (rglob order-insensitive) (+ponytail comment); absent-tree
  recorded fallback uses the same per-tree values.

Untouched: all other asserts, live scripts, DSL, vendor trees.

## Verification (nice -n 10, timeout 120s)

| Run | taswimint | touchhunt | Logs |
|---|---|---|---|
| default post-fix | PASS rc0 | PASS rc0 (31/31) | `logs/phase-shafix23-harness-{taswimint,touchhunt}.log` |
| seed | no CLI seed mode (internal seed in default run: `seed-fixture-fails` PASS); tmp-copy flip under scratch `tmp/phase-shafix23/flip/` (flipped `seed-fixture-fails` expectation `rc==1`→`rc==0`, symlinked live stage-drivers) FAIL rc1 `FAILURES: seed-fixture-fails` | `--seed` FAIL rc1 expected (`FAIL seed-hid _HID='STFT9999'`, RESULT FAIL 8/9) | `logs/phase-shafix23-seedflip-taswimint.log`, `…-seed-touchhunt.log` |
| default post-cleanup | PASS rc0 | PASS rc0 (31/31) | `…-harness-{taswimint,touchhunt}-postclean.log` |
| seed post-cleanup | flip FAIL rc1 expected | `--seed` FAIL rc1 expected | `…-seedflip-taswimint-postclean.log`, `…-seed-touchhunt-postclean.log` |

## Cleanup / NO-QEMU

- `tmp/phase-shafix23/` deleted, verified absent; harness scratch
  `tmp/phase-{taswimint,touchhunt}/` also removed, verified absent
  (`logs/phase-shafix23-cleanup.log`). Post-cleanup runs above ran after
  first harness-scratch deletion; final deletion after them.
- Harnesses invoke only read-only `--verify` on tmp fixtures / file
  reads; no QEMU/build invoked.
- Deliverables: edited `scripts/test-taswimint.py`,
  `scripts/test-touchhunt.py`, this audit, `logs/phase-shafix23-*.log`
  (head-start/end, groundtruth, repro ×2, harness ×2, seed ×1 + flip ×1,
  postclean harness/seed/flip ×4, cleanup).
