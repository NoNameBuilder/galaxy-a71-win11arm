# PUSH37-AUDIT — whitelist commit+push since fed0966 (push36)

## Commit / remote proof

- Parent (push36 commit): `fed09660dfe9b5f85774159726cc45b1d83f6bab`
- Commit: `6ae2fbbf5baa0df17917800cea6f9a20d434dcc3`
- Subject: `work: assert-scan harness FD11 sha fix, guide3 harness token fix, push36 record`
- Push: no-force `git push origin main` → rc 0
  (`fed0966..6ae2fbb main -> main`, `logs/phase-push37-push.log`)
- Remote verify: `git ls-remote origin HEAD` =
  `6ae2fbbf5baa0df17917800cea6f9a20d434dcc3 HEAD` == `git rev-parse HEAD`
  (`logs/phase-push37-lsremote.log`)
- checker blob sha256 (`git show HEAD:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- stage-drivers blob sha256 (`git show HEAD:scripts/stage-drivers.py`):
  `db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831`
  (matches expected)
- fd-build-windows11 blob sha256 (`git show HEAD:scripts/fd-build-windows11.sh`):
  `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` (matches expected)
- Evidence: `logs/phase-push37-{probe,precheck,pre-assertscan,pre-guide3,pre-push36,sizes,add,staged,stagedstat,commit,head,commitdiff,commit-run,push,lsremote,status,commitstat,harness,seed,harness-postcleanup,cleanup}.log`

## Staged / committed files (6 whitelist present, 6 in diff)

`git add --sparse -- <6 present whitelist paths>` (never `-A`/force).
Pre-commit staged set == whitelist exactly, no excluded path staged.
Commit stat: 6 files, 571 insertions(+), 6 deletions(-), 48,087 bytes total
whitelist worktree size (largest `scripts/test-assertscan.py` 19,798 bytes;
none >1MB, total <1MB). (`logs/phase-push37-{sizes,staged,commit,commitstat}.log`)

| File | Change |
|---|---|
| PUSH36-AUDIT.md | new |
| scripts/test-push36.py | new |
| ASSERTSCANFIX-AUDIT.md | new |
| scripts/test-assertscan.py | modified |
| GUIDE3FIX-AUDIT.md | new |
| scripts/test-guide3.py | modified |

Pre-commit runs PASS: `scripts/test-assertscan.py` rc0 RESULT: PASS,
`scripts/test-guide3.py` rc0 37/37, `scripts/test-push36.py` rc0
(`logs/phase-push37-precheck.log`).

## Exclusions held

- Not staged/committed: PRODREHEARSE/PAGETBL/CAP128/PEPWIN/GCD2357/PRTC2
  lane files and other sibling lanes (FD11BUILD/PILPGMRECOVER/SCRIPTDIFF/
  AUDSTACK/BDSWIN); `config/a71.env`; `vendor/**`; `tmp/**`; `logs/**`;
  `out/**`. Harness asserts hard-exclude tokens/prefixes and sibling
  exact paths absent from tree+diff (`logs/**` diff-only because
  historical logs are in tree).
- Sibling files present in worktree at/after commit time (modified
  `acpi/ASSERTSCAN-AUDIT.md`, `scripts/fd-build-windows9.sh`,
  `scripts/test-winpe-image.py`; untracked FD11BUILD/PILPGMRECOVER/
  SCRIPTDIFF/AUDSTACK/BDSWIN/CAP128/GCD2357/PEPWIN/PRTC2 audits + tests
  incl `scripts/test-prodreh.py`, `patches/fd11-defaults.patch`,
  `patches/stage-drivers-audstack.patch`) left untouched and uncommitted
  (except this lane's deliverables `PUSH37-AUDIT.md`,
  `scripts/test-push37.py`, `logs/phase-push37-*.log`; see
  `logs/phase-push37-status.log`).

## Harness

- `scripts/test-push37.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, checker sha256 via
  `git show` (HEAD+commit) == expected `1a70f677…`, stage-drivers sha256 via
  `git show` (HEAD+commit) == expected `db6c118e…`,
  fd-build-windows11 sha256 via `git show` (HEAD+commit) == expected
  `f047066b…`, whitelist 6/6 in commit+HEAD tree, diff (fed0966..commit)
  == 6 expected whitelist files exactly, `scripts/test-assertscan.py` in
  HEAD PASSes (HEAD blob == worktree, subprocess rc0, `RESULT: PASS`),
  excluded absent from tree+diff (incl. PRODREHEARSE/PAGETBL/CAP128/
  PEPWIN/GCD2357 tokens, `config/a71.env`, `vendor/**`, `tmp/`+`out/`
  tree prefixes, `logs/**` diff-only), blobs ≤1MiB,
  `remote==HEAD` via ls-remote → OVERALL PASS (exit 0,
  `logs/phase-push37-harness.log`).
- Seed: `python3 scripts/test-push37.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required, `logs/phase-push37-seed.log`).
- Harness re-run PASS post-cleanup in
  `logs/phase-push37-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push37/` created for scratch, removed at end of lane (verified
  absent in `logs/phase-push37-cleanup.log`); no other scratch. Logs + audit
  + harness are the deliverables, left uncommitted on disk.
