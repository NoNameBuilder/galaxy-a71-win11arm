# PUSH44-AUDIT — whitelist commit+push since c82cfe4d (push43)

## Commit / remote proof

- Parent (push43 commit): `c82cfe4dcfdb2c6bb8eb3d87f67b4bafe72e280f`
- Commit: `6c8a13f5a96360e8b126b7636bae3528581fa5fe`
- Subject: `work: harness manifest pins 13/20, UEFI Null clock census, bisect FLASH-READY reverify, push43 record`
- Push: no-force `git push origin main` → rc 0
  (`c82cfe4..6c8a13f main -> main`, `logs/phase-push44-push.log`)
- Remote verify: `git ls-remote origin HEAD` =
  `6c8a13f5a96360e8b126b7636bae3528581fa5fe HEAD` == `git rev-parse HEAD`
  (`logs/phase-push44-push.log`, `logs/phase-push44-status.log`)
- checker blob sha256 (`git show HEAD:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- stage-drivers blob sha256 (`git show HEAD:scripts/stage-drivers.py`):
  `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  (matches expected; pre-guard == working-tree sha)
- fd-build-windows11 blob sha256 (`git show HEAD:scripts/fd-build-windows11.sh`):
  `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` (matches expected)
- Evidence: `logs/phase-push44-{preguard,stage,commit,push,status,harness,seed,harness-postcleanup,cleanup}.log`

## Staged / committed files (9 whitelist)

`git add --sparse -- <9 present whitelist paths>` (never `-A`/force).
Pre-guard PASS: HEAD == `c82cfe4dcfdb2c6bb8eb3d87f67b4bafe72e280f`
(`logs/phase-push44-preguard.log`).
Pre-commit staged set == whitelist exactly (set), no excluded path staged,
86,641 bytes total, none >1MB (`logs/phase-push44-stage.log`).
Commit stat: 9 files, 1,473 insertions(+), 4 deletions(-)
(`logs/phase-push44-{stage,commit,status}.log`).

| File | Change |
|---|---|
| PUSH43-AUDIT.md | new |
| scripts/test-push43.py | new |
| SHAFIX4-AUDIT.md | new |
| scripts/test-pilextrecover.py | modified |
| scripts/test-pilpgmrecover.py | new |
| acpi/RTCUEFI-AUDIT.md | new |
| scripts/test-rtc513uefi.py | new |
| FLASHREADY2-AUDIT.md | new |
| scripts/test-flashready2.py | new |

## Exclusions held

- Not staged/committed: SECASSERT/HANDLEDB/PUSH43PREP/SHAFIX5/SECLOGFD/
  GUIDE8/PMICTIME lane files; `TEST-GUIDE.md`; `config/a71.env`;
  `vendor/**`; `tmp/**`; `logs/**`; `out/**`.
  Harness asserts hard-exclude tokens/prefixes and sibling exact paths
  absent from tree+diff (`logs/**` diff-only because historical logs are
  in tree; `fd11build` diff-only because FD11BUILD2 files are in tree;
  modified sibling files diff-only because they are in the historical tree;
  `secassert`/`handledb`/`push43prep`/`shafix5`/`seclogfd`/`guide8`/
  `pmictime`/`shafix3`/`guide7` token tree+diff).
  PUSH43/SHAFIX4/RTCUEFI/FLASHREADY2/PILPGMRECOVER-test are whitelist in
  this push (removed from excluded tokens; `PILPGMRECOVER-AUDIT.md`
  exact path stays excluded).
- Sibling files present in worktree at/after commit time (see
  `logs/phase-push44-status.log` snapshot: modified
  `TEST-GUIDE.md`, `acpi/ASSERTSCAN-AUDIT.md`,
  `scripts/fd-build-windows9.sh`, `scripts/test-amssrecover.py`,
  `scripts/test-push18.py`, `scripts/test-push19.py`,
  `scripts/test-winpe-image.py`; untracked FD11BUILD/GUIDE7/
  PILPGMRECOVER/PRODREHEARSE/PUSH43PREP/SCRIPTDIFF/SHAFIX3/SHAFIX5/
  AUDSTACK/BDSWIN/HANDLEDB/HANGSYNTH3/PAGETBL/SECASSERT audits + tests,
  `patches/fd11-defaults.patch`, `patches/stage-drivers-audstack.patch`)
  left untouched and uncommitted
  (except this lane's deliverables `PUSH44-AUDIT.md`,
  `scripts/test-push44.py`, `logs/phase-push44-*.log`; see
  `logs/phase-push44-status.log`).

## Harness

- `scripts/test-push44.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, checker sha256 via
  `git show` (HEAD+commit) == expected `1a70f677…`, stage-drivers sha256 via
  `git show` (HEAD+commit) == expected `7b45ef9c…`,
  fd-build-windows11 sha256 via `git show` (HEAD+commit) == expected
  `f047066b…`, whitelist 9/9 in commit+HEAD tree, diff (c82cfe4d..commit)
  == 9 expected whitelist files exactly, excluded absent from tree+diff
  (incl. SECASSERT/HANDLEDB/PUSH43PREP/SHAFIX5/SECLOGFD/GUIDE8/PMICTIME tokens,
  `config/a71.env`, `vendor/**`, `tmp/`+`out/` tree prefixes,
  `logs/**` diff-only), blobs ≤1MiB, `remote==HEAD` via
  ls-remote → OVERALL PASS (exit 0, `logs/phase-push44-harness.log`).
- Seed: `python3 scripts/test-push44.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required, `logs/phase-push44-seed.log`).
- Harness re-run PASS post-cleanup in
  `logs/phase-push44-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push44/` created for scratch, removed at end of lane (verified
  absent in `logs/phase-push44-cleanup.log`); no other scratch. Logs + audit
  + harness are the deliverables, left uncommitted on disk.
