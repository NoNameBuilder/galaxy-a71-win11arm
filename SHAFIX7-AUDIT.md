# SHAFIX7 audit — test-push22.py + test-push23.py stale-token fixes (host-only)

Lane SHAFIX7. Host-only harness edits, ONLY the 2 chosen `scripts/test-*.py`
edited; no device ops, no artifact/source-script edits, no mutating git ops
(harness-internal read-only `git show/ls-tree/ls-remote` only). Own scratch
only `tmp/phase-shafix7/`, deleted at end, verified absent
(`logs/phase-shafix7-cleanup.log`).

Selection: HARNSWEEP top stale list #6 `test-push18.py..test-push26.py`
(stage-drivers-sha-git-show-HEAD live ≠ recorded), after push20/push21
finished in SHAFIX6. Next two in order (HARNSWEEP `logs/phase-harnsweep-rc.log`
lines 115/116, immediately after push20/21 at 113/114)
= `test-push22.py`, `test-push23.py`. Both re-confirmed FAIL rc1 stale-token
pre-fix. No missing-fixture/env skips needed; excluded fixed set untouched.

HEAD: start `6c8a13f5a96360e8b126b7636bae3528581fa5fe`, end
`448868de351e6f73f51f9b0a01c710797218131f` — HEAD moved mid-lane when sibling
PUSH45 landed+pushed. The SHAFIX5-pattern fix pins the HEAD *blob* sha
(`7b45ef9c…`), not the HEAD commit sha, so the move did not break intent:
post-fix/post-cleanup runs at the new HEAD PASS, blob shas unchanged (see §2/§4).
Residual race (unchanged from SHAFIX5/6, not introduced here): the untouched
`check-acpi`/`fd-build-windows11` HEAD-blob, `whitelist-in-head-tree`, and
`remote==HEAD` asserts are HEAD-commit-sensitive — a future commit touching
those blobs/paths, or landing locally unpushed, would FAIL them transiently.

## 1. Repro (pre-fix, verbatim, at HEAD 6c8a13f5…)

`python3 scripts/test-push22.py` rc=1 (`logs/phase-shafix7-repro-test-push22.log`), 2 fails:

```
FAIL stage-drivers-sha-git-show-HEAD 7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39
FAIL excluded-absent-tree bad=['FD11BUILD2-AUDIT.md', 'FLASHREADY-AUDIT.md', 'FLASHREADY2-AUDIT.md', 'GUIDE4-AUDIT.md', 'acpi/AUDWIN-AUDIT.md', 'acpi/CHKSUM2-AUDIT.md', 'acpi/CPUDXE-AUDIT.md', 'acpi/EXCHANDLER-AUDIT.md', 'acpi/MEMPROT3-AUDIT.md', 'patches/audio-subsys-fix.patch', 'scripts/test-audwin.py', 'scripts/test-chksum2.py', 'scripts/test-cpudxe.py', 'scripts/test-exchandler.py', 'scripts/test-fd11build2.py', 'scripts/test-flashready.py', 'scripts/test-flashready2.py', 'scripts/test-guide4.py', 'scripts/test-memprot3.py', 'scripts/test-pilpgmrecover.py']
OVERALL FAIL (2 fail)
```

`python3 scripts/test-push23.py` rc=1 (`logs/phase-shafix7-repro-test-push23.log`), 2 fails:

```
FAIL stage-drivers-sha-git-show-HEAD 7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39
FAIL excluded-absent-tree bad=['FD11BUILD2-AUDIT.md', 'acpi/AUDWIN-AUDIT.md', 'acpi/CHKSUM2-AUDIT.md', 'acpi/CPUDXE-AUDIT.md', 'acpi/GAP529-AUDIT.md', 'acpi/MEMPROT3-AUDIT.md', 'acpi/PILWIN-AUDIT.md', 'patches/audio-subsys-fix.patch', 'scripts/test-audwin.py', 'scripts/test-chksum2.py', 'scripts/test-cpudxe.py', 'scripts/test-fd11build2.py', 'scripts/test-gap529.py', 'scripts/test-memprot3.py', 'scripts/test-pilpgmrecover.py', 'scripts/test-pilwin.py']
OVERALL FAIL (2 fail)
```

