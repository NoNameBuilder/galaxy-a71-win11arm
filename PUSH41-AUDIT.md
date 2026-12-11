# PUSH41-AUDIT — whitelist commit+push since 087b533 (push40)

## Commit / remote proof

- Parent (push40 commit): `087b5333e3716d11643379c4281e76a96a92966d`
- Commit: `ca593b019faab9592979869b2de293ddab2fc382`
- Subject: `work: bisect pristine branch, DxeMain EFI_ERROR 0/5, harness sweep 117/187, push40 record`
- Push: no-force `git push origin main` → rc 0
  (`087b533..ca593b0 main -> main`, `logs/phase-push41-push.log`)
- Remote verify: `git ls-remote origin HEAD` =
  `ca593b019faab9592979869b2de293ddab2fc382 HEAD` == `git rev-parse HEAD`
  (`logs/phase-push41-lsremote.log`, `logs/phase-push41-head.log`)
- checker blob sha256 (`git show HEAD:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- stage-drivers blob sha256 (`git show HEAD:scripts/stage-drivers.py`):
  `db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831`
  (matches expected; HEAD blob, pre-DSDTFIX worktree edits excluded)
- fd-build-windows11 blob sha256 (`git show HEAD:scripts/fd-build-windows11.sh`):
  `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` (matches expected)
- Evidence: `logs/phase-push41-{inventory,preflight,stage,commit,head,commitstat,push,lsremote,status,harness,seed,harness-postcleanup,cleanup}.log`

## Staged / committed files (9 whitelist)

`git add --sparse -- <9 present whitelist paths>` (never `-A`/force).
Pre-commit staged set == whitelist exactly (set), no excluded path staged,
98,061 bytes total, none >1MB.
Commit stat: 9 files, 1,336 insertions(+), 8 deletions(-) (`logs/phase-push41-{stage,commit,commitstat}.log`).

| File | Change |
|---|---|
| PUSH40-AUDIT.md | new |
| scripts/test-push40.py | new |
| GUIDE6-AUDIT.md | new |
| scripts/test-guide6.py | new |
| BISECT-PROTOCOL.md | modified |
| acpi/EFIERR-AUDIT.md | new |
| scripts/test-efierr.py | new |
| HARNSWEEP-AUDIT.md | new |
| scripts/test-harnsweep.py | new |

Pre-commit runs PASS: `scripts/test-guide6.py` rc0 (40 pass/0 fail),
`scripts/test-efierr.py` rc0 PASS, `scripts/test-harnsweep.py` rc0 PASS
(117+70 vs RUN=187), `scripts/test-push40.py` rc0 OVERALL PASS
(`logs/phase-push41-preflight.log`).

## Exclusions held

- Not staged/committed: SECASSERT/IMGATTR/SHAFIX1/DSDTFIX/HANDLEDB/
  SHAFIX2/SURYACLONE lane files; `scripts/stage-drivers.py` (DSDTFIX editing);
  `scripts/test-boot11.py` + `scripts/test-fd11iasl.py` (SHAFIX1 editing);
  `scripts/test-audint.py` (SHAFIX2 editing); `config/a71.env`; `vendor/**`;
  `tmp/**`; `logs/**`; `out/**`.
  Harness asserts hard-exclude tokens/prefixes and sibling exact paths
  absent from tree+diff (`logs/**` diff-only because historical logs are
  in tree; `fd11build` diff-only because FD11BUILD2 files are in tree;
  `scripts/stage-drivers.py`/`scripts/test-audint.py` diff-only because
  they are in the historical tree). GUIDE6/EFIERR/HARNSWEEP/BISECT-PROTOCOL
  are whitelist in this push (removed from excluded tokens).
- Sibling files present in worktree at/after commit time (modified
  `acpi/ASSERTSCAN-AUDIT.md`, `scripts/fd-build-windows9.sh`,
  `scripts/stage-drivers.py`, `scripts/test-audint.py`,
  `scripts/test-boot11.py`, `scripts/test-fd11iasl.py`,
  `scripts/test-winpe-image.py`; untracked FD11BUILD/PILPGMRECOVER/
  PRODREHEARSE/SCRIPTDIFF/AUDSTACK/BDSWIN/IMGATTR/PAGETBL/RTCSURYA
  audits + tests, `patches/fd11-defaults.patch`,
  `patches/stage-drivers-audstack.patch`) left untouched and uncommitted
  (except this lane's deliverables `PUSH41-AUDIT.md`,
  `scripts/test-push41.py`, `logs/phase-push41-*.log`; see
  `logs/phase-push41-status.log`).

## Harness

- `scripts/test-push41.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, checker sha256 via
  `git show` (HEAD+commit) == expected `1a70f677…`, stage-drivers sha256 via
  `git show` (HEAD+commit) == expected `db6c118e…`,
  fd-build-windows11 sha256 via `git show` (HEAD+commit) == expected
  `f047066b…`, whitelist 9/9 in commit+HEAD tree, diff (087b533..commit)
  == 9 expected whitelist files exactly, excluded absent from tree+diff
  (incl. SECASSERT/IMGATTR/SHAFIX/DSDTFIX/HANDLEDB/SURYACLONE tokens,
  `config/a71.env`, `vendor/**`, `tmp/`+`out/` tree prefixes,
  `logs/**` diff-only), blobs ≤1MiB, `remote==HEAD` via
  ls-remote → OVERALL PASS (exit 0, `logs/phase-push41-harness.log`).
- Seed: `python3 scripts/test-push41.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required, `logs/phase-push41-seed.log`).
- Harness re-run PASS post-cleanup in
  `logs/phase-push41-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push41/` created for scratch, removed at end of lane (verified
  absent in `logs/phase-push41-cleanup.log`); no other scratch. Logs + audit
  + harness are the deliverables, left uncommitted on disk.
