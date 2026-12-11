# SHAFIX22 audit — test-scriptdiff.py + test-taswimfix.py stale-token fixes (host-only)

Lane SHAFIX22 (light). Host-only harness edits, ONLY the 2 chosen
`scripts/test-*.py` edited; no QEMU, no builds/compiles, no mutating git
ops (harness-internal read-only `patch`/`verify` on tmp copies only).
Scratch only `tmp/phase-shafix22/`, deleted at end, verified absent
(`logs/phase-shafix22-cleanup.log`).

Selection: continue HARNSWEEP order after the push-series block
(SHAFIX21: push50–53 exhausted, push51 fixed; fixed set SHAFIX1–21
excluded, incl. `test-prodreh.py`/build-sim/clone-live).
Candidates checked: 8, the first 8 FAIL entries after the push block
in HARNSWEEP rc-log order (`logs/phase-shafix22-candidates.log`;
each `nice -n 10`, timeout 60s, own `logs/phase-shafix22-repro-*.log`):

| candidate | rc | class |
|---|---|---|
| test-scriptdiff.py | 1 | stale-token |
| test-sdslot-acpi.py | 1 | env-fixture (merged5 DSL missing) |
| test-sensors-acpi.py | 1 | env-fixture (`acpi/devicegap-fixture.json` missing) |
| test-taswimfix.py | 1 | stale-token |
| test-taswimint.py | 1 | stale-token (checked, unfixed — next in order) |
| test-testguide-push.py | 1 | other/cascade (subprocess test-testguide FAIL) |
| test-testguide.py | 1 | env-fixture (`~/Downloads/Win11_ARM64.iso` + referenced audits missing) |
| test-touchhunt.py | 1 | stale-token (checked, unfixed) |

