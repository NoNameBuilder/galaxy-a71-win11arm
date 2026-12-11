# PUSH36-AUDIT — whitelist commit+push since 41e8b03 (push35)

## Commit / remote proof

- Parent (push35 commit): `41e8b03975cb2a014e23e867b11011eb55a001a4`
- Commit: `fed09660dfe9b5f85774159726cc45b1d83f6bab`
- Subject: `work: harness drift fixes, device sweep 74/95, inbox12 verdicts, FALSE/HOBPOOL/CNTVCT ruled out, WLAN binds, ISO spec, push35`
- Push: no-force `git push origin main` → rc 0
  (`41e8b03..fed0966 main -> main`, `logs/phase-push36-push.log`)
- Remote verify: `git ls-remote origin HEAD` =
  `fed09660dfe9b5f85774159726cc45b1d83f6bab HEAD` == `git rev-parse HEAD`
  (`logs/phase-push36-lsremote.log`)
- checker blob sha256 (`git show HEAD:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- stage-drivers blob sha256 (`git show HEAD:scripts/stage-drivers.py`):
  `db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831`
  (matches expected)
- fd-build-windows11 blob sha256 (`git show HEAD:scripts/fd-build-windows11.sh`):
  `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` (matches expected)
- Evidence: `logs/phase-push36-{precheck,add,staged,commit,push,lsremote,status,harness,seed,harness-postcleanup,cleanup,bisectproto-pre,sizes,commitstat,precommit-run}.log`

## Staged / committed files (19 whitelist present, 19 in diff)

`git add --sparse -- <19 present whitelist paths>` (never `-A`/force).
Pre-commit staged set == whitelist exactly, no excluded path staged.
Commit stat: 19 files, 3274 insertions(+), 8 deletions(-), 217,613 bytes total
whitelist blob size (largest `TEST-GUIDE.md` 31,117 bytes;
none >1MB, total <1MB). (`logs/phase-push36-{precheck,staged,commit,sizes}.log`)

Note: task whitelist listed `FALSEASSERT-AUDIT.md` (root, absent);
lane file present is `acpi/FALSEASSERT-AUDIT.md` (expected by
`scripts/test-falseassert.py`) — whitelisted resolved to that path.

| File | Change |
|---|---|
| PUSH35-AUDIT.md | new |
| scripts/test-push35.py | new |
| BISECTFIX-AUDIT.md | new |
| scripts/test-bisectproto.py | modified |
| acpi/DEVSWEEP-AUDIT.md | new |
| scripts/test-devsweep.py | new |
| acpi/INBOX12-AUDIT.md | new |
| scripts/test-inbox12.py | new |
| acpi/FALSEASSERT-AUDIT.md | new |
| scripts/test-falseassert.py | new |
| acpi/HOBPOOL-AUDIT.md | new |
| scripts/test-hobpool.py | new |
| acpi/CNTVCT-AUDIT.md | new |
| scripts/test-cntvct.py | new |
| acpi/WLANWIN-AUDIT.md | new |
| scripts/test-wlanwin.py | new |
| ISOSPEC-AUDIT.md | new |
| scripts/test-isospec.py | new |
| TEST-GUIDE.md | modified |

## Exclusions held

- Not staged/committed: ASSERTSCANFIX/PRODREHEARSE/PAGETBL/CAP128/PEPWIN/
  GUIDE3FIX/GCD2357 lane files; `config/a71.env`; `vendor/**`; `tmp/**`;
  `logs/**`; `out/**` (incl driver-manifest.json). Harness asserts these
  paths/prefixes/tokens absent from commit diff and never-tracked/sibling
  paths absent from HEAD tree (historical `logs/**` tree paths,
  `acpi/ASSERTSCAN-AUDIT.md`/`scripts/fd-build-windows9.sh`/
  `scripts/test-assertscan.py`/`scripts/test-winpe-image.py`/
  `scripts/test-guide3.py`, and historical FD11BUILD2/GUIDE3 paths asserted
  diff-only/exact, not tree-token).
- Sibling-lane files present in worktree at/after commit time (modified
  `acpi/ASSERTSCAN-AUDIT.md`, `scripts/fd-build-windows9.sh`,
  `scripts/test-assertscan.py`, `scripts/test-guide3.py`,
  `scripts/test-winpe-image.py`; untracked ASSERTSCANFIX/FD11BUILD/
  GUIDE3FIX/PILPGMRECOVER/SCRIPTDIFF/AUDSTACK/BDSWIN/CAP128/PEPWIN audits
  + tests incl `scripts/test-gcd2357.py`, `patches/fd11-defaults.patch`,
  `patches/stage-drivers-audstack.patch`) left untouched and uncommitted
  (except this lane's deliverables `PUSH36-AUDIT.md`,
  `scripts/test-push36.py`, `logs/phase-push36-*.log`; see
  `logs/phase-push36-status.log`).

## Harness

- `scripts/test-push36.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, checker sha256 via
  `git show` (HEAD+commit) == expected `1a70f677…`, stage-drivers sha256 via
  `git show` (HEAD+commit) == expected `db6c118e…`,
  fd-build-windows11 sha256 via `git show` (HEAD+commit) == expected
  `f047066b…`, whitelist 19/19 in commit+HEAD tree, diff (41e8b03..commit)
  == 19 expected whitelist files exactly, `scripts/test-bisectproto.py` in
  HEAD PASSes (HEAD blob == worktree, subprocess rc0, `RESULT passes=52
  fails=0`), excluded absent from tree+diff (incl. ASSERTSCANFIX/
  PRODREHEARSE/PAGETBL/CAP128/PEPWIN/GUIDE3FIX/GCD2357 tokens,
  `config/a71.env`, `vendor/**`, `tmp/`+`out/` tree prefixes,
  `logs/**`+ASSERTSCAN/GUIDE3 sibling files diff-only), blobs ≤1MiB,
  `remote==HEAD` via ls-remote → OVERALL PASS (exit 0,
  `logs/phase-push36-harness.log`).
- Seed: `python3 scripts/test-push36.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required, `logs/phase-push36-seed.log`).
- Harness re-run PASS post-cleanup in
  `logs/phase-push36-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push36/` created for scratch, removed at end of lane (verified
  absent in `logs/phase-push36-cleanup.log`); no other scratch. Logs + audit
  + harness are the deliverables, left uncommitted on disk.
