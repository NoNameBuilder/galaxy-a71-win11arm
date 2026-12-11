# PUSH19-AUDIT — whitelist commit+push since b1bafde

## Commit / remote proof

- Parent (snapshot base): `b1bafde218f414364d336fb6ad57caebf039bb6f`
- Commit: `00e825795e01f7502930012fcd46324fc0d50cb2`
- Subject: `work: CheckSum eliminated, touch trio staged, uke staging+fix patch, touchfix live record, push18`
- Push: no-force `git push origin HEAD` → rc 0
  (`b1bafde..00e8257 HEAD -> main`)
- Remote verify: `git ls-remote origin HEAD` =
  `00e825795e01f7502930012fcd46324fc0d50cb2 HEAD` == `git rev-parse HEAD`
  (`logs/phase-push19-lsremote.log`)
- check-acpi blob sha256 (`git show HEAD:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- Evidence: `logs/phase-push19-{commit,lsremote,harness,seed,harness-postcleanup,cleanup}.log`

## Staged / committed files (11 whitelist present, 11 in diff)

`git add --sparse -- <11 present whitelist paths>` (never `-A`).
Pre-commit `git diff --cached --stat` == commit stat: 11 files,
1473 insertions(+), 0 deletions(-), 71,860 bytes total staged blob size
(largest `acpi/CHKSUM-AUDIT.md` 12,360 bytes; none >1MB, total <1MB).
Staged set verified == whitelist exactly, no excluded path staged, before commit.
CHKSUM audit actual path verified present: `acpi/CHKSUM-AUDIT.md`
(root `CHKSUM-AUDIT.md` absent).

| File | Change |
|---|---|
| PUSH18-AUDIT.md | new |
| TOUCHINT-AUDIT.md | new |
| TOUCHVENDOR-AUDIT.md | new |
| acpi/CHKSUM-AUDIT.md | new |
| acpi/UKESTAGE-AUDIT.md | new |
| patches/stage-drivers-ukefix.patch | new |
| scripts/test-chksum.py | new |
| scripts/test-push18.py | new |
| scripts/test-touchint.py | new |
| scripts/test-touchvendor.py | new |
| scripts/test-ukestage.py | new |

## Exclusions held

- Not staged/committed: DXEPOST/SCRIPTDIFF/GUIDE3/MEMPROT2/SECMAIN/UKEINT/AUDWIN
  lane files, `scripts/stage-drivers.py` (see below), `TEST-GUIDE.md`
  (GUIDE3 editing), `config/a71.env`, `vendor/**` (incl. fingertips556a trio),
  `tmp/**`, `logs/**`, `out/**`.
  Harness asserts these paths/prefixes/tokens absent from commit diff and
  never-tracked paths absent from HEAD tree (historical
  `scripts/stage-drivers.py`/`TEST-GUIDE.md`/`logs/**` tree paths are
  asserted diff-only; stage-drivers HEAD blob pinned, see below).
- `scripts/stage-drivers.py` exclusion state: HEAD blob (parent `b1bafde`
  and commit `00e8257`) sha256 =
  `01e368c6a3d828f9f1d1786a7714f697eab9a90e32d7ef3d8f1fe438a2e1ece3`
  (27,290 bytes, unchanged by push19, pinned in harness). Live worktree file
  is modified vs HEAD (`git status` showed ` M scripts/stage-drivers.py` at
  stage/commit time): sha256 =
  `070ccd46f3af7bd1695320f2f11d23d7493fad68747a72ad298c2365cd54949d`
  (27,509 bytes, stable across probes in this lane; sibling UKEINT lane
  editing, `scripts/test-ukeint.py` present untracked). The brief's
  hypothesised `5471eb7c…` live sha was not observed; actual live sha above.
  Excluded this round per instructions — the push lane after UKEINT lands
  handles `scripts/stage-drivers.py`; left untouched and uncommitted here.
- Sibling-lane untracked/modified files present in worktree at commit
  time (modified `TEST-GUIDE.md`, `acpi/ASSERTSCAN-AUDIT.md`,
  `scripts/fd-build-windows9.sh`, `scripts/stage-drivers.py`,
  `scripts/test-assertscan.py`, `scripts/test-winpe-image.py`; untracked
  FD11BUILD/GUIDE3/PILPGMRECOVER/SCRIPTDIFF audits+tests,
  `patches/fd11-defaults.patch`, `scripts/test-dxepost.py`,
  `scripts/test-fd11build.py`, `scripts/test-guide3.py`,
  `scripts/test-pilpgmrecover.py`, `scripts/test-scriptdiff.py`,
  `scripts/test-ukeint.py`) left untouched and uncommitted.

## Harness

- `scripts/test-push19.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, check-acpi sha256 via
  `git show` (HEAD+commit) == expected `1a70f677…`, stage-drivers sha256 via
  `git show HEAD` == `01e368c6…`, whitelist 11/11 in commit+HEAD tree,
  diff (b1bafde..commit) == 11 expected whitelist files exactly, excluded
  absent from tree+diff (incl. DXEPOST/SCRIPTDIFF/GUIDE3/UKEINT/MEMPROT2/
  SECMAIN/AUDWIN/FD11BUILD/PILPGMRECOVER tokens, `config/a71.env`,
  `vendor/**`, `tmp/`+`out/` tree prefixes, logs/stage-drivers/TEST-GUIDE
  diff-only), blobs ≤1MiB, `remote==HEAD` via ls-remote → OVERALL PASS (exit 0).
- Seed: `python3 scripts/test-push19.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required).
- Both runs logged in `logs/phase-push19-{harness,seed}.log`; harness re-run
  PASS post-cleanup in `logs/phase-push19-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push19/` created for scratch, removed at end of lane (verified
  absent); no other scratch. Logs + audit + harness are the deliverables,
  left uncommitted on disk.
