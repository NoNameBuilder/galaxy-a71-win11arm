# PUSH46-AUDIT — whitelist commit+push since 448868de (push45)

## Commit / remote proof

- Parent (push45 commit): `448868de351e6f73f51f9b0a01c710797218131f`
- Commit: `08268619d05374932c5dc1bb7b660a8c47c561f4`
- Subject: `work: PMIC time keys negative, push20/21 harness HEAD scoping, VERIFY4 post-DSDTFIX, push45 record`
- Push: no-force `git push origin main` → rc 0
  (`448868d..0826861 main -> main`, `logs/phase-push46-push.log`)
- Remote verify: `git ls-remote origin HEAD` =
  `08268619d05374932c5dc1bb7b660a8c47c561f4 HEAD` == `git rev-parse HEAD`
  (`logs/phase-push46-status.log`)
- checker blob sha256 (`git show HEAD:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- stage-drivers blob sha256 (`git show HEAD:scripts/stage-drivers.py`):
  `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39` (matches expected)
- fd-build-windows11 blob sha256 (`git show HEAD:scripts/fd-build-windows11.sh`):
  `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` (matches expected)
- Evidence: `logs/phase-push46-{preguard,commit,push,status,harness,seed,harness-postcleanup,cleanup}.log`

## Staged / committed files (9 whitelist)

`git add --sparse -- <9 present whitelist paths>` (never `-A`/force).
Pre-guard PASS: HEAD == `448868de351e6f73f51f9b0a01c710797218131f`
(`logs/phase-push46-preguard.log`).
Pre-commit staged set == whitelist exactly (set), no excluded path staged,
61869 bytes diff total, none >1MB (`logs/phase-push46-preguard.log`).
Commit stat: 9 files, 1074 insertions(+), 7 deletions(-)
(`logs/phase-push46-commit.log`).

| File | Change |
|---|---|
| PUSH45-AUDIT.md | new |
| scripts/test-push45.py | new |
| acpi/PMICTIME-AUDIT.md | new |
| scripts/test-pmictime.py | new |
| SHAFIX6-AUDIT.md | new |
| scripts/test-push20.py | modified |
| scripts/test-push21.py | modified |
| VERIFY4-AUDIT.md | new |
| scripts/test-verify4.py | new |

## Exclusions held

- Not staged/committed: SECLOGFD/HOBLINE/MEMMAPFD/HOSTGUIDE/SHAFIX7/
  EFIRT/STOCKAP lane files; `config/a71.env`; `vendor/**`; `tmp/**`;
  `logs/**`; `out/**`.
  Harness asserts hard-exclude tokens (`seclogfd`/`hobline`/`memmapfd`/
  `hostguide`/`shafix7`/`efirt`/`stockap`), `config/a71.env` exact,
  and `vendor/`+`tmp/`+`out/` prefixes absent from tree+diff
  (`logs/**` diff-only because historical logs are in tree; sibling
  modified files diff-only because they are in the historical tree).
- Sibling files present in worktree at/after commit time (modified
  `acpi/ASSERTSCAN-AUDIT.md`, `scripts/fd-build-windows9.sh`,
  `scripts/test-amssrecover.py`, `scripts/test-push18.py`,
  `scripts/test-push19.py`, `scripts/test-push22.py`,
  `scripts/test-push23.py`, `scripts/test-winpe-image.py`; untracked
  HOSTGUIDE/MEMMAPFD/SHAFIX7/HOBLINE lane files and other audits/tests)
  left untouched and uncommitted (except this lane's deliverables
  `PUSH46-AUDIT.md`, `scripts/test-push46.py`, `logs/phase-push46-*.log`).

## Harness

- `scripts/test-push46.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, checker sha256 via
  `git show` (HEAD+commit) == expected `1a70f677…`, stage-drivers sha256 via
  `git show` (HEAD+commit) == expected `7b45ef9c…`,
  fd-build-windows11 sha256 via `git show` (HEAD+commit) == expected
  `f047066b…`, whitelist 9/9 in commit+HEAD tree,
  diff (448868de..commit) == 9 expected whitelist files exactly,
  excluded absent from tree+diff (incl.
  SECLOGFD/HOBLINE/MEMMAPFD/HOSTGUIDE/SHAFIX7/EFIRT/STOCKAP tokens,
  `config/a71.env`, `vendor/**`, `tmp/`+`out/` tree prefixes, `logs/**`
  diff-only), blobs ≤1MiB, `remote==HEAD` via ls-remote → OVERALL PASS
  (exit 0, `logs/phase-push46-harness.log`).
- Seed: `python3 scripts/test-push46.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required, `logs/phase-push46-seed.log`).
- Harness re-run PASS post-cleanup in
  `logs/phase-push46-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push46/` created for scratch, removed at end of lane (verified
  absent in `logs/phase-push46-cleanup.log`); no other scratch. Logs + audit
  + harness are the deliverables, left uncommitted on disk.
