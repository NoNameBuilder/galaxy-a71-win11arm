# PUSH35-AUDIT — whitelist commit+push since ddbdd13 (push34)

## Commit / remote proof

- Parent (push34 commit): `ddbdd13e49a4df0e2188ac00a1fc9e2a52bca433`
- Commit: `41e8b03975cb2a014e23e867b11011eb55a001a4`
- Subject: `work: bisect protocol pit+suspects update, FB serial ruled out, :528/Page2171 dead, push34 record`
- Push: no-force `git push origin main` → rc 0
  (`ddbdd13..41e8b03 main -> main`, `logs/phase-push35-push.log`)
- Remote verify: `git ls-remote origin HEAD` =
  `41e8b03975cb2a014e23e867b11011eb55a001a4 HEAD` == `git rev-parse HEAD`
  (`logs/phase-push35-lsremote.log`)
- checker blob sha256 (`git show HEAD:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- stage-drivers blob sha256 (`git show HEAD:scripts/stage-drivers.py`):
  `db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831`
  (matches expected)
- fd-build-windows11 blob sha256 (`git show HEAD:scripts/fd-build-windows11.sh`):
  `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` (matches expected)
- Evidence: `logs/phase-push35-{precheck,staged,commit,push,lsremote,status,harness,seed,harness-postcleanup,cleanup}.log`
  (plus `add.log`)

## Staged / committed files (9 whitelist present, 9 in diff)

`git add --sparse -- <9 present whitelist paths>` (never `-A`/force).
Pre-commit staged set == whitelist exactly, no excluded path staged.
Commit stat: 9 files, 1727 insertions(+), 6 deletions(-), 110,204 bytes total
whitelist blob size (largest `scripts/test-pageassert.py` 27,527 bytes;
none >1MB, total <1MB). (`logs/phase-push35-{precheck,staged,commit}.log`)

| File | Change |
|---|---|
| PUSH34-AUDIT.md | new |
| scripts/test-push34.py | new |
| GUIDE5-AUDIT.md | new |
| scripts/test-guide5.py | new |
| BISECT-PROTOCOL.md | modified |
| acpi/FBSERIAL-AUDIT.md | new |
| scripts/test-fbserial.py | new |
| acpi/PAGEASSERT-AUDIT.md | new |
| scripts/test-pageassert.py | new |

## Exclusions held

- Not staged/committed: DEVSWEEP/WLANWIN/FALSEASSERT/CNTVCT/HOBPOOL/
  BISECTFIX/PRODREHEARSE lane files; `scripts/test-bisectproto.py`
  (BISECTFIX editing); `config/a71.env`; `vendor/**`; `tmp/**`; `logs/**`;
  `out/**` (incl driver-manifest.json). Harness asserts these paths/prefixes/
  tokens absent from commit diff and never-tracked/sibling paths absent from
  HEAD tree (historical `logs/**` tree paths, `scripts/test-bisectproto.py`,
  `acpi/ASSERTSCAN-AUDIT.md`/`scripts/fd-build-windows9.sh`/
  `scripts/test-assertscan.py`/`scripts/test-winpe-image.py`, and historical
  FD11BUILD2 paths asserted diff-only/exact, not tree-token).
- Sibling-lane files present in worktree at/after commit time (modified
  `acpi/ASSERTSCAN-AUDIT.md`, `scripts/fd-build-windows9.sh`,
  `scripts/test-assertscan.py`, `scripts/test-bisectproto.py`,
  `scripts/test-winpe-image.py`; untracked FD11BUILD/PILPGMRECOVER/
  SCRIPTDIFF/AUDSTACK/BDSWIN/DEVSWEEP/WLANWIN/CNTVCT/FALSEASSERT/HOBPOOL/
  BISECTFIX audits + tests, `patches/fd11-defaults.patch`,
  `patches/stage-drivers-audstack.patch`) left untouched and uncommitted
  (except this lane's deliverables `PUSH35-AUDIT.md`,
  `scripts/test-push35.py`, `logs/phase-push35-*.log`; see
  `logs/phase-push35-status.log`).

## Harness

- `scripts/test-push35.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, checker sha256 via
  `git show` (HEAD+commit) == expected `1a70f677…`, stage-drivers sha256 via
  `git show` (HEAD+commit) == expected `db6c118e…`,
  fd-build-windows11 sha256 via `git show` (HEAD+commit) == expected
  `f047066b…`, whitelist 9/9 in commit+HEAD tree, diff (ddbdd13..commit)
  == 9 expected whitelist files exactly, excluded absent from tree+diff
  (incl. DEVSWEEP/WLANWIN/FALSEASSERT/CNTVCT/HOBPOOL/BISECTFIX/PRODREHEARSE
  tokens, `config/a71.env`, `vendor/**`, `tmp/`+`out/` tree prefixes,
  `logs/**`+`scripts/test-bisectproto.py` diff-only), blobs ≤1MiB,
  `remote==HEAD` via ls-remote → OVERALL PASS (exit 0,
  `logs/phase-push35-harness.log`).
  Does NOT assert `scripts/test-bisectproto.py` PASS (known pre-existing
  drift, BISECTFIX lane owns it).
- Seed: `python3 scripts/test-push35.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required, `logs/phase-push35-seed.log`).
- Harness re-run PASS post-cleanup in
  `logs/phase-push35-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push35/` created for scratch, removed at end of lane (verified
  absent in `logs/phase-push35-cleanup.log`); no other scratch. Logs + audit
  + harness are the deliverables, left uncommitted on disk.