Next two stale-token FAILs = `test-scriptdiff.py`, `test-taswimfix.py`.
HEAD start=`3efd81bdaa6a535caa9ba4949799ca22d7145b7e`,
groundtruth/post-cleanup=`e049a5df79390bb454dabfd2b08937689b03ce10`,
end/postmove=`a43b0f201d6ba649189affeeb5feccfe6ef5e472` (sibling
landings moved HEAD mid-lane; relevant blobs unchanged, see below)
(`logs/phase-shafix22-head-{start,end}.log`).
Ground truth (`logs/phase-shafix22-groundtruth.log`): worktree =
`git show HEAD:` blob for `scripts/fd-build-windows11.sh`
sha256 `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`
and `scripts/stage-drivers.py`
`7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
(both re-verified unchanged at final HEAD). Live fd-build already
carries the merged8 `MERGED6_DSL` default (exact line present, old
merged6 default absent, obsolete GCD docs absent, fail message lists
`default acpi/merged8/a71-merged8.dsl`). Live stage-drivers already
carries the evolved tas allowlist
(`rel in ("tas256X_win/tas256X_win.inf", "fingertips556a/FingerTipS556A.inf", "uke_ufs/uke_ufs.inf")`,
`EXTRA-IGNORED … (allowlisted tas256X_win/fingertips556a/uke_ufs)`):
both patches had already landed, so re-applying reversed/failed.

## Repro (pre-fix, verbatim, rc=1 both)

`logs/phase-shafix22-repro-test-scriptdiff.py.log` (9 fails):
```
FAIL: live script untouched (merged6 default still live)
FAIL: merged8 default line present
FAIL: old merged6 default line gone
FAIL (9): live script untouched (merged6 default still live); merged8 default line present; old merged6 default line gone; obsolete gate doc gone (pending/blocked); obsolete header doc gone (absent at script-write); obsolete slot WARN doc gone; DSDT fail message lists merged8 default path; gate-sim absent-env, heap2 landed, merged8 default; gate-sim absent-env, default merged8 missing lists path
```
(patch apply reported "Reversed (or previously applied) patch detected!
Assuming -R." — live was already patched.)

`logs/phase-shafix22-repro-test-taswimfix.py.log`:
```
Hunk #1 FAILED at 582.
1 out of 1 hunk FAILED -- saving rejects to file scripts/stage-drivers.py.rej
FAIL  patch-apply-rc0
FAILURES: patch-apply-rc0
```

## Fixes (minimal, ground-truth landed state)

- `test-scriptdiff.py` (`apply_patch` + live-scope check): if live
  already has the merged8 default and not the old merged6 default,
  patched tmp = live copy instead of re-applying (auto-reverses);
  live check accepts merged6 pre-patch OR merged8 landed (+ponytail
  comment). Fresh-apply path retained for a reverted live.
- `test-taswimfix.py` (`apply_patch_fresh`, differs-check, trap step):
  if live already has the evolved tuple allowlist + `EXTRA-IGNORED`,
  patched tmp = live copy (fresh patch path retained); differs-check
  scoped to differs-or-landed-matches-live; trap repro rebuilt in tmp
  by removing the tas tuple entry from a copy (live untouched, check
  #7 still guards it) (+ponytail comment).

Untouched: all other asserts (gate-sim/stack/iasl, verify fixtures,
hash-mismatch, unknown-extra seeds), patches, live scripts.

## Verification (nice -n 10, timeout 60s)

| Run | scriptdiff | taswimfix | Logs |
|---|---|---|---|
| default post-fix | PASS rc0 | PASS rc0 | `logs/phase-shafix22-harness-{scriptdiff,taswimfix}.log` |
| seed | FAIL rc1 expected (`--seed`: merged8 line removed) | `--seed-only` rc0 (internal unknown-extra check PASS); tmp-copy flip rc1 expected (flipped `EXTRA-IGNORED …flipped999.inf` expectation in a copy under scratch, symlinked live scripts/patch) | `logs/phase-shafix22-seed-{scriptdiff,taswimfix}.log`, `…-seedflip-taswimfix.log` |
| default post-cleanup | PASS rc0 | PASS rc0 | `…-harness-{scriptdiff,taswimfix}-postclean.log` |
| seed post-cleanup | FAIL rc1 expected | `--seed-only` rc0; flip FAIL rc1 expected | `…-seed-{scriptdiff,taswimfix}-postclean.log`, `…-seedflip-taswimfix-postclean.log` |
| default post-move (HEAD `a43b0f20…`) | PASS rc0 | PASS rc0 | `…-harness-{scriptdiff,taswimfix}-postmove.log` |
| seed post-move | FAIL rc1 expected | `--seed-only` rc0 (ALL PASS) | `…-seed-{scriptdiff,taswimfix}-postmove.log` |

Seed detail: scriptdiff `SEED FAIL as expected (1 asserts): merged8
default line present`; taswimfix flip
`FAILURES: patched-tas-fixture-verify-pass` (live verify itself rc0).

## Cleanup / NO-QEMU

- `tmp/phase-shafix22/` deleted, verified absent; harness scratch
  `tmp/phase-{scriptdiff,taswimfix,taswimint}/` also removed, verified
  absent (`logs/phase-shafix22-cleanup.log`). Post-cleanup/post-move
  runs above after deletion (flip post-cleanup recreated scratch
  only under `tmp/phase-shafix22/`, then deleted again).
- Harnesses invoke only read-only patch/verify on tmp copies; no
  QEMU/build invoked.
- Remaining pool (honest, segment only): HARNSWEEP after-push stale
  segment had 13 stale-token entries; 2 fixed here, 11 remain
  (taswimint, touchhunt — both checked stale above — plus touchint,
  ukeint, val6035, vendorpop, verify2, verify3, verifydrv, winpechk,
  winpeploy). Pre-push stale pool not re-checked in this lane; no
  global estimate claimed beyond the sweep's 58 stale-token total.
- Deliverables: edited `scripts/test-scriptdiff.py`,
  `scripts/test-taswimfix.py`, this audit,
  `logs/phase-shafix22-*.log` (head-start/end, groundtruth,
  candidates, repro ×8, harness ×2, seed ×2 + flip ×1,
  postclean harness/seed ×4 + flip ×1, postmove harness/seed ×4,
  cleanup).
