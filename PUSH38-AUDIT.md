# PUSH38-AUDIT — whitelist commit+push since 6ae2fbb (push37)

## Commit / remote proof

- Parent (push37 commit): `6ae2fbbf5baa0df17917800cea6f9a20d434dcc3`
- Commit: `9e3f7f928d358f0e28255a18ac04260943f920ec`
- Subject: `work: descriptor cap128 origin, PEP0 plain bind, Gcd overflow closed, push37 record`
- Push: no-force `git push origin main` → rc 0
  (`6ae2fbb..9e3f7f9 main -> main`, `logs/phase-push38-push.log`)
- Remote verify: `git ls-remote origin HEAD` =
  `9e3f7f928d358f0e28255a18ac04260943f920ec HEAD` == `git rev-parse HEAD`
  (`logs/phase-push38-lsremote.log`, `logs/phase-push38-head.log`)
- checker blob sha256 (`git show HEAD:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- stage-drivers blob sha256 (`git show HEAD:scripts/stage-drivers.py`):
  `db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831`
  (matches expected)
- fd-build-windows11 blob sha256 (`git show HEAD:scripts/fd-build-windows11.sh`):
  `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` (matches expected)
- Evidence: `logs/phase-push38-{probe,pre-cap128,pre-pepwin,pre-gcd2357,pre-push37,prestaged,staged,stagedstat,commit,head,commitdiff,commitstat,push,lsremote,status,harness,seed,harness-postcleanup,cleanup}.log`

## Staged / committed files (8 whitelist present, 8 in diff)

`git add --sparse -- <8 present whitelist paths>` (never `-A`/force).
Pre-commit staged set == whitelist exactly, no excluded path staged.
Commit stat: 8 files, 1388 insertions(+), 75,451 bytes total
whitelist worktree size (largest `scripts/test-cap128.py` 11,988 bytes;
none >1MB, total <1MB). (`logs/phase-push38-{probe,staged,stagedstat,commit,commitstat}.log`)

| File | Change |
|---|---|
| PUSH37-AUDIT.md | new |
| scripts/test-push37.py | new |
| acpi/CAP128-AUDIT.md | new |
| scripts/test-cap128.py | new |
| acpi/PEPWIN-AUDIT.md | new |
| scripts/test-pepwin.py | new |
| acpi/GCD2357-AUDIT.md | new |
| scripts/test-gcd2357.py | new |

Pre-commit runs PASS: `scripts/test-cap128.py` rc0 (RESULT asserts=60 fails=0),
`scripts/test-pepwin.py` rc0, `scripts/test-gcd2357.py` rc0 (RESULT PASS),
`scripts/test-push37.py` rc0 OVERALL PASS
(`logs/phase-push38-pre-{cap128,pepwin,gcd2357,push37}.log`).

## Exclusions held

- Not staged/committed: PRODREHEARSE/PAGETBL/HARNSWEEP/PRTC2/SECASSERT/
  PRISTINEBUILD/EFIERR lane files and other sibling lanes (FD11BUILD/
  PILPGMRECOVER/SCRIPTDIFF/AUDSTACK/BDSWIN/PRODREH/PRTC2); `config/a71.env`;
  `vendor/**`; `tmp/**`; `logs/**`; `out/**` (incl. pristine img if built).
  Harness asserts hard-exclude tokens/prefixes and sibling exact paths
  absent from tree+diff (`logs/**` diff-only because historical logs are
  in tree; `fd11build` exact/diff-only because FD11BUILD2 files are in tree).
- Sibling files present in worktree at/after commit time (modified
  `acpi/ASSERTSCAN-AUDIT.md`, `scripts/fd-build-windows9.sh`,
  `scripts/test-winpe-image.py`; untracked FD11BUILD/PILPGMRECOVER/
  SCRIPTDIFF/AUDSTACK/BDSWIN/PRTC2 audits + tests incl
  `scripts/test-prodreh.py`, `patches/fd11-defaults.patch`,
  `patches/stage-drivers-audstack.patch`) left untouched and uncommitted
  (except this lane's deliverables `PUSH38-AUDIT.md`,
  `scripts/test-push38.py`, `logs/phase-push38-*.log`; see
  `logs/phase-push38-status.log`).

## Harness

- `scripts/test-push38.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, checker sha256 via
  `git show` (HEAD+commit) == expected `1a70f677…`, stage-drivers sha256 via
  `git show` (HEAD+commit) == expected `db6c118e…`,
  fd-build-windows11 sha256 via `git show` (HEAD+commit) == expected
  `f047066b…`, whitelist 8/8 in commit+HEAD tree, diff (6ae2fbb..commit)
  == 8 expected whitelist files exactly, excluded absent from tree+diff
  (incl. PRODREHEARSE/PAGETBL/HARNSWEEP/PRTC2/SECASSERT/PRISTINEBUILD/
  EFIERR tokens, `config/a71.env`, `vendor/**`, `tmp/`+`out/` tree prefixes,
  `logs/**` diff-only), blobs ≤1MiB, `remote==HEAD` via ls-remote →
  OVERALL PASS (exit 0, `logs/phase-push38-harness.log`).
- Seed: `python3 scripts/test-push38.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required, `logs/phase-push38-seed.log`).
- Harness re-run PASS post-cleanup in
  `logs/phase-push38-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push38/` created for scratch, removed at end of lane (verified
  absent in `logs/phase-push38-cleanup.log`); no other scratch. Logs + audit
  + harness are the deliverables, left uncommitted on disk.
