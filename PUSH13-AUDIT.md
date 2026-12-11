# PUSH13-AUDIT — whitelist commit+push since 2df6743

## Commit / remote proof

- Parent (snapshot base): `2df6743ce87b7fa8ca8dc4e73f56168790d35d99`
- Commit: `82dc0f79d73851c8d9f210b95627fc0be149d0ed`
- Subject: `work: ASSERTSCAN binary scan, UKE rebase fix2, TAS staging, Windows host guide, pil-ext recover, push12 record`
- Push: no-force `git push origin HEAD` → rc 0 (`logs/phase-push13-push.log`)
- Remote verify: `git ls-remote origin HEAD` =
  `82dc0f79d73851c8d9f210b95627fc0be149d0ed HEAD` == `git rev-parse HEAD`
  (`logs/phase-push13-lsremote.log`)
- check-acpi blob sha256 (`git show 82dc0f7…:scripts/check-acpi.py | sha256sum`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- builder blob sha256 (`git show 82dc0f7…:scripts/make-winpe-image.py | sha256sum`):
  `594a157e34da860a002205067ece6080a909e66c99667ef5e4264053f32b4e49`
  (== WINPEINT-AUDIT post-patch sha)
- Evidence: `logs/phase-push13-{add,commit,push,lsremote,harness,seed,harness-postcleanup}.log`

## Staged / committed files (14 whitelist present, 13 in diff)

`git add --sparse -- <14 present whitelist paths>` (never `-A`).
Pre-commit `git diff --cached --stat` == commit stat: 13 files,
2717 insertions(+), 132,385 bytes total staged blob size
(largest `WINDOWS-HOST-GUIDE.md` 19,980 bytes; none >1MB).
Staged set verified == 13 changed whitelist files exactly, no excluded
path/token staged, before commit. The 14th whitelist file,
`patches/moorea-pil-ext-subsys.patch`, is already tracked unchanged
since `483dc51` (blob sha256
`6db013cdf3b07a8302692523c9b4abd8ca68954b91877ec97ec6867a65287422`,
identical worktree/HEAD), so it is present in HEAD/commit tree (14/14)
but cannot appear in the 2df6743..82dc0f7 diff.

| File | Change |
|---|---|
| PILEXTRECOVER-AUDIT.md | new |
| PUSH12-AUDIT.md | new |
| WINDOWS-HOST-GUIDE.md | new |
| acpi/ASSERTSCAN-AUDIT.md | new |
| acpi/TASSTAGE-AUDIT.md | new |
| acpi/UKEREBASE-AUDIT.md | new |
| patches/moorea-pil-ext-subsys.patch | pre-tracked unchanged (in tree, not in diff) |
| patches/uke-gccbcr-fix2.patch | new |
| scripts/test-assertscan.py | new |
| scripts/test-pilextrecover.py | new |
| scripts/test-push12.py | new |
| scripts/test-tasstage.py | new |
| scripts/test-ukerebase.py | new |
| scripts/test-winhostspec.py | new |

## Exclusions held

- Not staged/committed: WINPEBUILD/DXESEQ/BISECTREADY/HOBSRC/TASWIMFIX/
  GUIDE2/VENDORPOP lane files, `TEST-GUIDE.md` (GUIDE2 editing),
  `config/a71.env`, `vendor/**` (incl. populated `vendor/drivers`),
  `tmp/**`, `logs/**`, `out/**`. Harness asserts these paths/prefixes/
  tokens absent from commit tree+diff (`TEST-GUIDE.md` and
  pre-existing `scripts/fd-build-windows9.sh` /
  `scripts/test-winpe-image.py` mods are historical-tree paths, so
  asserted diff-only; historical `logs/**` tree paths likewise).
- Sibling-lane untracked files present in worktree at commit time
  (e.g. BISECTREADY/HOBSRC/TASWIMFIX/WINPEBUILD/DXESEQ/GUIDE2 tests,
  `patches/wim-stage-tasfix.patch`) left untouched and uncommitted.

## Harness

- `scripts/test-push13.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, check-acpi sha256 via
  `git show` == expected `1a70f677…`, builder sha256 via `git show` ==
  `594a157e…`, moorea patch sha256 via `git show` ==
  `6db013cd…`, whitelist 14/14 in commit+HEAD tree, diff (2df6743..commit)
  == 13 expected changed whitelist files exactly, excluded absent from
  tree+diff (incl. WINPEBUILD/DXESEQ/BISECTREADY/HOBSRC/TASWIMFIX/
  GUIDE2/VENDORPOP tokens, `config/a71.env`, `vendor/`+`out/`+`tmp/`
  prefixes, TEST-GUIDE/fd9/test-winpe mods diff-only), blobs ≤1MiB,
  `remote==HEAD` via ls-remote → OVERALL PASS (exit 0).
- Seed: `python3 scripts/test-push13.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required).
- Both runs logged in `logs/phase-push13-{harness,seed}.log`; harness re-run
  PASS post-cleanup in `logs/phase-push13-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push13/` created for scratch, removed at end of lane (verified
  absent); no other scratch. Logs + audit + harness are the deliverables,
  left uncommitted on disk.
