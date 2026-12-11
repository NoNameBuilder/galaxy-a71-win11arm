# PUSH48-AUDIT — whitelist commit+push since 797086d3 (push47)

## Commit / remote proof

- Parent (push47 commit): `797086d3226352dc66c4d9ce2e0663a824d25669`
- Commit: `afeb32793683111d9b54507987de67cfcddbf396`
- Subject: `work: host-guide F1-F12 fixes, SecLog variant packed, push24/25 harness scoping, push47 record`
- Push: no-force `git push origin main` → rc 0
  (`797086d..afeb327 main -> main`, `logs/phase-push48-push.log`)
- Remote verify: `git ls-remote origin HEAD` =
  `afeb32793683111d9b54507987de67cfcddbf396 HEAD` == `git rev-parse HEAD`
  (`logs/phase-push48-status.log`)
- checker blob sha256 (`git show HEAD:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- stage-drivers blob sha256 (`git show HEAD:scripts/stage-drivers.py`):
  `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39` (matches expected)
- fd-build-windows11 blob sha256 (`git show HEAD:scripts/fd-build-windows11.sh`):
  `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` (matches expected)
- Evidence: `logs/phase-push48-{pre,commit,push,status,harness,seed,harness-postcleanup,cleanup}.log`

## Staged / committed files (10 whitelist)

`git add --sparse -- <10 present whitelist paths>` (never `-A`/force).
Pre-guard PASS: HEAD == `797086d3226352dc66c4d9ce2e0663a824d25669`
(`logs/phase-push48-pre.log`).
Pre-commit staged set == whitelist exactly, no excluded path staged,
91806 bytes total, none >1MB (same log; stage check in pre log).
Commit stat: 10 files, 1204 insertions(+), 47 deletions(-)
(`logs/phase-push48-commit.log`).

| File | Change |
|---|---|
| PUSH47-AUDIT.md | new |
| scripts/test-push47.py | new |
| HOSTGUIDE2-AUDIT.md | new |
| scripts/test-hostguide2.py | new |
| WINDOWS-HOST-GUIDE.md | modified |
| SECLOGFD-AUDIT.md | new |
| scripts/test-seclogfd.py | new |
| SHAFIX8-AUDIT.md | new |
| scripts/test-push24.py | modified |
| scripts/test-push25.py | modified |

## Exclusions held

- Not staged/committed: EFIRT/STOCKAP/EXC2/GUIDE9/RELEASESPEC/SHAFIX9/
  README5 lane files; `BISECT-PROTOCOL.md` (GUIDE9 editing);
  `README.md` (README5 editing);
  `out/Mu-a71-boot-seclog.img` + `out/Mu-a71-boot-memmaprev.img`;
  `config/a71.env`; `vendor/**`; `tmp/**`; `logs/**`; `out/**`.
  Harness asserts hard-exclude tokens (`efirt`/`stockap`/`exc2`/`guide9`/
  `releasespec`/`shafix9`/`readme5`), `config/a71.env` +
  `out/Mu-a71-boot-seclog.img` + `out/Mu-a71-boot-memmaprev.img` exact,
  and `vendor/`+`tmp/`+`out/` prefixes absent from tree+diff
  (`logs/**` diff-only because historical logs are in tree;
  `BISECT-PROTOCOL.md`/`README.md` diff-only because they
  are in the historical tree).
- Sibling/other-lane files present in worktree left untouched and
  uncommitted (except this lane's deliverables `PUSH48-AUDIT.md`,
  `scripts/test-push48.py`, `logs/phase-push48-*.log`).

## Harness

- `scripts/test-push48.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, checker sha256 via
  `git show` (HEAD+commit) == expected `1a70f677…`, stage-drivers sha256 via
  `git show` (HEAD+commit) == expected `7b45ef9c…`,
  fd-build-windows11 sha256 via `git show` (HEAD+commit) == expected
  `f047066b…`, whitelist 10/10 in commit+HEAD tree,
  diff (797086d3..commit) == 10 expected whitelist files exactly,
  excluded absent from tree+diff (incl.
  EFIRT/STOCKAP/EXC2/GUIDE9/RELEASESPEC/SHAFIX9/README5 tokens,
  `config/a71.env`, both excluded `out/*.img`, `vendor/**`,
  `tmp/`+`out/` tree prefixes, `logs/**` +
  `BISECT-PROTOCOL.md`/`README.md` diff-only),
  blobs ≤1MiB, `remote==HEAD` via ls-remote → OVERALL PASS
  (exit 0, `logs/phase-push48-harness.log`).
- Seed: `python3 scripts/test-push48.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required, `logs/phase-push48-seed.log`).
- Harness re-run PASS post-cleanup in
  `logs/phase-push48-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push48/` created for scratch, removed at end of lane (verified
  absent in `logs/phase-push48-cleanup.log`); no other scratch. Logs + audit
  + harness are the deliverables, left uncommitted on disk.
