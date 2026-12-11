# PUSH24-AUDIT — whitelist commit+push since 3538818

## Commit / remote proof

- Parent (snapshot base): `353881875e4a0622e67475593ef7a6e91a758c6f`
- Commit: `96825e776f5d61b335cd5fcd4c7ad0c8db6ce345`
- Subject: `work: GAP529 no-gap proof (all Length asserts unreachable FD10), audio subsys patch, push23 record`
- Push: no-force `git push origin main` → rc 0
  (`3538818..96825e7 main -> main`, `logs/phase-push24-push.log`)
- Remote verify: `git ls-remote origin HEAD` =
  `96825e776f5d61b335cd5fcd4c7ad0c8db6ce345 HEAD` == `git rev-parse HEAD`
  (`logs/phase-push24-lsremote.log`)
- check-acpi blob sha256 (`git show HEAD:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- stage-drivers blob sha256 (`git show HEAD:scripts/stage-drivers.py`):
  `070ccd46f3af7bd1695320f2f11d23d7493fad68747a72ad298c2365cd54949d` (matches expected)
- fd-build-windows11 blob sha256 (`git show HEAD:scripts/fd-build-windows11.sh`):
  `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` (matches expected)
- Evidence: `logs/phase-push24-{precheck,staged,commit,push,lsremote,harness,seed,harness-postcleanup,cleanup}.log`

## Staged / committed files (7 whitelist present, 7 in diff)

`git add --sparse -- <7 present whitelist paths>` (never `-A`).
Pre-commit staged set == whitelist exactly, no excluded path staged.
Commit stat: 7 files, 841 insertions(+),
49,090 bytes total whitelist blob size (largest `acpi/AUDWIN-AUDIT.md`
12,198 bytes; none >1MB, total <1MB).
(`logs/phase-push24-{precheck,staged,commit}.log`)

| File | Change |
|---|---|
| PUSH23-AUDIT.md | new |
| scripts/test-push23.py | new |
| acpi/GAP529-AUDIT.md | new |
| scripts/test-gap529.py | new |
| acpi/AUDWIN-AUDIT.md | new |
| patches/audio-subsys-fix.patch | new |
| scripts/test-audwin.py | new |

## Exclusions held

- Not staged/committed: CPUDXE/MEMPROT3/BDSWIN/PILWIN/AUDSTACK/
  FD11BUILD2/ENVDXE lane files; `config/a71.env`; `vendor/**`;
  `tmp/**`; `logs/**`; `out/**`.
  Harness asserts these paths/prefixes/tokens absent from commit diff and
  never-tracked paths absent from HEAD tree (historical `logs/**` tree paths
  asserted diff-only).
- Sibling-lane files present in worktree at commit time (modified
  `acpi/ASSERTSCAN-AUDIT.md`, `scripts/fd-build-windows9.sh`,
  `scripts/test-assertscan.py`, `scripts/test-winpe-image.py`; untracked
  FD11BUILD/PILPGMRECOVER/SCRIPTDIFF audits, `acpi/PILWIN-AUDIT.md`,
  `patches/fd11-defaults.patch`, `scripts/test-chksum2.py`,
  `scripts/test-fd11build.py`, `scripts/test-pilpgmrecover.py`,
  `scripts/test-pilwin.py`, `scripts/test-scriptdiff.py`;
  `logs/phase-push24-precheck.log`) left untouched and uncommitted.
- Further sibling files appeared in the worktree after the commit
  (FD11BUILD2/AUDSTACK/CHKSUM2/MEMPROT3 audits + tests,
  `patches/mcfg-subsys-fix.patch`,
  `patches/stage-drivers-audstack.patch`). All untracked, none in the
  commit (harness `diff-eq-expected7` + `excluded-absent-*` PASS); their
  exact paths were added to the harness exclusion list.

## Harness

- `scripts/test-push24.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, check-acpi sha256 via
  `git show` (HEAD+commit) == expected `1a70f677…`, stage-drivers sha256 via
  `git show` (HEAD+commit) == expected `070ccd46…`, fd-build-windows11
  sha256 via `git show` (HEAD+commit) == expected `f047066b…`, whitelist 7/7 in
  commit+HEAD tree, diff (3538818..commit) == 7 expected whitelist files
  exactly, excluded absent from tree+diff (incl. CPUDXE/MEMPROT3/BDSWIN/
  PILWIN/AUDSTACK/FD11BUILD2/ENVDXE tokens, `config/a71.env`, `vendor/**`,
  `tmp/`+`out/` tree prefixes, `logs/**` diff-only), blobs ≤1MiB,
  `remote==HEAD` via ls-remote → OVERALL PASS (exit 0).
- Seed: `python3 scripts/test-push24.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required).
- Both runs logged in `logs/phase-push24-{harness,seed}.log`; harness re-run
  PASS post-cleanup in `logs/phase-push24-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push24/` created for scratch, removed at end of lane (verified
  absent); no other scratch. Logs + audit + harness are the deliverables,
  left uncommitted on disk.
