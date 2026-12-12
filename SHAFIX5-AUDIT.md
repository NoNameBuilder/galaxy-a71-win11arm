# SHAFIX5 audit — test-push18.py + test-push19.py stale-token fixes (host-only)

Lane SHAFIX5. Host-only harness edits, ONLY the 2 chosen `scripts/test-*.py`
edited; no device ops, no artifact/source-script edits, no mutating git ops
(harness-internal read-only `git show/ls-tree/ls-remote` only). Own scratch
only `tmp/phase-shafix5/`, deleted at end, verified absent
(`logs/phase-shafix5-cleanup.log`).

Selection: HARNSWEEP top stale list #6 `test-push18.py..test-push26.py`
(stage-drivers-sha-git-show-HEAD live ≠ recorded), after #5 group finished
in SHAFIX4 (pilext/pilpgm). Next two in order = `test-push18.py`,
`test-push19.py`. Both re-confirmed FAIL rc1 stale-token pre-fix. No
missing-fixture/env skips needed; excluded fixed set untouched.

## 1. Repro (pre-fix, verbatim)

`python3 scripts/test-push18.py` rc=1 (`logs/phase-shafix5-repro-test-push18.log`), 2 fails:

```
FAIL stage-drivers-sha-git-show-HEAD 7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39
FAIL excluded-absent-tree bad=['FD11BUILD2-AUDIT.md', 'GUIDE3-AUDIT.md', 'GUIDE3FIX-AUDIT.md', 'TOUCHINT-AUDIT.md', 'TOUCHVENDOR-AUDIT.md', 'acpi/CHKSUM-AUDIT.md', 'acpi/CHKSUM2-AUDIT.md', 'acpi/DXEPOST-AUDIT.md', 'acpi/UKESTAGE-AUDIT.md', 'patches/stage-drivers-ukefix.patch', 'scripts/test-chksum.py', 'scripts/test-chksum2.py', 'scripts/test-dxepost.py', 'scripts/test-fd11build2.py', 'scripts/test-guide3.py', 'scripts/test-touchint.py', 'scripts/test-touchvendor.py', 'scripts/test-ukestage.py']
OVERALL FAIL (2 fail)
```

`python3 scripts/test-push19.py` rc=1 (`logs/phase-shafix5-repro-test-push19.log`), 2 fails:

```
FAIL stage-drivers-sha-git-show-HEAD 7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39
FAIL excluded-absent-tree bad=['FD11BUILD2-AUDIT.md', 'GUIDE3-AUDIT.md', 'GUIDE3FIX-AUDIT.md', 'UKEINT-AUDIT.md', 'acpi/AUDWIN-AUDIT.md', 'acpi/DXEPOST-AUDIT.md', 'acpi/MEMPROT2-AUDIT.md', 'acpi/SECMAIN-AUDIT.md', 'scripts/test-audwin.py', 'scripts/test-dxepost.py', 'scripts/test-fd11build2.py', 'scripts/test-guide3.py', 'scripts/test-memprot2.py', 'scripts/test-secmain.py', 'scripts/test-ukeint.py']
OVERALL FAIL (2 fail)
```

## 2. Ground truth (live, `logs/phase-shafix5-groundtruth.log`)

- `scripts/stage-drivers.py` worktree sha256 `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  (DSDTFIX merged8, per SHAFIX3); live HEAD blob (`git show HEAD:…`) identical
  `7b45ef9c…`. HEAD commit `c82cfe4dcfdb2c6bb8eb3d87f67b4bafe72e280f`,
  remote==HEAD PASS pre-fix.
- COMMIT blobs unchanged/historical: both commits' `scripts/stage-drivers.py`
  = `01e368c6…ece3` (harness `STAGE_DRIVERS_SHA`, PASS pre-fix); both
  `check-acpi.py` HEAD+COMMIT = `1a70f677…7ad48` (PASS pre-fix).
- Excluded-tree: HEAD tree bad=18 (push18 tokens) / 15 (push19) — later lanes
  legitimately pushed those files after the push18/19 commits. COMMIT trees
  bad=0 for both; whitelist present in COMMIT and HEAD; diff==expected.
- `out/driver-manifest.json` sha256 `6a8325ed8b9bd1fa4296fc480263bb9c6f9c3162e2d2efd34c1fca0da2b143e2`,
  summary 13 patched/20 SEC/109 INF — checked, but asserted by neither harness.

## 3. Token fixes (minimal, harness-only; intent preserved)

Both harnesses, same pattern:

- New `STAGE_DRIVERS_HEAD_SHA = 7b45ef9c…` (+supersession comment) used only
  by `stage-drivers-sha-git-show-HEAD`; `STAGE_DRIVERS_SHA = 01e368c6…`
  retained for the immutable COMMIT-blob check. Docstring HEAD sha updated.
- `excluded-absent-tree` now checks COMMIT tree instead of HEAD tree
  (+2-line comment): exclusions held at push time; HEAD tree legitimately
  carries later-pushed lane files. Seed injection still targets the checked
  tree, so `--seed` still FAILs.
- Untouched: COMMIT/PARENT, check-acpi sha (HEAD+COMMIT), whitelist/diff
  asserts, excluded sets/diff check, blob-size and remote==HEAD checks.

No other files edited.

## 4. Post-fix verification

| Run | test-push18.py | test-push19.py | Logs |
|---|---|---|---|
| default post-fix | PASS rc0 | PASS rc0 | `logs/phase-shafix5-harness-push18.log`, `…-push19.log` |
| seed post-fix (`--seed`) | FAIL rc1 expected (`excluded-absent-tree bad=['config/a71.env']`) | FAIL rc1 expected (same) | `logs/phase-shafix5-seed-push18.log`, `…-push19.log` |
| default post-cleanup | PASS rc0 | PASS rc0 | `logs/phase-shafix5-harness-push18-postclean.log`, `…-push19-postclean.log` |
| seed post-cleanup | FAIL rc1 expected | FAIL rc1 expected | `logs/phase-shafix5-seed-push18-postclean.log`, `…-push19-postclean.log` |

Post-cleanup rc lines in `logs/phase-shafix5-cleanup.log`
(push18-postclean rc=0, push19-postclean rc=0, seeds rc=1; stage sha still
`7b45ef9c…`).

## 5. Cleanup / deliverables

- `tmp/phase-shafix5/` deleted, verified absent; no `tmp/phase-push18|19/`
  created by either harness (`logs/phase-shafix5-cleanup.log`).
- Deliverables: edited `scripts/test-push18.py`, `scripts/test-push19.py`,
  this audit, `logs/phase-shafix5-*.log` (groundtruth, repro ×2, harness ×2,
  seed ×2, postclean harness/seed ×4, cleanup).
