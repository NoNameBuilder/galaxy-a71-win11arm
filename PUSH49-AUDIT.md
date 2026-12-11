# PUSH49-AUDIT — whitelist commit+push since afeb3279 (push48)

## Commit / remote proof

- Parent (push48 commit): `afeb32793683111d9b54507987de67cfcddbf396`
- Commit: `2cc24e623188840e43e95844c2b0ea555608b04c`
- Subject: `work: release gate spec v0.2.0-alpha, pit-parse helper, push26/27 harness scoping, push48 record`
- Push: no-force `git push origin main` → rc 0
  (`afeb327..2cc24e6 main -> main`, `logs/phase-push49-push.log`)
- Remote verify: `git ls-remote origin HEAD` =
  `2cc24e623188840e43e95844c2b0ea555608b04c HEAD` == `git rev-parse HEAD`
  (`logs/phase-push49-status.log`)
- checker blob sha256 (`git show HEAD:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- stage-drivers blob sha256 (`git show HEAD:scripts/stage-drivers.py`):
  `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39` (matches expected)
- fd-build-windows11 blob sha256 (`git show HEAD:scripts/fd-build-windows11.sh`):
  `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` (matches expected)
- Evidence: `logs/phase-push49-{pre,stage,commit,push,status,harness,seed,harness-postcleanup,cleanup}.log`

## Staged / committed files (10 whitelist)

`git add --sparse -- <10 present whitelist paths>` (never `-A`/force).
Pre-guard PASS: HEAD == `afeb32793683111d9b54507987de67cfcddbf396`
(`logs/phase-push49-pre.log`).
Pre-commit staged set == whitelist exactly, no excluded path staged,
70767 bytes total, none >1MB (same log; stage check in stage log).
Commit stat: 10 files, 1159 insertions(+), 129 deletions(-)
(`logs/phase-push49-commit.log`).

| File | Change |
|---|---|
| PUSH48-AUDIT.md | new |
| scripts/test-push48.py | new |
| SHAFIX9-AUDIT.md | new |
| scripts/test-push26.py | modified |
| scripts/test-push27.py | modified |
| RELEASE-AUDIT.md | modified |
| scripts/test-releasespec.py | new |
| PITPARSE-AUDIT.md | new |
| scripts/test-pitparse.py | new |
| scripts/pit-parse.py | new |

## Exclusions held

- Not staged/committed: EXC2/SPLITSPEC/BOOTMGR/ASSETS/PREFLIGHT/
  SHAFIX10/GUIDE10/README5 lane files; `BISECT-PROTOCOL.md` (GUIDE10 editing);
  `README.md` (README5 editing, not in whitelist this round);
  `out/Mu-a71-boot-seclog.img` + `out/Mu-a71-boot-memmaprev.img`;
  `config/a71.env`; `vendor/**`; `tmp/**`; `logs/**`; `out/**`.
  Harness asserts hard-exclude tokens (`exc2`/`splitspec`/`bootmgr`/`assets`/
  `preflight`/`shafix10`/`guide10`/`readme5`), `config/a71.env` +
  `out/Mu-a71-boot-seclog.img` + `out/Mu-a71-boot-memmaprev.img` exact,
  and `vendor/`+`tmp/`+`out/` prefixes absent from tree+diff
  (`logs/**` diff-only because historical logs are in tree;
  `BISECT-PROTOCOL.md`/`README.md` diff-only because they
  are in the historical tree).
- Sibling/other-lane files present in worktree left untouched and
  uncommitted (except this lane's deliverables `PUSH49-AUDIT.md`,
  `scripts/test-push49.py`, `logs/phase-push49-*.log`).

## Harness

- `scripts/test-push49.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, checker sha256 via
  `git show` (HEAD+commit) == expected `1a70f677…`, stage-drivers sha256 via
  `git show` (HEAD+commit) == expected `7b45ef9c…`,
  fd-build-windows11 sha256 via `git show` (HEAD+commit) == expected
  `f047066b…`, whitelist 10/10 in commit+HEAD tree,
  diff (afeb3279..commit) == 10 expected whitelist files exactly,
  excluded absent from tree+diff (incl.
  EXC2/SPLITSPEC/BOOTMGR/ASSETS/PREFLIGHT/SHAFIX10/GUIDE10/README5 tokens,
  `config/a71.env`, both excluded `out/*.img`, `vendor/**`,
  `tmp/`+`out/` tree prefixes, `logs/**` +
  `BISECT-PROTOCOL.md`/`README.md` diff-only),
  blobs ≤1MiB, `remote==HEAD` via ls-remote → OVERALL PASS
  (exit 0, `logs/phase-push49-harness.log`).
- Seed: `python3 scripts/test-push49.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required, `logs/phase-push49-seed.log`).
- Harness re-run PASS post-cleanup in
  `logs/phase-push49-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push49/` created for scratch, removed at end of lane (verified
  absent in `logs/phase-push49-cleanup.log`); no other scratch. Logs + audit
  + harness are the deliverables, left uncommitted on disk.
