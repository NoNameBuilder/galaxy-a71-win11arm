# PUSH45-AUDIT — whitelist commit+push since 6c8a13f5 (push44)

## Commit / remote proof

- Parent (push44 commit): `6c8a13f5a96360e8b126b7636bae3528581fa5fe`
- Commit: `448868de351e6f73f51f9b0a01c710797218131f`
- Subject: `work: TEST-GUIDE R1-R10 fixes, SEC assert census, HandleDB closed, synthesis v3, push44 record`
- Push: no-force `git push origin main` → rc 0
  (`6c8a13f..448868d main -> main`, `logs/phase-push45-push.log`)
- Remote verify: `git ls-remote origin HEAD` =
  `448868de351e6f73f51f9b0a01c710797218131f HEAD` == `git rev-parse HEAD`
  (`logs/phase-push45-push.log`, `logs/phase-push45-status.log`)
- checker blob sha256 (`git show HEAD:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- stage-drivers blob sha256 (`git show HEAD:scripts/stage-drivers.py`):
  `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39` (matches expected)
- fd-build-windows11 blob sha256 (`git show HEAD:scripts/fd-build-windows11.sh`):
  `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` (matches expected)
- TEST-GUIDE in HEAD contains R1 token
  `do not reflash boot10/boot11 just to recreate Stage 0`
  (`logs/phase-push45-preguard.log`, harness)
- Evidence: `logs/phase-push45-{preguard,stage,commit,push,status,harness,seed,harness-postcleanup,cleanup}.log`

## Staged / committed files (13 whitelist)

`git add --sparse -- <13 present whitelist paths>` (never `-A`/force).
Pre-guard PASS: HEAD == `6c8a13f5a96360e8b126b7636bae3528581fa5fe`
(`logs/phase-push45-preguard.log`).
Pre-commit staged set == whitelist exactly (set), no excluded path staged,
180,618 bytes total, none >1MB (`logs/phase-push45-stage.log`).
Commit stat: 13 files, 2,175 insertions(+), 24 deletions(-)
(`logs/phase-push45-{stage,commit,status}.log`).

| File | Change |
|---|---|
| PUSH44-AUDIT.md | new |
| scripts/test-push44.py | new |
| PUSH43PREP-AUDIT.md | new |
| scripts/test-push43prep.py | new |
| acpi/HANGSYNTH3-AUDIT.md | new |
| scripts/test-hangsynth3.py | new |
| GUIDE8-AUDIT.md | new |
| scripts/test-guide8.py | new |
| TEST-GUIDE.md | modified |
| acpi/SECASSERT-AUDIT.md | new |
| scripts/test-secassert.py | new |
| acpi/HANDLEDB-AUDIT.md | new |
| scripts/test-handledb.py | new |

## Exclusions held

- Not staged/committed: SECLOGFD/PMICTIME/HOBLINE/SHAFIX6/MEMMAPFD/
  VERIFY4/HOSTGUIDE lane files; `out/Mu-a71-boot-seclog.img`,
  `out/Mu-a71-boot-memmaprev.img` if built; `config/a71.env`;
  `vendor/**`; `tmp/**`; `logs/**`; `out/**`.
  Harness asserts hard-exclude tokens/prefixes and sibling exact paths
  absent from tree+diff (`logs/**` diff-only because historical logs are
  in tree; `fd11build` diff-only because FD11BUILD2 files are in tree;
  modified sibling files diff-only because they are in the historical tree;
  `seclogfd`/`pmictime`/`hobline`/`shafix6`/`memmapfd`/`verify4`/
  `hostguide` token tree+diff).
- Sibling files present in worktree at/after commit time (see
  `logs/phase-push45-status.log` snapshot: modified
  `acpi/ASSERTSCAN-AUDIT.md`, `scripts/fd-build-windows9.sh`,
  `scripts/test-amssrecover.py`, `scripts/test-push18.py`,
  `scripts/test-push19.py`, `scripts/test-push20.py`,
  `scripts/test-push21.py`, `scripts/test-winpe-image.py`; untracked
  FD11BUILD/GUIDE7/PILPGMRECOVER/PRODREHEARSE/SCRIPTDIFF/SHAFIX3/
  SHAFIX5/SHAFIX6/VERIFY4/AUDSTACK/BDSWIN/PAGETBL/PMICTIME audits+tests,
  `patches/fd11-defaults.patch`, `patches/stage-drivers-audstack.patch`)
  left untouched and uncommitted (except this lane's deliverables
  `PUSH45-AUDIT.md`, `scripts/test-push45.py`, `logs/phase-push45-*.log`;
  see `logs/phase-push45-status.log`).

## Harness

- `scripts/test-push45.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, checker sha256 via
  `git show` (HEAD+commit) == expected `1a70f677…`, stage-drivers sha256 via
  `git show` (HEAD+commit) == expected `7b45ef9c…`,
  fd-build-windows11 sha256 via `git show` (HEAD+commit) == expected
  `f047066b…`, TEST-GUIDE R1 token in HEAD+commit, whitelist 13/13 in
  commit+HEAD tree, diff (6c8a13f5..commit) == 13 expected whitelist files
  exactly, excluded absent from tree+diff (incl.
  SECLOGFD/PMICTIME/HOBLINE/SHAFIX6/MEMMAPFD/VERIFY4/HOSTGUIDE tokens,
  `config/a71.env`, `vendor/**`, `tmp/`+`out/` tree prefixes, `logs/**`
  diff-only), blobs ≤1MiB, `remote==HEAD` via ls-remote → OVERALL PASS
  (exit 0, `logs/phase-push45-harness.log`).
- Seed: `python3 scripts/test-push45.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required, `logs/phase-push45-seed.log`).
- Harness re-run PASS post-cleanup in
  `logs/phase-push45-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push45/` created for scratch, removed at end of lane (verified
  absent in `logs/phase-push45-cleanup.log`); no other scratch. Logs + audit
  + harness are the deliverables, left uncommitted on disk.
