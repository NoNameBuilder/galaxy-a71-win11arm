# SHAFIX10 audit — test-push28.py + test-push29.py stale-token fixes (host-only)

Lane SHAFIX10. Host-only harness edits, ONLY the 2 chosen `scripts/test-*.py`
edited; no device ops, no artifact/source-script edits, no mutating git ops
(harness-internal read-only `git show/ls-tree/ls-remote` only). Own scratch
only `tmp/phase-shafix10/`, deleted at end, verified absent
(`logs/phase-shafix10-cleanup.log`).

Selection: continue HARNSWEEP stale order after SHAFIX9 (`test-push26.py`/
`test-push27.py`); HARNSWEEP top stale list #6/#8
`test-push18.py..test-push36.py` (stage-drivers-sha-git-show-HEAD live ≠
recorded; excluded-absent-tree vs later-pushed HEAD tree). Next two in order
(HARNSWEEP `logs/phase-harnsweep-rc.log` lines 121/122, immediately after
push26/27 at 119/120)
= `test-push28.py`, `test-push29.py`. Both re-confirmed FAIL rc1 stale-token
pre-fix. No missing-fixture/env skips needed; excluded fixed set untouched.

HEAD: start=end=`afeb32793683111d9b54507987de67cfcddbf396` through post-cleanup;
moved after cleanup (other lane land) to `2cc24e623188840e43e95844c2b0ea555608b04c`,
both harnesses re-verified PASS rc0 there (`…-postmove.log` ×2, blob still `7b45ef9c…`).
The SHAFIX5-pattern fix pins the HEAD *blob* sha (`7b45ef9c…`), not the HEAD
commit sha, so a future HEAD move not touching that blob will not break
intent. Residual race (unchanged from SHAFIX5-9, not introduced here): the
untouched `check-acpi`/`fd-build-windows11` HEAD-blob, `whitelist-in-head-tree`,
and `remote==HEAD` asserts are HEAD-commit-sensitive — a future commit
touching those blobs/paths, or landing locally unpushed, would FAIL them
transiently.

## 1. Repro (pre-fix, verbatim, at HEAD afeb3279…)

`python3 scripts/test-push28.py` rc=1 (`logs/phase-shafix10-repro-test-push28.log`), 2 fails:

```
FAIL stage-drivers-sha-git-show-HEAD 7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39
FAIL excluded-absent-tree bad=['VERIFY3-AUDIT.md', 'acpi/DXEASSERT-AUDIT.md', 'acpi/ENVDXE-AUDIT.md', 'acpi/R01TRACE-AUDIT.md', 'acpi/R1214TRACE-AUDIT.md', 'acpi/REPRO8-AUDIT.md', 'acpi/ROWSTRIAGE-AUDIT.md', 'scripts/test-dxeassert.py', 'scripts/test-envdxe.py', 'scripts/test-pilpgmrecover.py', 'scripts/test-r01trace.py', 'scripts/test-r1214trace.py', 'scripts/test-repro8.py', 'scripts/test-rowstriage.py', 'scripts/test-verify3.py']
OVERALL FAIL (2 fail)
```

`python3 scripts/test-push29.py` rc=1 (`logs/phase-shafix10-repro-test-push29.log`), 2 fails
(HARNSWEEP snapshot had 1 fail; stage blob has since moved db6c118e…→7b45ef9c…):

```
FAIL stage-drivers-sha-git-show-HEAD 7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39
FAIL excluded-absent-tree bad=['MANIFEST-AUDIT.md', 'acpi/DXEASSERT-AUDIT.md', 'acpi/ENVDXE-AUDIT.md', 'acpi/R01TRACE-AUDIT.md', 'acpi/R1214TRACE-AUDIT.md', 'acpi/REPRO8-AUDIT.md', 'acpi/ROWSTRIAGE-AUDIT.md', 'scripts/test-dxeassert.py', 'scripts/test-envdxe.py', 'scripts/test-manifest.py', 'scripts/test-pilpgmrecover.py', 'scripts/test-r01trace.py', 'scripts/test-r1214trace.py', 'scripts/test-repro8.py', 'scripts/test-rowstriage.py']
OVERALL FAIL (2 fail)
```

