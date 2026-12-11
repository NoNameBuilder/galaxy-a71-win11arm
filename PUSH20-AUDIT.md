# PUSH20-AUDIT — whitelist commit+push since 00e8257

## Commit / remote proof

- Parent (snapshot base): `00e825795e01f7502930012fcd46324fc0d50cb2`
- Commit: `45e166320c017b513167ae81d745fe85b3c0bcdd`
- Subject: `work: guide3 WinPE deploy corrections, ukefix live (stage-drivers allowlist x3), push19 record`
- Push: no-force `git push origin HEAD` → rc 0
  (`00e8257..45e1663 HEAD -> main`)
- Remote verify: `git ls-remote origin HEAD` =
  `45e166320c017b513167ae81d745fe85b3c0bcdd HEAD` == `git rev-parse HEAD`
  (`logs/phase-push20-lsremote.log`)
- check-acpi blob sha256 (`git show HEAD:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- stage-drivers blob sha256 (`git show HEAD:scripts/stage-drivers.py`):
  `070ccd46f3af7bd1695320f2f11d23d7493fad68747a72ad298c2365cd54949d` (matches expected)
- Evidence: `logs/phase-push20-{commit,lsremote,harness,seed,harness-postcleanup,cleanup}.log`

## Staged / committed files (8 whitelist present, 8 in diff)

`git add --sparse -- <8 present whitelist paths>` (never `-A`).
Pre-commit `git diff --cached --stat` == commit stat: 8 files,
882 insertions(+), 25 deletions(-), 92,387 bytes total staged blob size
(largest `TEST-GUIDE.md` 28,635 bytes; none >1MB, total <1MB).
Staged set verified == whitelist exactly, no excluded path staged, before commit.

| File | Change |
|---|---|
| PUSH19-AUDIT.md | new |
| scripts/test-push19.py | new |
| TEST-GUIDE.md | modified |
| GUIDE3-AUDIT.md | new |
| scripts/test-guide3.py | new |
| UKEINT-AUDIT.md | new |
| scripts/test-ukeint.py | new |
| scripts/stage-drivers.py | modified (ukefix allowlist x3; blob sha above) |

## Exclusions held

- Not staged/committed: MEMPROT2/SECMAIN/AUDWIN/ESPDEST/FD11DEFINT/CHKSUM2/VERIFY2
  lane files, `scripts/fd-build-windows11.sh` (FD11DEFINT editing),
  `config/a71.env`, `vendor/**`, `tmp/**`, `logs/**`, `out/**`.
  Harness asserts these paths/prefixes/tokens absent from commit diff and
  never-tracked paths absent from HEAD tree (historical tree paths
  asserted diff-only; `scripts/fd-build-windows11.sh` diff-only).
- Sibling-lane untracked/modified files present in worktree at commit
  time (modified `acpi/ASSERTSCAN-AUDIT.md`, `scripts/fd-build-windows11.sh`,
  `scripts/fd-build-windows9.sh`, `scripts/test-assertscan.py`,
  `scripts/test-winpe-image.py`; untracked ESPDEST/FD11BUILD/FD11DEFINT/
  PILPGMRECOVER/SCRIPTDIFF audits+tests, `patches/fd11-defaults.patch`,
  `scripts/test-dxepost.py`, `scripts/test-espdest.py`,
  `scripts/test-fd11build.py`, `scripts/test-fd11defint.py`,
  `scripts/test-pilpgmrecover.py`, `scripts/test-scriptdiff.py`,
  `scripts/test-secmain.py`, `scripts/test-verify2.py`)
  left untouched and uncommitted.

## Harness

- `scripts/test-push20.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, check-acpi sha256 via
  `git show` (HEAD+commit) == expected `1a70f677…`, stage-drivers sha256 via
  `git show HEAD` (HEAD+commit) == expected `070ccd46…`, whitelist 8/8 in
  commit+HEAD tree, diff (00e8257..commit) == 8 expected whitelist files
  exactly, excluded absent from tree+diff (incl. MEMPROT2/SECMAIN/AUDWIN/
  ESPDEST/FD11DEFINT/CHKSUM2/VERIFY2 tokens, `config/a71.env`,
  `vendor/**`, `tmp/`+`out/` tree prefixes, logs/fd-build-windows11.sh
  diff-only), blobs ≤1MiB, `remote==HEAD` via ls-remote → OVERALL PASS (exit 0).
- Seed: `python3 scripts/test-push20.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required).
- Both runs logged in `logs/phase-push20-{harness,seed}.log`; harness re-run
  PASS post-cleanup in `logs/phase-push20-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push20/` created for scratch, removed at end of lane (verified
  absent); no other scratch. Logs + audit + harness are the deliverables,
  left uncommitted on disk.
