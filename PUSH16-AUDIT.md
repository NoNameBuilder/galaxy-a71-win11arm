# PUSH16-AUDIT — whitelist commit+push since 1941c10

## Commit / remote proof

- Parent (snapshot base): `1941c1000b3484224ec0360b9b9952b3e7e42d36`
- Commit: `45a6494c4cd4127778a66457d2e20907a77eb3b2`
- Subject: `work: taswimfix live, README refresh, touch driver found bindable, push15 record`
- Push: no-force `git push origin HEAD` → rc 0 (`logs/phase-push16-push.log`,
  `1941c10..45a6494 HEAD -> main`)
- Remote verify: `git ls-remote origin HEAD` =
  `45a6494c4cd4127778a66457d2e20907a77eb3b2 HEAD` == `git rev-parse HEAD`
  (`logs/phase-push16-lsremote.log`)
- check-acpi blob sha256 (`git show 45a6494…:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- stage-drivers blob sha256 (`git show 45a6494…:scripts/stage-drivers.py`):
  `01e368c6a3d828f9f1d1786a7714f697eab9a90e32d7ef3d8f1fe438a2e1ece3` (matches expected)
- Evidence: `logs/phase-push16-{add,staged,commit,push,lsremote,harness,seed,harness-postcleanup}.log`

## Staged / committed files (10 whitelist present, 10 in diff)

`git add --sparse -- <10 present whitelist paths>` (never `-A`).
Whitelist entry `TASWIMINT-AUDIT.md` is present only as
`acpi/TASWIMINT-AUDIT.md` (its sole on-disk location); staged there.
Pre-commit `git diff --cached --stat` == commit stat: 10 files,
1050 insertions(+), 32 deletions(-), 92,870 bytes total staged blob size
(largest `scripts/stage-drivers.py` 27,290 bytes; none >1MB).
Staged set verified == whitelist exactly, no excluded path staged, before commit.

| File | Change |
|---|---|
| PUSH15-AUDIT.md | new |
| README.md | modified |
| README2-AUDIT.md | new |
| acpi/TASWIMINT-AUDIT.md | new |
| acpi/TOUCHHUNT-AUDIT.md | new |
| scripts/stage-drivers.py | modified |
| scripts/test-push15.py | new |
| scripts/test-readme2.py | new |
| scripts/test-taswimint.py | new |
| scripts/test-touchhunt.py | new |

## Exclusions held

- Not staged/committed: CHKSUM/ISOHUNT/WINPEDEPLOY/VALMEM/TOUCHSTAGE/
  BISECTPROTO/VERIFYDRV lane files, BISECT-PROTOCOL/FD11BUILD/
  PILPGMRECOVER sibling lane files, `config/a71.env`, `vendor/**`,
  `tmp/**`, `logs/**`, `out/**`.
  Harness asserts these paths/prefixes/tokens absent from commit
  tree+diff (historical `logs/**` tree `.txt` paths are asserted
  diff-only).
- Sibling-lane untracked/modified files present in worktree at commit
  time (e.g. BISECT-PROTOCOL/FD11BUILD/ISOHUNT/PILPGMRECOVER/VERIFYDRV
  audits+tests, test-valmem/test-winpeploy/test-bisectproto tests,
  modified `scripts/fd-build-windows9.sh`,
  `scripts/test-winpe-image.py`) left untouched and uncommitted.

## Harness

- `scripts/test-push16.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, check-acpi sha256 via
  `git show` == expected `1a70f677…`, stage-drivers sha256 via `git show` ==
  `01e368c6…`, whitelist 10/10 in commit+HEAD tree, diff (1941c10..commit)
  == 10 expected whitelist files exactly, excluded absent from
  tree+diff (incl. CHKSUM/ISOHUNT/WINPEDEPLOY/VALMEM/TOUCHSTAGE/
  BISECTPROTO/VERIFYDRV tokens, BISECT-PROTOCOL/FD11BUILD/PILPGMRECOVER
  sibling files, `config/a71.env`, `vendor/**`, `tmp/`+`out/` tree prefixes,
  logs diff-only), blobs ≤1MiB, `remote==HEAD` via ls-remote → OVERALL PASS (exit 0).
- Seed: `python3 scripts/test-push16.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required).
- Both runs logged in `logs/phase-push16-{harness,seed}.log`; harness re-run
  PASS post-cleanup in `logs/phase-push16-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push16/` created for scratch, removed at end of lane (verified
  absent); no other scratch. Logs + audit + harness are the deliverables,
  left uncommitted on disk.
