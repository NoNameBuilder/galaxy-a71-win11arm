# PUSH33-AUDIT — whitelist commit+push since 354b9fe (push32)

## Commit / remote proof

- Parent (push32 commit, itself parent `20a78e9`): `354b9fe692ee3fcf513999284935eb6c30d0535b`
- Commit: `4a2e9694894dfa60b5a067385ebd16c156f4c7c6`
- Subject: `work: GPU binds census, README3 status (Length-dead, boot12, SEC20), push32 record`
- Push: no-force `git push origin main` → rc 0
  (`354b9fe..4a2e969 main -> main`, `logs/phase-push33-push.log`)
- Remote verify: `git ls-remote origin HEAD` =
  `4a2e9694894dfa60b5a067385ebd16c156f4c7c6 HEAD` == `git rev-parse HEAD`
  (`logs/phase-push33-lsremote.log`)
- checker blob sha256 (`git show HEAD:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- stage-drivers blob sha256 (`git show HEAD:scripts/stage-drivers.py`):
  `db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831`
  (matches expected)
- fd-build-windows11 blob sha256 (`git show HEAD:scripts/fd-build-windows11.sh`):
  `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` (matches expected)
- Evidence: `logs/phase-push33-{precheck,staged,commit,push,lsremote,status,harness,seed,harness-postcleanup,cleanup}.log`
  (plus `add.log`)

## Staged / committed files (7 whitelist present, 7 in diff)

`git add --sparse -- <7 present whitelist paths>` (never `-A`).
Pre-commit staged set == whitelist exactly, no excluded path staged.
Commit stat: 7 files, 1010 insertions(+), 19 deletions(-),
67,666 bytes total whitelist blob size (largest `README.md`
20,005 bytes; none >1MB, total <1MB).
(`logs/phase-push33-{precheck,staged,commit}.log`)

| File | Change |
|---|---|
| PUSH32-AUDIT.md | new |
| scripts/test-push32.py | new |
| acpi/GPUWIN-AUDIT.md | new |
| scripts/test-gpuwin.py | new |
| README.md | modified |
| README3-AUDIT.md | new |
| scripts/test-readme3.py | new |

## Exclusions held

- Not staged/committed: DEVSWEEP/GUIDE5/APCENSUS/HANGSYNTH/PAGEASSERT
  lane files; `BISECT-PROTOCOL.md` (GUIDE5 editing); `config/a71.env`;
  `vendor/**`; `tmp/**`; `logs/**`; `out/**` (incl driver-manifest.json).
  Harness asserts these paths/prefixes/tokens absent from commit diff and
  never-tracked paths absent from HEAD tree (historical `logs/**` tree paths,
  `BISECT-PROTOCOL.md`, `acpi/ASSERTSCAN-AUDIT.md`/
  `scripts/fd-build-windows9.sh`/`scripts/test-assertscan.py`/
  `scripts/test-winpe-image.py`, and historical FD11BUILD2 paths asserted
  diff-only/exact, not tree-token; `README.md`/`README3`/`GPUWIN` are
  whitelist this round so not in excluded tokens).
- Sibling-lane files present in worktree at/after commit time (modified
  `BISECT-PROTOCOL.md`, `acpi/ASSERTSCAN-AUDIT.md`,
  `scripts/fd-build-windows9.sh`, `scripts/test-assertscan.py`,
  `scripts/test-winpe-image.py`; untracked FD11BUILD/PILPGMRECOVER/
  SCRIPTDIFF/AUDSTACK/BDSWIN/HANGSYNTH/APCENSUS/GUIDE5 audits + tests,
  `patches/fd11-defaults.patch`, `patches/stage-drivers-audstack.patch`)
  left untouched and uncommitted (except this lane's deliverables
  `PUSH33-AUDIT.md`, `scripts/test-push33.py`, `logs/phase-push33-*.log`;
  see `logs/phase-push33-status.log`).

## Harness

- `scripts/test-push33.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, checker sha256 via
  `git show` (HEAD+commit) == expected `1a70f677…`, stage-drivers sha256 via
  `git show` (HEAD+commit) == expected `db6c118e…`,
  fd-build-windows11 sha256 via `git show` (HEAD+commit) == expected
  `f047066b…`, whitelist 7/7 in commit+HEAD tree, diff (354b9fe..commit)
  == 7 expected whitelist files exactly, excluded absent from tree+diff
  (incl. DEVSWEEP/GUIDE5/APCENSUS/HANGSYNTH/PAGEASSERT
  tokens, `config/a71.env`, `vendor/**`, `tmp/`+`out/` tree prefixes,
  `logs/**`+`BISECT-PROTOCOL.md` diff-only), blobs ≤1MiB,
  `remote==HEAD` via ls-remote → OVERALL PASS (exit 0,
  `logs/phase-push33-harness.log`).
- Seed: `python3 scripts/test-push33.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required, `logs/phase-push33-seed.log`).
- Harness re-run PASS post-cleanup in
  `logs/phase-push33-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push33/` created for scratch, removed at end of lane (verified
  absent in `logs/phase-push33-cleanup.log`); no other scratch. Logs + audit
  + harness are the deliverables, left uncommitted on disk.
