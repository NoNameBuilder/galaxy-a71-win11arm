# PUSH14-AUDIT — whitelist commit+push since 82dc0f7

## Commit / remote proof

- Parent (snapshot base): `82dc0f79d73851c8d9f210b95627fc0be149d0ed`
- Commit: `2a9a24f3bd6fdcf306454dbfe90c9135f4926685`
- Subject: `work: HOBSRC descriptor-only, guide2, taswimfix, vendor drivers populated, WinPE image built, DXESEQ, push13 record`
- Push: no-force `git push origin HEAD` → rc 0 (`logs/phase-push14-push.log`,
  `82dc0f7..2a9a24f HEAD -> main`)
- Remote verify: `git ls-remote origin HEAD` =
  `2a9a24f3bd6fdcf306454dbfe90c9135f4926685 HEAD` == `git rev-parse HEAD`
  (`logs/phase-push14-lsremote.log`)
- check-acpi blob sha256 (`git show 2a9a24f…:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- builder blob sha256 (`git show 2a9a24f…:scripts/make-winpe-image.py`):
  `594a157e34da860a002205067ece6080a909e66c99667ef5e4264053f32b4e49`
- Evidence: `logs/phase-push14-{add,commit,push,lsremote,harness,seed,harness-postcleanup}.log`

## Staged / committed files (16 whitelist present, 16 in diff)

`git add --sparse -- <16 present whitelist paths>` (never `-A`).
Pre-commit `git diff --cached --stat` == commit stat: 16 files,
2320 insertions(+), 1 deletion(-), 139,096 bytes total staged blob size
(largest `TEST-GUIDE.md` 23,695 bytes; none >1MB).
Staged set verified == whitelist exactly, no excluded path staged, before commit.

| File | Change |
|---|---|
| GUIDE2-AUDIT.md | new |
| PUSH13-AUDIT.md | new |
| TEST-GUIDE.md | modified |
| VENDORPOP-AUDIT.md | new |
| WINPEBUILD-AUDIT.md | new |
| acpi/DXESEQ-AUDIT.md | new |
| acpi/HOBSRC-AUDIT.md | new |
| acpi/TASWIMFIX-AUDIT.md | new |
| patches/wim-stage-tasfix.patch | new |
| scripts/test-dxeseq.py | new |
| scripts/test-guide2.py | new |
| scripts/test-hobsrc.py | new |
| scripts/test-push13.py | new |
| scripts/test-taswimfix.py | new |
| scripts/test-vendorpop.py | new |
| scripts/test-winpebuild.py | new |

## Exclusions held

- Not staged/committed: TOUCHHUNT/CHKSUM/README2/TASWIMINT/ISOHUNT/
  WINPEDEPLOY/VALMEM lane files, `scripts/stage-drivers.py` (TASWIMINT
  editing; blob unchanged parent..commit, absent from diff),
  `README.md` (README2 editing), `config/a71.env`, `vendor/**`
  (incl. populated `vendor/drivers` — verified gitignored:
  `.gitignore:23:vendor/*` matches `vendor/drivers`, `git status
  --ignored -- vendor` = `!! vendor/`, not staged), `tmp/**`,
  `logs/**`, `out/**`. Harness asserts these paths/prefixes/tokens
  absent from commit tree+diff (`README.md`, `scripts/stage-drivers.py`
  and pre-existing `scripts/fd-build-windows9.sh` /
  `scripts/test-winpe-image.py` mods, and historical `logs/**` tree
  `.txt` paths, are historical-tree paths, so asserted diff-only).
- Sibling-lane untracked/modified files present in worktree at commit
  time (e.g. BISECTREADY/FD11BUILD/FDMEMMAP/PILPGMRECOVER/TASWIMINT
  tests, `README.md`, `scripts/stage-drivers.py`) left untouched
  and uncommitted.

## Harness

- `scripts/test-push14.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, check-acpi sha256 via
  `git show` == expected `1a70f677…`, builder sha256 via `git show` ==
  `594a157e…`, stage-drivers.py blob unchanged parent..commit,
  whitelist 16/16 in commit+HEAD tree, diff (82dc0f7..commit)
  == 16 expected whitelist files exactly, excluded absent from
  tree+diff (incl. TOUCHHUNT/CHKSUM/README2/TASWIMINT/ISOHUNT/
  WINPEDEPLOY/VALMEM tokens, `config/a71.env`, `vendor/drivers/**`
  via `vendor/` prefix, `tmp/`+`out/` tree prefixes, logs/README/
  stage-drivers diff-only), blobs ≤1MiB,
  `remote==HEAD` via ls-remote → OVERALL PASS (exit 0).
- Seed: `python3 scripts/test-push14.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required).
- Both runs logged in `logs/phase-push14-{harness,seed}.log`; harness re-run
  PASS post-cleanup in `logs/phase-push14-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push14/` created for scratch, removed at end of lane (verified
  absent); no other scratch. Logs + audit + harness are the deliverables,
  left uncommitted on disk.
