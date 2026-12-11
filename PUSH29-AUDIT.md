# PUSH29-AUDIT — whitelist commit+push since 255f3af

## Commit / remote proof

- Parent (snapshot base): `255f3afdb8adcf049c220ddfb3ff2ca39034e504`
- Commit: `3032e45e1f4ec597fd09e91ba416d53051bc2f50`
- Subject: `work: verify3 SEC20 loop close (stale out manifest flagged), push28 record`
- Push: no-force `git push origin main` → rc 0
  (`255f3af..3032e45 main -> main`, `logs/phase-push29-push.log`)
- Remote verify: `git ls-remote origin HEAD` =
  `3032e45e1f4ec597fd09e91ba416d53051bc2f50 HEAD` == `git rev-parse HEAD`
  (`logs/phase-push29-lsremote.log`)
- checker blob sha256 (`git show HEAD:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- stage-drivers blob sha256 (`git show HEAD:scripts/stage-drivers.py`):
  `db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831`
  (matches expected)
- fd-build-windows11 blob sha256 (`git show HEAD:scripts/fd-build-windows11.sh`):
  `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` (matches expected)
- Evidence: `logs/phase-push29-{precheck,staged,commit,push,lsremote,harness,seed,harness-postcleanup,cleanup}.log`

## Staged / committed files (4 whitelist present, 4 in diff)

`git add --sparse -- <4 present whitelist paths>` (never `-A`).
Pre-commit staged set == whitelist exactly, no excluded path staged.
Commit stat: 4 files, 768 insertions(+),
35,542 bytes total whitelist blob size (largest `scripts/test-verify3.py`
15,140 bytes; none >1MB, total <1MB).
(`logs/phase-push29-{precheck,staged,commit}.log`)

| File | Change |
|---|---|
| PUSH28-AUDIT.md | new |
| scripts/test-push28.py | new |
| VERIFY3-AUDIT.md | new |
| scripts/test-verify3.py | new |

## Exclusions held

- Not staged/committed: ENVDXE/DXEASSERT/R01TRACE/REPRO8/
  R1214TRACE/ROWSTRIAGE/MANIFEST lane files; `config/a71.env`; `vendor/**`;
  `tmp/**`; `logs/**`; `out/**` (incl manifest).
  Harness asserts these paths/prefixes/tokens absent from commit diff and
  never-tracked paths absent from HEAD tree (historical `logs/**` tree paths,
  `acpi/ASSERTSCAN-AUDIT.md`/`scripts/fd-build-windows9.sh`/
  `scripts/test-assertscan.py`/`scripts/test-winpe-image.py`, and historical
  FD11BUILD2 paths asserted diff-only/exact, not tree-token; VERIFY3
  is whitelist this round so not in excluded tokens).
- Sibling-lane files present in worktree at/after commit time (modified
  `acpi/ASSERTSCAN-AUDIT.md`, `scripts/fd-build-windows9.sh`,
  `scripts/test-assertscan.py`, `scripts/test-winpe-image.py`; untracked
  FD11BUILD/PILPGMRECOVER/SCRIPTDIFF/AUDSTACK/BDSWIN/R1214TRACE/ENVDXE/
  R01TRACE/REPRO8 audits + tests, `patches/fd11-defaults.patch`,
  `patches/stage-drivers-audstack.patch`)
  left untouched and uncommitted (except this lane's deliverables
  `PUSH29-AUDIT.md`, `scripts/test-push29.py`, `logs/phase-push29-*.log`).

## Harness

- `scripts/test-push29.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, checker sha256 via
  `git show` (HEAD+commit) == expected `1a70f677…`, stage-drivers sha256 via
  `git show` (HEAD+commit) == expected `db6c118e…`,
  fd-build-windows11 sha256 via `git show` (HEAD+commit) == expected
  `f047066b…`, whitelist 4/4 in commit+HEAD tree, diff (255f3af..commit)
  == 4 expected whitelist files exactly, excluded absent from tree+diff
  (incl. ENVDXE/DXEASSERT/R01TRACE/REPRO8/R1214TRACE/ROWSTRIAGE/MANIFEST
  tokens, `config/a71.env`, `vendor/**`, `tmp/`+`out/` tree prefixes,
  `logs/**` diff-only), blobs ≤1MiB, `remote==HEAD` via ls-remote →
  OVERALL PASS (exit 0, `logs/phase-push29-harness.log`).
- Seed: `python3 scripts/test-push29.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required, `logs/phase-push29-seed.log`).
- Harness re-run PASS post-cleanup in `logs/phase-push29-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push29/` created for scratch, removed at end of lane (verified
  absent in `logs/phase-push29-cleanup.log`); no other scratch. Logs + audit
  + harness are the deliverables, left uncommitted on disk.
