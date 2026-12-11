# SHAFIX6 audit — test-push20.py + test-push21.py stale-token fixes (host-only)

Lane SHAFIX6. Host-only harness edits, ONLY the 2 chosen `scripts/test-*.py`
edited; no device ops, no artifact/source-script edits, no mutating git ops
(harness-internal read-only `git show/ls-tree/ls-remote` only). Own scratch
only `tmp/phase-shafix6/`, deleted at end, verified absent
(`logs/phase-shafix6-cleanup.log`).

Selection: HARNSWEEP top stale list #6 `test-push18.py..test-push26.py`
(stage-drivers-sha-git-show-HEAD live ≠ recorded), after push18/push19
finished in SHAFIX5. Next two in order (HARNSWEEP FAIL table sweep #94/#95)
= `test-push20.py`, `test-push21.py`. Both re-confirmed FAIL rc1 stale-token
pre-fix. No missing-fixture/env skips needed; excluded fixed set untouched.

## 1. Repro (pre-fix, verbatim)

`python3 scripts/test-push20.py` rc=1 (`logs/phase-shafix6-repro-test-push20.log`), 2 fails:

```
FAIL stage-drivers-sha-git-show-HEAD 7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39
FAIL excluded-absent-tree bad=['ESPDEST-AUDIT.md', 'FD11BUILD2-AUDIT.md', 'FD11DEFINT-AUDIT.md', 'VERIFY2-AUDIT.md', 'acpi/AUDWIN-AUDIT.md', 'acpi/CHKSUM2-AUDIT.md', 'acpi/DXEPOST-AUDIT.md', 'acpi/MEMPROT2-AUDIT.md', 'acpi/SECMAIN-AUDIT.md', 'scripts/test-audwin.py', 'scripts/test-chksum2.py', 'scripts/test-dxepost.py', 'scripts/test-espdest.py', 'scripts/test-fd11build2.py', 'scripts/test-fd11defint.py', 'scripts/test-memprot2.py', 'scripts/test-pilpgmrecover.py', 'scripts/test-secmain.py', 'scripts/test-verify2.py']
OVERALL FAIL (2 fail)
```

`python3 scripts/test-push21.py` rc=1 (`logs/phase-shafix6-repro-test-push21.log`), 2 fails:

```
FAIL stage-drivers-sha-git-show-HEAD 7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39
FAIL excluded-absent-tree bad=['ESPDEST-AUDIT.md', 'FD11BUILD2-AUDIT.md', 'VERIFY2-AUDIT.md', 'acpi/AUDWIN-AUDIT.md', 'acpi/CHKSUM2-AUDIT.md', 'acpi/CPUDXE-AUDIT.md', 'acpi/MEMPROT2-AUDIT.md', 'acpi/SECMAIN-AUDIT.md', 'patches/audio-subsys-fix.patch', 'scripts/test-audwin.py', 'scripts/test-chksum2.py', 'scripts/test-cpudxe.py', 'scripts/test-espdest.py', 'scripts/test-fd11build2.py', 'scripts/test-memprot2.py', 'scripts/test-pilpgmrecover.py', 'scripts/test-secmain.py', 'scripts/test-verify2.py']
OVERALL FAIL (2 fail)
```

## 2. Ground truth (live, `logs/phase-shafix6-groundtruth.log`)

- `scripts/stage-drivers.py` worktree sha256 `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  (DSDTFIX merged8, per SHAFIX3); live HEAD blob (`git show HEAD:…`) identical
  `7b45ef9c…`. HEAD commit `6c8a13f5a96360e8b126b7636bae3528581fa5fe`,
  remote==HEAD PASS pre-fix.
- COMMIT blobs unchanged/historical: both commits' `scripts/stage-drivers.py`
  = `070ccd46…4949d` (harness `STAGE_DRIVERS_SHA`, PASS pre-fix); both
  `check-acpi.py` HEAD+COMMIT = `1a70f677…7ad48` (PASS pre-fix). push21
  `fd-build-windows11.sh` HEAD+COMMIT = `f047066b…695e` (PASS pre-fix).
- Excluded-tree: HEAD tree bad=19 (push20 tokens) / 18 (push21) — later lanes
  legitimately pushed those files after the push20/21 commits. COMMIT trees
  bad=0 for both; whitelist present in COMMIT and HEAD; diff==expected.

## 3. Token fixes (minimal, harness-only; intent preserved)

Both harnesses, same SHAFIX5 pattern:

- New `STAGE_DRIVERS_HEAD_SHA = 7b45ef9c…` (+supersession comment) used only
  by `stage-drivers-sha-git-show-HEAD`; `STAGE_DRIVERS_SHA = 070ccd46…`
  retained for the immutable COMMIT-blob check. Docstring HEAD sha updated.
- `excluded-absent-tree` now checks COMMIT tree instead of HEAD tree
  (+2-line comment): exclusions held at push time; HEAD tree legitimately
  carries later-pushed lane files. Seed injection still targets the checked
  tree, so `--seed` still FAILs.
- Untouched: COMMIT/PARENT, check-acpi sha (HEAD+COMMIT), push21 fd11 sha
  (HEAD+COMMIT), whitelist/diff asserts, excluded sets/diff check, blob-size
  and remote==HEAD checks.

No other files edited.

## 4. Post-fix verification

| Run | test-push20.py | test-push21.py | Logs |
|---|---|---|---|
| default post-fix | PASS rc0 | PASS rc0 | `logs/phase-shafix6-harness-push20.log`, `…-push21.log` |
| seed post-fix (`--seed`) | FAIL rc1 expected (`excluded-absent-tree bad=['config/a71.env']`) | FAIL rc1 expected (same) | `logs/phase-shafix6-seed-push20.log`, `…-push21.log` |
| default post-cleanup | PASS rc0 | PASS rc0 | `logs/phase-shafix6-harness-push20-postclean.log`, `…-push21-postclean.log` |
| seed post-cleanup | FAIL rc1 expected | FAIL rc1 expected | `logs/phase-shafix6-seed-push20-postclean.log`, `…-push21-postclean.log` |

Post-cleanup rc lines in `logs/phase-shafix6-cleanup.log`
(push20-postclean rc=0, push21-postclean rc=0, seeds rc=1; stage sha still
`7b45ef9c…`).

## 5. Cleanup / deliverables

- `tmp/phase-shafix6/` deleted, verified absent; no `tmp/phase-push20|21/`
  created by either harness (`logs/phase-shafix6-cleanup.log`).
- Deliverables: edited `scripts/test-push20.py`, `scripts/test-push21.py`,
  this audit, `logs/phase-shafix6-*.log` (groundtruth, repro ×2, harness ×2,
  seed ×2, postclean harness/seed ×4, cleanup).
