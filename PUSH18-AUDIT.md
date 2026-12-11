# PUSH18-AUDIT — whitelist commit+push since ca5a23e

## Commit / remote proof

- Parent (snapshot base): `ca5a23eee21120d27496997110c8f43c075081dc`
- Commit: `b1bafde218f414364d336fb6ad57caebf039bb6f`
- Subject: `work: ValidateMemoryMap ruled out, WinPE deploy reconcile, touch staging spec, push17 record`
- Push: no-force `git push origin HEAD` → rc 0
  (`ca5a23e..b1bafde HEAD -> main`)
- Remote verify: `git ls-remote origin HEAD` =
  `b1bafde218f414364d336fb6ad57caebf039bb6f HEAD` == `git rev-parse HEAD`
  (`logs/phase-push18-lsremote.log`)
- check-acpi blob sha256 (`git show HEAD:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- stage-drivers blob sha256 (`git show HEAD:scripts/stage-drivers.py`):
  `01e368c6a3d828f9f1d1786a7714f697eab9a90e32d7ef3d8f1fe438a2e1ece3` (matches expected, pre-touchint)
- Evidence: `logs/phase-push18-{commit,lsremote,harness,seed,harness-postcleanup,cleanup}.log`

## Staged / committed files (9 whitelist present, 9 in diff)

`git add --sparse -- <9 present whitelist paths>` (never `-A`).
Pre-commit `git diff --cached --stat` == commit stat: 9 files,
1944 insertions(+), 0 deletions(-), 100,492 bytes total staged blob size
(largest `scripts/test-valmem.py` 24,004 bytes; none >1MB).
Staged set verified == whitelist exactly, no excluded path staged, before commit.

| File | Change |
|---|---|
| PUSH17-AUDIT.md | new |
| WINPEDEPLOY-AUDIT.md | new |
| acpi/TOUCHSTAGE-AUDIT.md | new |
| acpi/VALMEM-AUDIT.md | new |
| patches/stage-drivers-touchfix.patch | new |
| scripts/test-push17.py | new |
| scripts/test-touchstage.py | new |
| scripts/test-valmem.py | new |
| scripts/test-winpeploy.py | new |

## Exclusions held

- Not staged/committed: CHKSUM/DXEPOST/SCRIPTDIFF/UKESTAGE/TOUCHVENDOR/
  TOUCHINT/GUIDE3 lane files, `scripts/stage-drivers.py` (TOUCHINT editing),
  `TEST-GUIDE.md` (GUIDE3 editing), `config/a71.env`, `vendor/**`,
  `tmp/**`, `logs/**`, `out/**`.
  Harness asserts these paths/prefixes/tokens absent from commit diff and
  never-tracked paths absent from HEAD tree (historical
  `scripts/stage-drivers.py`/`TEST-GUIDE.md`/`logs/**` tree paths are
  asserted diff-only; stage-drivers HEAD blob pinned pre-touchint).
- Sibling-lane untracked/modified files present in worktree at commit
  time (e.g. CHKSUM/SCRIPTDIFF/TOUCHINT/TOUCHVENDOR/FD11BUILD/
  PILPGMRECOVER audits+tests, `patches/fd11-defaults.patch`,
  `patches/stage-drivers-ukefix.patch`, modified `TEST-GUIDE.md`,
  `scripts/stage-drivers.py`, `scripts/fd-build-windows9.sh`,
  `scripts/test-winpe-image.py`, `scripts/test-assertscan.py`)
  left untouched and uncommitted.

## Harness

- `scripts/test-push18.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, check-acpi sha256 via
  `git show` (HEAD+commit) == expected `1a70f677…`, stage-drivers sha256 via
  `git show HEAD` == `01e368c6…`, whitelist 9/9 in commit+HEAD tree,
  diff (ca5a23e..commit) == 9 expected whitelist files exactly, excluded
  absent from tree+diff (incl. CHKSUM/DXEPOST/SCRIPTDIFF/UKESTAGE/
  TOUCHVENDOR/TOUCHINT/GUIDE3 tokens, `config/a71.env`, `vendor/**`,
  `tmp/`+`out/` tree prefixes, logs/stage-drivers/TEST-GUIDE diff-only),
  blobs ≤1MiB, `remote==HEAD` via ls-remote → OVERALL PASS (exit 0).
- Seed: `python3 scripts/test-push18.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required).
- Both runs logged in `logs/phase-push18-{harness,seed}.log`; harness re-run
  PASS post-cleanup in `logs/phase-push18-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push18/` created for scratch, removed at end of lane (verified
  absent); no other scratch. Logs + audit + harness are the deliverables,
  left uncommitted on disk.
