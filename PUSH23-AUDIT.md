# PUSH23-AUDIT — whitelist commit+push since a820da7

## Commit / remote proof

- Parent (snapshot base): `a820da747789b6064ec87b3ff04240f983b78a48`
- Commit: `353881875e4a0622e67475593ef7a6e91a758c6f`
- Subject: `work: flash-ready verified, exception handler ruled weaker, guide4 ESP pe-only, push22 record`
- Push: no-force `git push origin main` → rc 0
  (`a820da7..3538818 main -> main`, `logs/phase-push23-push.log`)
- Remote verify: `git ls-remote origin HEAD` =
  `353881875e4a0622e67475593ef7a6e91a758c6f HEAD` == `git rev-parse HEAD`
  (`logs/phase-push23-lsremote.log`)
- check-acpi blob sha256 (`git show HEAD:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- stage-drivers blob sha256 (`git show HEAD:scripts/stage-drivers.py`):
  `070ccd46f3af7bd1695320f2f11d23d7493fad68747a72ad298c2365cd54949d` (matches expected)
- fd-build-windows11 blob sha256 (`git show HEAD:scripts/fd-build-windows11.sh`):
  `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` (matches expected)
- Evidence: `logs/phase-push23-{commit,push,lsremote,harness,seed,harness-postcleanup,cleanup}.log`

## Staged / committed files (9 whitelist present, 9 in diff)

`git add --sparse -- <9 present whitelist paths>` (never `-A`).
Pre-commit staged set == whitelist exactly, no excluded path staged.
Commit stat: 9 files, 1014 insertions(+), 18 deletions(-),
79,199 bytes total whitelist blob size (largest `TEST-GUIDE.md`
~29K; none >1MB, total <1MB).

| File | Change |
|---|---|
| PUSH22-AUDIT.md | new |
| scripts/test-push22.py | new |
| FLASHREADY-AUDIT.md | new |
| scripts/test-flashready.py | new |
| acpi/EXCHANDLER-AUDIT.md | new |
| scripts/test-exchandler.py | new |
| TEST-GUIDE.md | modified (GUIDE4, whole file included) |
| GUIDE4-AUDIT.md | new |
| scripts/test-guide4.py | new |

## Exclusions held

- Not staged/committed: AUDWIN/CHKSUM2/CPUDXE/MEMPROT3/BDSWIN/PILWIN lane
  files; `config/a71.env`; `vendor/**`; `tmp/**`; `logs/**`; `out/**`.
  Harness asserts these paths/prefixes/tokens absent from commit diff and
  never-tracked paths absent from HEAD tree (historical `logs/**` tree paths
  asserted diff-only).
- Sibling-lane files present in worktree at commit time (modified
  `acpi/ASSERTSCAN-AUDIT.md`, `scripts/fd-build-windows9.sh`,
  `scripts/test-assertscan.py`, `scripts/test-winpe-image.py`; untracked
  FD11BUILD/PILPGMRECOVER/SCRIPTDIFF audits,
  `acpi/AUDWIN-AUDIT.md`, `patches/audio-subsys-fix.patch`,
  `patches/fd11-defaults.patch`, `scripts/test-audwin.py`,
  `scripts/test-chksum2.py`, `scripts/test-fd11build.py`,
  `scripts/test-gap529.py`, `scripts/test-pilpgmrecover.py`,
  `scripts/test-scriptdiff.py`) left untouched and uncommitted.

## Harness

- `scripts/test-push23.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, check-acpi sha256 via
  `git show` (HEAD+commit) == expected `1a70f677…`, stage-drivers sha256 via
  `git show` (HEAD+commit) == expected `070ccd46…`, fd-build-windows11
  sha256 via `git show` (HEAD+commit) == expected `f047066b…`, whitelist 9/9 in
  commit+HEAD tree, diff (a820da7..commit) == 9 expected whitelist files
  exactly, excluded absent from tree+diff (incl. AUDWIN/CHKSUM2/CPUDXE/
  MEMPROT3/BDSWIN/PILWIN tokens, `config/a71.env`, `vendor/**`, `tmp/`+`out/`
  tree prefixes, `logs/**` diff-only), blobs ≤1MiB, `remote==HEAD` via
  ls-remote → OVERALL PASS (exit 0).
- Seed: `python3 scripts/test-push23.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required).
- Both runs logged in `logs/phase-push23-{harness,seed}.log`; harness re-run
  PASS post-cleanup in `logs/phase-push23-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push23/` created for scratch, removed at end of lane (verified
  absent); no other scratch. Logs + audit + harness are the deliverables,
  left uncommitted on disk.
