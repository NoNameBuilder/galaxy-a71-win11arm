# PUSH15-AUDIT — whitelist commit+push since 2a9a24f

## Commit / remote proof

- Parent (snapshot base): `2a9a24f3bd6fdcf306454dbfe90c9135f4926685`
- Commit: `1941c1000b3484224ec0360b9b9952b3e7e42d36`
- Subject: `work: FD2 bisect-ready verify, FD memmap bisect map, push14 record`
- Push: no-force `git push origin HEAD` → rc 0 (`logs/phase-push15-push.log`,
  `2a9a24f..1941c10 HEAD -> main`)
- Remote verify: `git ls-remote origin HEAD` =
  `1941c1000b3484224ec0360b9b9952b3e7e42d36 HEAD` == `git rev-parse HEAD`
  (`logs/phase-push15-lsremote.log`)
- check-acpi blob sha256 (`git show 1941c10…:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- builder blob sha256 (`git show 1941c10…:scripts/make-winpe-image.py`):
  `594a157e34da860a002205067ece6080a909e66c99667ef5e4264053f32b4e49`
- Evidence: `logs/phase-push15-{add,commit,push,lsremote,harness,seed,harness-postcleanup}.log`

## Staged / committed files (6 whitelist present, 6 in diff)

`git add --sparse -- <6 present whitelist paths>` (never `-A`).
Pre-commit `git diff --cached --stat` == commit stat: 6 files,
987 insertions(+), 52,516 bytes total staged blob size
(largest `scripts/test-bisectready.py` 13,963 bytes; none >1MB).
Staged set verified == whitelist exactly, no excluded path staged, before commit.

| File | Change |
|---|---|
| BISECTREADY-AUDIT.md | new |
| FDMEMMAP-AUDIT.md | new |
| PUSH14-AUDIT.md | new |
| scripts/test-bisectready.py | new |
| scripts/test-fdmemmap.py | new |
| scripts/test-push14.py | new |

## Exclusions held

- Not staged/committed: TOUCHHUNT/CHKSUM/README2/TASWIMINT/ISOHUNT/
  WINPEDEPLOY/VALMEM lane files, `scripts/stage-drivers.py` (blob
  unchanged parent..commit, absent from diff), `README.md`,
  `config/a71.env`, `vendor/**`, `tmp/**`, `logs/**`, `out/**`.
  Harness asserts these paths/prefixes/tokens absent from commit
  tree+diff (`README.md`, `scripts/stage-drivers.py` and pre-existing
  `scripts/fd-build-windows9.sh` / `scripts/test-winpe-image.py` mods,
  and historical `logs/**` tree `.txt` paths, are historical-tree
  paths, so asserted diff-only).
- Sibling-lane untracked/modified files present in worktree at commit
  time (e.g. FD11BUILD/PILPGMRECOVER/README2/TASWIMINT/TOUCHHUNT/
  ISOHUNT audits+tests, modified `README.md`,
  `scripts/stage-drivers.py`, `scripts/fd-build-windows9.sh`,
  `scripts/test-winpe-image.py`) left untouched and uncommitted.

## Harness

- `scripts/test-push15.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, check-acpi sha256 via
  `git show` == expected `1a70f677…`, builder sha256 via `git show` ==
  `594a157e…`, stage-drivers.py blob unchanged parent..commit,
  whitelist 6/6 in commit+HEAD tree, diff (2a9a24f..commit)
  == 6 expected whitelist files exactly, excluded absent from
  tree+diff (incl. TOUCHHUNT/CHKSUM/README2/TASWIMINT/ISOHUNT/
  WINPEDEPLOY/VALMEM tokens, FD11BUILD/PILPGMRECOVER sibling files,
  `config/a71.env`, `vendor/**`, `tmp/`+`out/` tree prefixes,
  logs/README/stage-drivers diff-only), blobs ≤1MiB,
  `remote==HEAD` via ls-remote → OVERALL PASS (exit 0).
- Seed: `python3 scripts/test-push15.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required).
- Both runs logged in `logs/phase-push15-{harness,seed}.log`; harness re-run
  PASS post-cleanup in `logs/phase-push15-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push15/` created for scratch, removed at end of lane (verified
  absent); no other scratch. Logs + audit + harness are the deliverables,
  left uncommitted on disk.