## 2. Ground truth (live, `logs/phase-shafix7-groundtruth.log`, at HEAD 6c8a13f5…)

- `scripts/stage-drivers.py` worktree sha256 `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  (DSDTFIX merged8, per SHAFIX3); live HEAD blob (`git show HEAD:…`) identical
  `7b45ef9c…` at both HEADs (re-verified in post-fix harness logs at 448868de…).
  HEAD commit at ground-truth time `6c8a13f5a96360e8b126b7636bae3528581fa5fe`,
  remote==HEAD PASS pre-fix.
- COMMIT blobs unchanged/historical: both commits' `scripts/stage-drivers.py`
  = `070ccd46…4949d` (harness `STAGE_DRIVERS_SHA`, PASS pre-fix); both
  `check-acpi.py` and `fd-build-windows11.sh` HEAD+COMMIT
  = `1a70f677…7ad48` / `f047066b…695e` (PASS pre-fix, and still PASS at new HEAD).
- Excluded-tree: HEAD tree bad=20 (push22 tokens) / 16 (push23) — later lanes
  legitimately pushed those files after the push22/23 commits. COMMIT trees
  bad=0 for both; whitelist present in COMMIT and HEAD; diff==expected (9 files).

## 3. Token fixes (minimal, harness-only; intent preserved)

Both harnesses, same SHAFIX5 pattern:

- New `STAGE_DRIVERS_HEAD_SHA = 7b45ef9c…` (+supersession comment) used only
  by `stage-drivers-sha-git-show-HEAD`; `STAGE_DRIVERS_SHA = 070ccd46…`
  retained for the immutable COMMIT-blob check. Docstring HEAD sha updated.
- `excluded-absent-tree` now checks COMMIT tree instead of HEAD tree
  (+2-line comment): exclusions held at push time; HEAD tree legitimately
  carries later-pushed lane files. Seed injection still targets the checked
  tree, so `--seed` still FAILs.
- Untouched: COMMIT/PARENT, check-acpi sha (HEAD+COMMIT), fd11 sha
  (HEAD+COMMIT), whitelist/diff asserts, excluded sets/diff check, blob-size
  and remote==HEAD checks.

No other files edited.

## 4. Post-fix verification

Pre-cleanup default/seed runs completed at the new HEAD 448868de… (moved
mid-lane); post-cleanup runs also at 448868de…, remote==HEAD PASS.

| Run | test-push22.py | test-push23.py | Logs |
|---|---|---|---|
| default post-fix | PASS rc0 | PASS rc0 | `logs/phase-shafix7-harness-push22.log`, `…-push23.log` |
| seed post-fix (`--seed`) | FAIL rc1 expected (`excluded-absent-tree bad=['config/a71.env']`) | FAIL rc1 expected (same) | `logs/phase-shafix7-seed-push22.log`, `…-push23.log` |
| default post-cleanup | PASS rc0 | PASS rc0 | `logs/phase-shafix7-harness-push22-postclean.log`, `…-push23-postclean.log` |
| seed post-cleanup | FAIL rc1 expected | FAIL rc1 expected | `logs/phase-shafix7-seed-push22-postclean.log`, `…-push23-postclean.log` |

Post-cleanup rc lines in `logs/phase-shafix7-cleanup.log`
(push22-postclean rc=0, push23-postclean rc=0, seeds rc=1; stage sha still
`7b45ef9c…`, HEAD start/end recorded).

## 5. Cleanup / deliverables

- `tmp/phase-shafix7/` deleted, verified absent; no `tmp/phase-push22|23/`
  created by either harness (`logs/phase-shafix7-cleanup.log`).
- Deliverables: edited `scripts/test-push22.py`, `scripts/test-push23.py`,
  this audit, `logs/phase-shafix7-*.log` (groundtruth, repro ×2, harness ×2,
  seed ×2, postclean harness/seed ×4, cleanup).
