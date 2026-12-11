# PUSH17-AUDIT — whitelist commit+push since 45a6494

## Commit / remote proof

- Parent (snapshot base): `45a6494c4cd4127778a66457d2e20907a77eb3b2`
- Commit: `ca5a23eee21120d27496997110c8f43c075081dc`
- Subject: `work: ISO hunt negative, drivers verify PASS, bisect protocol, push16 record`
- Push: no-force `git push origin HEAD` → rc 0 (`logs/phase-push17-push.log`,
  `45a6494..ca5a23e HEAD -> main`)
- Remote verify: `git ls-remote origin HEAD` =
  `ca5a23eee21120d27496997110c8f43c075081dc HEAD` == `git rev-parse HEAD`
  (`logs/phase-push17-lsremote.log`)
- check-acpi blob sha256 (`git show ca5a23e…:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- stage-drivers blob sha256 (`git show ca5a23e…:scripts/stage-drivers.py`):
  `01e368c6a3d828f9f1d1786a7714f697eab9a90e32d7ef3d8f1fe438a2e1ece3` (matches expected)
- Evidence: `logs/phase-push17-{add,staged,commit,push,lsremote,harness,seed,harness-postcleanup}.log`

## Staged / committed files (8 whitelist present, 8 in diff)

`git add --sparse -- <8 present whitelist paths>` (never `-A`).
Pre-commit `git diff --cached --stat` == commit stat: 8 files,
1170 insertions(+), 0 deletions(-), 55,001 bytes total staged blob size
(largest `BISECT-PROTOCOL.md` 17,806 bytes; none >1MB).
Staged set verified == whitelist exactly, no excluded path staged, before commit.

| File | Change |
|---|---|
| BISECT-PROTOCOL.md | new |
| ISOHUNT-AUDIT.md | new |
| PUSH16-AUDIT.md | new |
| VERIFYDRV-AUDIT.md | new |
| scripts/test-bisectproto.py | new |
| scripts/test-isohunt.py | new |
| scripts/test-push16.py | new |
| scripts/test-verifydrv.py | new |

## Exclusions held

- Not staged/committed: CHKSUM/WINPEDEPLOY/VALMEM/TOUCHSTAGE/DXEPOST/
  SCRIPTDIFF/UKESTAGE lane files, FD11BUILD/PILPGMRECOVER sibling lane
  files, `config/a71.env`, `vendor/**`, `tmp/**`, `logs/**`, `out/**`.
  Harness asserts these paths/prefixes/tokens absent from commit
  tree+diff (historical `logs/**` tree `.txt` paths are asserted
  diff-only).
- Sibling-lane untracked/modified files present in worktree at commit
  time (e.g. FD11BUILD/PILPGMRECOVER/WINPEDEPLOY/VALMEM/TOUCHSTAGE
  audits+tests, test-chksum test, `patches/stage-drivers-touchfix.patch`,
  modified `scripts/fd-build-windows9.sh`,
  `scripts/test-winpe-image.py`) left untouched and uncommitted.

## Harness

- `scripts/test-push17.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, check-acpi sha256 via
  `git show` == expected `1a70f677…`, stage-drivers sha256 via `git show` ==
  `01e368c6…`, whitelist 8/8 in commit+HEAD tree, diff (45a6494..commit)
  == 8 expected whitelist files exactly, excluded absent from
  tree+diff (incl. CHKSUM/WINPEDEPLOY/VALMEM/TOUCHSTAGE/DXEPOST/
  SCRIPTDIFF/UKESTAGE tokens, FD11BUILD/PILPGMRECOVER sibling files,
  `config/a71.env`, `vendor/**`, `tmp/`+`out/` tree prefixes,
  logs diff-only), blobs ≤1MiB, `remote==HEAD` via ls-remote → OVERALL PASS (exit 0).
- Seed: `python3 scripts/test-push17.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required).
- Both runs logged in `logs/phase-push17-{harness,seed}.log`; harness re-run
  PASS post-cleanup in `logs/phase-push17-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push17/` created for scratch, removed at end of lane (verified
  absent); no other scratch. Logs + audit + harness are the deliverables,
  left uncommitted on disk.
