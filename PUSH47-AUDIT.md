# PUSH47-AUDIT — whitelist commit+push since 08268619 (push46)

## Commit / remote proof

- Parent (push46 commit): `08268619d05374932c5dc1bb7b660a8c47c561f4`
- Commit: `797086d3226352dc66c4d9ce2e0663a824d25669`
- Subject: `work: Hob169 reconciled dead, memmap-revert variant packed (82 desc), host-guide audit, push46 record`
- Push: no-force `git push origin main` → rc 0
  (`0826861..797086d main -> main`, `logs/phase-push47-push.log`)
- Remote verify: `git ls-remote origin HEAD` =
  `797086d3226352dc66c4d9ce2e0663a824d25669 HEAD` == `git rev-parse HEAD`
  (`logs/phase-push47-status.log`)
- checker blob sha256 (`git show HEAD:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- stage-drivers blob sha256 (`git show HEAD:scripts/stage-drivers.py`):
  `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39` (matches expected)
- fd-build-windows11 blob sha256 (`git show HEAD:scripts/fd-build-windows11.sh`):
  `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` (matches expected)
- Evidence: `logs/phase-push47-{preguard,add,staged,commit,push,status,harness,seed,harness-postcleanup,cleanup}.log`

## Staged / committed files (8 whitelist)

`git add --sparse -- <8 present whitelist paths>` (never `-A`/force).
Pre-guard PASS: HEAD == `08268619d05374932c5dc1bb7b660a8c47c561f4`
(`logs/phase-push47-preguard.log`).
Pre-commit staged set == whitelist exactly (set), no excluded path staged,
87815 bytes total, none >1MB (`logs/phase-push47-staged.log`).
Commit stat: 8 files, 1529 insertions(+), 0 deletions(-)
(`logs/phase-push47-commit.log`).

| File | Change |
|---|---|
| PUSH46-AUDIT.md | new |
| scripts/test-push46.py | new |
| HOSTGUIDE-AUDIT.md | new |
| scripts/test-hostguide.py | new |
| acpi/HOBLINE-AUDIT.md | new |
| scripts/test-hobline.py | new |
| MEMMAPFD-AUDIT.md | new |
| scripts/test-memmapfd.py | new |

## Exclusions held

- Not staged/committed: SECLOGFD/EFIRT/STOCKAP/HOSTGUIDE2/EXC2/SHAFIX8/
  GUIDE9 lane files; `WINDOWS-HOST-GUIDE.md` (HOSTGUIDE2 editing);
  `BISECT-PROTOCOL.md` (GUIDE9 editing);
  `out/Mu-a71-boot-seclog.img` + `out/Mu-a71-boot-memmaprev.img`;
  `config/a71.env`; `vendor/**`; `tmp/**`; `logs/**`; `out/**`.
  Harness asserts hard-exclude tokens (`seclogfd`/`efirt`/`stockap`/
  `hostguide2`/`exc2`/`shafix8`/`guide9`), `config/a71.env` +
  `out/Mu-a71-boot-seclog.img` + `out/Mu-a71-boot-memmaprev.img` exact,
  and `vendor/`+`tmp/`+`out/` prefixes absent from tree+diff
  (`logs/**` diff-only because historical logs are in tree;
  `WINDOWS-HOST-GUIDE.md`/`BISECT-PROTOCOL.md` diff-only because they
  are in the historical tree).
- Sibling files present in worktree at/after commit time (modified
  `BISECT-PROTOCOL.md`, `WINDOWS-HOST-GUIDE.md`,
  `acpi/ASSERTSCAN-AUDIT.md`, `scripts/fd-build-windows9.sh`,
  `scripts/test-amssrecover.py`, `scripts/test-push18.py`,
  `scripts/test-push19.py`, `scripts/test-push22.py`,
  `scripts/test-push23.py`, `scripts/test-push24.py`,
  `scripts/test-push25.py`, `scripts/test-winpe-image.py`; untracked
  SECLOGFD/SHAFIX8/STOCKAP/GUIDE9/HOSTGUIDE2 and other lane files)
  left untouched and uncommitted (except this lane's deliverables
  `PUSH47-AUDIT.md`, `scripts/test-push47.py`, `logs/phase-push47-*.log`).

## Harness

- `scripts/test-push47.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, checker sha256 via
  `git show` (HEAD+commit) == expected `1a70f677…`, stage-drivers sha256 via
  `git show` (HEAD+commit) == expected `7b45ef9c…`,
  fd-build-windows11 sha256 via `git show` (HEAD+commit) == expected
  `f047066b…`, whitelist 8/8 in commit+HEAD tree,
  diff (08268619..commit) == 8 expected whitelist files exactly,
  excluded absent from tree+diff (incl.
  SECLOGFD/EFIRT/STOCKAP/HOSTGUIDE2/EXC2/SHAFIX8/GUIDE9 tokens,
  `config/a71.env`, both excluded `out/*.img`, `vendor/**`,
  `tmp/`+`out/` tree prefixes, `logs/**` +
  `WINDOWS-HOST-GUIDE.md`/`BISECT-PROTOCOL.md` diff-only),
  blobs ≤1MiB, `remote==HEAD` via ls-remote → OVERALL PASS
  (exit 0, `logs/phase-push47-harness.log`).
- Seed: `python3 scripts/test-push47.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required, `logs/phase-push47-seed.log`).
- Harness re-run PASS post-cleanup in
  `logs/phase-push47-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push47/` created for scratch, removed at end of lane (verified
  absent in `logs/phase-push47-cleanup.log`); no other scratch. Logs + audit
  + harness are the deliverables, left uncommitted on disk.
