# PUSH39-AUDIT — whitelist commit+push since 9e3f7f9 (push38)

## Commit / remote proof

- Parent (push38 commit): `9e3f7f928d358f0e28255a18ac04260943f920ec`
- Commit: `91e00a737bb22fa2d9cd352ef0a25b87bf0269f5`
- Subject: `work: PRTC ACPI000E residue (no driver evidence), push38 record`
- Push: no-force `git push origin main` → rc 0
  (`9e3f7f9..91e00a7 main -> main`, `logs/phase-push39-push.log`)
- Remote verify: `git ls-remote origin HEAD` =
  `91e00a737bb22fa2d9cd352ef0a25b87bf0269f5 HEAD` == `git rev-parse HEAD`
  (`logs/phase-push39-lsremote.log`, `logs/phase-push39-head.log`)
- checker blob sha256 (`git show HEAD:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- stage-drivers blob sha256 (`git show HEAD:scripts/stage-drivers.py`):
  `db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831`
  (matches expected)
- fd-build-windows11 blob sha256 (`git show HEAD:scripts/fd-build-windows11.sh`):
  `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` (matches expected)
- Evidence: `logs/phase-push39-{probe,pre-prtc2,pre-push38,add,prestaged,staged,commit,head,commitstat,push,lsremote,status,harness,seed,harness-postcleanup,cleanup}.log`

## Staged / committed files (4 whitelist present, 4 in diff)

`git add --sparse -- <4 present whitelist paths>` (never `-A`/force).
Pre-commit staged set == whitelist exactly, no excluded path staged.
Commit stat: 4 files, 620 insertions(+), 31,277 bytes total
whitelist worktree size (largest `acpi/PRTC2-AUDIT.md` 11,378 bytes;
none >1MB, total <1MB). (`logs/phase-push39-{probe,prestaged,staged,commit,commitstat}.log`)

| File | Change |
|---|---|
| PUSH38-AUDIT.md | new |
| scripts/test-push38.py | new |
| acpi/PRTC2-AUDIT.md | new |
| scripts/test-prtc2.py | new |

Pre-commit runs PASS: `scripts/test-prtc2.py` rc0 (PASS prtc2),
`scripts/test-push38.py` rc0 OVERALL PASS
(`logs/phase-push39-pre-{prtc2,push38}.log`).

## Exclusions held

- Not staged/committed: PRODREHEARSE/PAGETBL/HARNSWEEP/SECASSERT/
  PRISTINEBUILD/EFIERR/PMICRTC lane files and other sibling lanes (FD11BUILD/
  PILPGMRECOVER/SCRIPTDIFF/AUDSTACK/BDSWIN/PRODREH); `config/a71.env`;
  `vendor/**`; `tmp/**`; `logs/**`; `out/**` (incl. pristine img if built).
  Harness asserts hard-exclude tokens/prefixes and sibling exact paths
  absent from tree+diff (`logs/**` diff-only because historical logs are
  in tree; `fd11build` exact/diff-only because FD11BUILD2 files are in tree).
  PRTC2 is whitelist in this push (removed from excluded tokens).
- Sibling files present in worktree at/after commit time (modified
  `acpi/ASSERTSCAN-AUDIT.md`, `scripts/fd-build-windows9.sh`,
  `scripts/stage-drivers.py`, `scripts/test-winpe-image.py`; untracked
  FD11BUILD/PILPGMRECOVER/SCRIPTDIFF/AUDSTACK/BDSWIN/PMICRTC/HARNSWEEP/
  PRISTINEBUILD/PRODREHEARSE/PAGETBL audits + tests incl
  `scripts/test-prodreh.py`, `patches/fd11-defaults.patch`,
  `patches/stage-drivers-audstack.patch`) left untouched and uncommitted
  (except this lane's deliverables `PUSH39-AUDIT.md`,
  `scripts/test-push39.py`, `logs/phase-push39-*.log`; see
  `logs/phase-push39-status.log`).

## Harness

- `scripts/test-push39.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, checker sha256 via
  `git show` (HEAD+commit) == expected `1a70f677…`, stage-drivers sha256 via
  `git show` (HEAD+commit) == expected `db6c118e…`,
  fd-build-windows11 sha256 via `git show` (HEAD+commit) == expected
  `f047066b…`, whitelist 4/4 in commit+HEAD tree, diff (9e3f7f9..commit)
  == 4 expected whitelist files exactly, excluded absent from tree+diff
  (incl. PRODREHEARSE/PAGETBL/HARNSWEEP/SECASSERT/PRISTINEBUILD/
  EFIERR/PMICRTC tokens, `config/a71.env`, `vendor/**`, `tmp/`+`out/` tree prefixes,
  `logs/**` diff-only), blobs ≤1MiB, `remote==HEAD` via ls-remote →
  OVERALL PASS (exit 0, `logs/phase-push39-harness.log`).
- Seed: `python3 scripts/test-push39.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required, `logs/phase-push39-seed.log`).
- Harness re-run PASS post-cleanup in
  `logs/phase-push39-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push39/` created for scratch, removed at end of lane (verified
  absent in `logs/phase-push39-cleanup.log`); no other scratch. Logs + audit
  + harness are the deliverables, left uncommitted on disk.
