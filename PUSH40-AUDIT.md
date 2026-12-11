# PUSH40-AUDIT — whitelist commit+push since 91e00a7 (push39)

## Commit / remote proof

- Parent (push39 commit): `91e00a737bb22fa2d9cd352ef0a25b87bf0269f5`
- Commit: `087b5333e3716d11643379c4281e76a96a92966d`
- Subject: `work: PMAP RTC chain verdict, pristine hakios control built+packed, push39 record`
- Push: no-force `git push origin main` → rc 0
  (`91e00a7..087b533 main -> main`, `logs/phase-push40-push.log`)
- Remote verify: `git ls-remote origin HEAD` =
  `087b5333e3716d11643379c4281e76a96a92966d HEAD` == `git rev-parse HEAD`
  (`logs/phase-push40-lsremote.log`, `logs/phase-push40-head.log`)
- checker blob sha256 (`git show HEAD:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- stage-drivers blob sha256 (`git show HEAD:scripts/stage-drivers.py`):
  `db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831`
  (matches expected; HEAD blob, pre-DSDTFIX worktree edits excluded)
- fd-build-windows11 blob sha256 (`git show HEAD:scripts/fd-build-windows11.sh`):
  `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` (matches expected)
- Evidence: `logs/phase-push40-{inventory,probe2,preflight,stage,commit,head,commitstat,push,lsremote,status,harness,seed,harness-postcleanup,cleanup}.log`

## Staged / committed files (6 whitelist)

`git add --sparse -- <6 present whitelist paths>` (never `-A`/force).
Pre-commit staged set == whitelist exactly (set), no excluded path staged,
57,927 bytes total, none >1MB.
Commit stat: 6 files, 1,120 insertions(+) (`logs/phase-push40-{stage,commit,commitstat}.log`).

| File | Change |
|---|---|
| PUSH39-AUDIT.md | new |
| scripts/test-push39.py | new |
| acpi/PMICRTC-AUDIT.md | new |
| scripts/test-pmicrtc.py | new |
| PRISTINEBUILD-AUDIT.md | new |
| scripts/test-pristinebuild.py | new |

Pre-commit runs PASS: `scripts/test-push39.py` rc0 OVERALL PASS,
`scripts/test-pmicrtc.py` rc0 PASS, `scripts/test-pristinebuild.py` rc0 PASS
(34 checks) (`logs/phase-push40-preflight.log`).

## Exclusions held

- Not staged/committed: SECASSERT/EFIERR/RTCSURYA/IMGATTR/SHAFIX1/DSDTFIX/
  GUIDE6/HARNSWEEP lane files; `scripts/stage-drivers.py` (DSDTFIX editing);
  `BISECT-PROTOCOL.md` (GUIDE6 editing); `config/a71.env`; `vendor/**`;
  `tmp/**`; `logs/**`; `out/**` (incl. `boot-pristine.img`).
  Harness asserts hard-exclude tokens/prefixes and sibling exact paths
  absent from tree+diff (`logs/**` diff-only because historical logs are
  in tree; `fd11build` diff-only because FD11BUILD2 files are in tree;
  `scripts/stage-drivers.py`/`BISECT-PROTOCOL.md` diff-only because they
  are in the historical tree). PMICRTC/PRISTINEBUILD are whitelist in
  this push (removed from excluded tokens).
- Sibling files present in worktree at/after commit time (modified
  `BISECT-PROTOCOL.md`, `acpi/ASSERTSCAN-AUDIT.md`,
  `scripts/fd-build-windows9.sh`, `scripts/stage-drivers.py`,
  `scripts/test-boot11.py`, `scripts/test-fd11iasl.py`,
  `scripts/test-winpe-image.py`; untracked FD11BUILD/GUIDE6/HARNSWEEP/
  PILPGMRECOVER/PRODREHEARSE/SCRIPTDIFF/AUDSTACK/BDSWIN/EFIERR/PAGETBL/
  RTCSURYA audits + tests, `patches/fd11-defaults.patch`,
  `patches/stage-drivers-audstack.patch`) left untouched and uncommitted
  (except this lane's deliverables `PUSH40-AUDIT.md`,
  `scripts/test-push40.py`, `logs/phase-push40-*.log`; see
  `logs/phase-push40-status.log`).

## Harness

- `scripts/test-push40.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, checker sha256 via
  `git show` (HEAD+commit) == expected `1a70f677…`, stage-drivers sha256 via
  `git show` (HEAD+commit) == expected `db6c118e…`,
  fd-build-windows11 sha256 via `git show` (HEAD+commit) == expected
  `f047066b…`, whitelist 6/6 in commit+HEAD tree, diff (91e00a7..commit)
  == 6 expected whitelist files exactly, excluded absent from tree+diff
  (incl. SECASSERT/EFIERR/RTCSURYA/IMGATTR/SHAFIX/DSDTFIX/GUIDE6/
  HARNSWEEP tokens, `config/a71.env`, `vendor/**`, `tmp/`+`out/` tree
  prefixes, `logs/**` diff-only), blobs ≤1MiB, `remote==HEAD` via
  ls-remote → OVERALL PASS (exit 0, `logs/phase-push40-harness.log`).
- Seed: `python3 scripts/test-push40.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required, `logs/phase-push40-seed.log`).
- Harness re-run PASS post-cleanup in
  `logs/phase-push40-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push40/` created for scratch, removed at end of lane (verified
  absent in `logs/phase-push40-cleanup.log`); no other scratch. Logs + audit
  + harness are the deliverables, left uncommitted on disk.
