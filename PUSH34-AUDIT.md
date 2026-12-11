# PUSH34-AUDIT — whitelist commit+push since 4a2e969 (push33)

## Commit / remote proof

- Parent (push33 commit): `4a2e9694894dfa60b5a067385ebd16c156f4c7c6`
- Commit: `ddbdd13e49a4df0e2188ac00a1fc9e2a52bca433`
- Subject: `work: hang synthesis (LH-a top), AP1-8 assert/entry census, push33 record`
- Push: no-force `git push origin main` → rc 0
  (`4a2e969..ddbdd13 main -> main`, `logs/phase-push34-push.log`)
- Remote verify: `git ls-remote origin HEAD` =
  `ddbdd13e49a4df0e2188ac00a1fc9e2a52bca433 HEAD` == `git rev-parse HEAD`
  (`logs/phase-push34-lsremote.log`)
- checker blob sha256 (`git show HEAD:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- stage-drivers blob sha256 (`git show HEAD:scripts/stage-drivers.py`):
  `db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831`
  (matches expected)
- fd-build-windows11 blob sha256 (`git show HEAD:scripts/fd-build-windows11.sh`):
  `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` (matches expected)
- Evidence: `logs/phase-push34-{precheck,staged,commit,push,lsremote,status,harness,seed,harness-postcleanup,cleanup}.log`
  (plus `add.log`)

## Staged / committed files (6 whitelist present, 6 in diff)

`git add --sparse -- <6 present whitelist paths>` (never `-A`/force).
Pre-commit staged set == whitelist exactly, no excluded path staged.
Commit stat: 6 files, 1350 insertions(+), 74,410 bytes total whitelist
blob size (largest `acpi/APCENSUS-AUDIT.md` 20,269 bytes; none >1MB,
total <1MB). (`logs/phase-push34-{precheck,staged,commit}.log`)

| File | Change |
|---|---|
| PUSH33-AUDIT.md | new |
| scripts/test-push33.py | new |
| acpi/HANGSYNTH-AUDIT.md | new |
| scripts/test-hangsynth.py | new |
| acpi/APCENSUS-AUDIT.md | new |
| scripts/test-apcensus.py | new |

## Exclusions held

- Not staged/committed: DEVSWEEP/GUIDE5/PAGEASSERT/WLANWIN/FALSEASSERT/
  FBSERIAL/HOBPOOL lane files; `BISECT-PROTOCOL.md` (GUIDE5 editing);
  `config/a71.env`; `vendor/**`; `tmp/**`; `logs/**`; `out/**` (incl
  driver-manifest.json). Harness asserts these paths/prefixes/tokens
  absent from commit diff and never-tracked/sibling paths absent from
  HEAD tree (historical `logs/**` tree paths, `BISECT-PROTOCOL.md`,
  `acpi/ASSERTSCAN-AUDIT.md`/`scripts/fd-build-windows9.sh`/
  `scripts/test-assertscan.py`/`scripts/test-winpe-image.py`, and
  historical FD11BUILD2 paths asserted diff-only/exact, not tree-token;
  `HANGSYNTH`/`APCENSUS` are whitelist this round so not in excluded
  tokens).
- Sibling-lane files present in worktree at/after commit time (modified
  `BISECT-PROTOCOL.md`, `acpi/ASSERTSCAN-AUDIT.md`,
  `scripts/fd-build-windows9.sh`, `scripts/test-assertscan.py`,
  `scripts/test-winpe-image.py`; untracked FD11BUILD/GUIDE5/
  PILPGMRECOVER/SCRIPTDIFF/AUDSTACK/BDSWIN/DEVSWEEP/FBSERIAL/PAGEASSERT
  audits + tests, `patches/fd11-defaults.patch`,
  `patches/stage-drivers-audstack.patch`) left untouched and uncommitted
  (except this lane's deliverables `PUSH34-AUDIT.md`,
  `scripts/test-push34.py`, `logs/phase-push34-*.log`; see
  `logs/phase-push34-status.log`).

## Harness

- `scripts/test-push34.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, checker sha256 via
  `git show` (HEAD+commit) == expected `1a70f677…`, stage-drivers sha256 via
  `git show` (HEAD+commit) == expected `db6c118e…`,
  fd-build-windows11 sha256 via `git show` (HEAD+commit) == expected
  `f047066b…`, whitelist 6/6 in commit+HEAD tree, diff (4a2e969..commit)
  == 6 expected whitelist files exactly, excluded absent from tree+diff
  (incl. DEVSWEEP/GUIDE5/PAGEASSERT/WLANWIN/FALSEASSERT/FBSERIAL/HOBPOOL
  tokens, `config/a71.env`, `vendor/**`, `tmp/`+`out/` tree prefixes,
  `logs/**`+`BISECT-PROTOCOL.md` diff-only), blobs ≤1MiB,
  `remote==HEAD` via ls-remote → OVERALL PASS (exit 0,
  `logs/phase-push34-harness.log`).
- Seed: `python3 scripts/test-push34.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required, `logs/phase-push34-seed.log`).
- Harness re-run PASS post-cleanup in
  `logs/phase-push34-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push34/` created for scratch, removed at end of lane (verified
  absent in `logs/phase-push34-cleanup.log`); no other scratch. Logs + audit
  + harness are the deliverables, left uncommitted on disk.