## 2. Ground truth (live, `logs/phase-shafix10-groundtruth.log`, at HEAD afeb3279…)

- `scripts/stage-drivers.py` worktree sha256 `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  (DSDTFIX merged8, per SHAFIX3); live HEAD blob (`git show HEAD:…`) identical
  `7b45ef9c…` at start and end. Remote==HEAD PASS throughout.
- COMMIT blobs unchanged/historical: push28 `scripts/stage-drivers.py`
  = `db6c118e…5831` (harness `STAGE_DRIVERS_SHA`, PASS pre-fix); push29
  = `db6c118e…5831` (PASS pre-fix); both commits' `check-acpi.py` and
  `fd-build-windows11.sh` HEAD+COMMIT = `1a70f677…7ad48` / `f047066b…695e` (PASS pre-fix).
- Excluded-tree: HEAD tree bad=15 (push28) / 15 (push29) — later lanes
  legitimately pushed those files after the push28/29 commits. COMMIT trees
  bad=0 for both (post-fix PASS); whitelist present in COMMIT and HEAD;
  diff==expected (6/4 files).

## 3. Token fixes (minimal, harness-only; intent preserved)

Both harnesses, same SHAFIX5 pattern:

- New `STAGE_DRIVERS_HEAD_SHA = 7b45ef9c…` (+supersession comment) used only
  by `stage-drivers-sha-git-show-HEAD`; `STAGE_DRIVERS_SHA` retained for the
  immutable COMMIT-blob check (db6c118e… both).
  Docstring HEAD sha updated.
- `excluded-absent-tree` now checks COMMIT tree instead of HEAD tree
  (+2-line comment): exclusions held at push time; HEAD tree legitimately
  carries later-pushed lane files. Seed injection still targets the checked
  tree, so `--seed` still FAILs.
- Untouched: COMMIT/PARENT, check-acpi sha (HEAD+COMMIT), fd11 sha
  (HEAD+COMMIT), whitelist/diff asserts, excluded sets/diff check, blob-size
  and remote==HEAD checks.

No other files edited.

## 4. Post-fix verification

| Run | test-push28.py | test-push29.py | Logs |
|---|---|---|---|
| default post-fix | PASS rc0 | PASS rc0 | `logs/phase-shafix10-harness-push28.log`, `…-push29.log` |
| seed post-fix (`--seed`) | FAIL rc1 expected (`excluded-absent-tree bad=['config/a71.env']`) | FAIL rc1 expected (same) | `logs/phase-shafix10-seed-push28.log`, `…-push29.log` |
| default post-cleanup | PASS rc0 | PASS rc0 | `logs/phase-shafix10-harness-push28-postclean.log`, `…-push29-postclean.log` |
| seed post-cleanup | FAIL rc1 expected | FAIL rc1 expected | `logs/phase-shafix10-seed-push28-postclean.log`, `…-push29-postclean.log` |

Post-cleanup rc lines in `logs/phase-shafix10-cleanup.log`
(push28-postclean rc=0, push29-postclean rc=0, seeds rc=1; stage sha still
`7b45ef9c…`, HEAD at post-cleanup `afeb32793683…`).

## 5. Cleanup / deliverables

- `tmp/phase-shafix10/` deleted, verified absent; no `tmp/phase-push28|29/`
  created by either harness (`logs/phase-shafix10-cleanup.log`).
- Deliverables: edited `scripts/test-push28.py`, `scripts/test-push29.py`,
  this audit, `logs/phase-shafix10-*.log` (groundtruth, repro ×2, harness ×2,
  seed ×2, postclean harness/seed ×4, cleanup).
