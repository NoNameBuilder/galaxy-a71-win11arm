# PUSH21-AUDIT — whitelist commit+push since 45e1663

## Commit / remote proof

- Parent (snapshot base): `45e166320c017b513167ae81d745fe85b3c0bcdd`
- Commit: `1faaef4119fc8f52cfdaefd00bb28854ccb31587`
- Subject: `work: FD11 script defaults live, DXE dispatch order map, push20 record`
- Push: no-force `git push origin HEAD` → rc 0
  (`45e1663..1faaef4 HEAD -> main`, `logs/phase-push21-push.log`)
- Remote verify: `git ls-remote origin HEAD` =
  `1faaef4119fc8f52cfdaefd00bb28854ccb31587 HEAD` == `git rev-parse HEAD`
  (`logs/phase-push21-lsremote.log`)
- check-acpi blob sha256 (`git show HEAD:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- stage-drivers blob sha256 (`git show HEAD:scripts/stage-drivers.py`):
  `070ccd46f3af7bd1695320f2f11d23d7493fad68747a72ad298c2365cd54949d` (matches expected)
- fd-build-windows11 blob sha256 (`git show HEAD:scripts/fd-build-windows11.sh`):
  `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` (matches expected)
- Evidence: `logs/phase-push21-{commit,push,lsremote,harness,seed,harness-postcleanup,cleanup}.log`

## Staged / committed files (7 whitelist present, 7 in diff)

`git add --sparse -- <7 present whitelist paths>` (never `-A`).
Pre-commit staged set == whitelist exactly, no excluded path staged.
Commit stat: 7 files, 1205 insertions(+), 22 deletions(-),
84,621 bytes total staged blob size (largest `acpi/DXEPOST-AUDIT.md`
22,030 bytes; none >1MB, total <1MB).

| File | Change |
|---|---|
| PUSH20-AUDIT.md | new |
| scripts/test-push20.py | new |
| FD11DEFINT-AUDIT.md | new |
| scripts/test-fd11defint.py | new |
| scripts/fd-build-windows11.sh | modified (FD11 defaults live; blob sha above) |
| acpi/DXEPOST-AUDIT.md | new |
| scripts/test-dxepost.py | new |

## Exclusions held

- Not staged/committed: MEMPROT2/SECMAIN/AUDWIN/ESPDEST/CHKSUM2/VERIFY2/CPUDXE
  lane files, `config/a71.env`, `vendor/**`, `tmp/**`, `logs/**`, `out/**`.
  Harness asserts these paths/prefixes/tokens absent from commit diff and
  never-tracked paths absent from HEAD tree (historical `logs/**` tree paths
  asserted diff-only).
- Sibling-lane files present in worktree at commit time (modified
  `acpi/ASSERTSCAN-AUDIT.md`, `scripts/fd-build-windows9.sh`,
  `scripts/test-assertscan.py`, `scripts/test-winpe-image.py`; untracked
  ESPDEST/FD11BUILD/PILPGMRECOVER/SCRIPTDIFF/VERIFY2 audits,
  `acpi/SECMAIN-AUDIT.md`, `patches/audio-subsys-fix.patch`,
  `patches/fd11-defaults.patch`, `scripts/test-espdest.py`,
  `scripts/test-fd11build.py`, `scripts/test-pilpgmrecover.py`,
  `scripts/test-scriptdiff.py`, `scripts/test-secmain.py`,
  `scripts/test-verify2.py`) left untouched and uncommitted.

## Harness

- `scripts/test-push21.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, check-acpi sha256 via
  `git show` (HEAD+commit) == expected `1a70f677…`, stage-drivers sha256 via
  `git show HEAD` (HEAD+commit) == expected `070ccd46…`, fd-build-windows11
  sha256 via `git show` (HEAD+commit) == expected `f047066b…`, whitelist 7/7 in
  commit+HEAD tree, diff (45e1663..commit) == 7 expected whitelist files
  exactly, excluded absent from tree+diff (incl. MEMPROT2/SECMAIN/AUDWIN/
  ESPDEST/CHKSUM2/VERIFY2/CPUDXE tokens, `config/a71.env`,
  `vendor/**`, `tmp/`+`out/` tree prefixes, `logs/**` diff-only),
  blobs ≤1MiB, `remote==HEAD` via ls-remote → OVERALL PASS (exit 0).
- Seed: `python3 scripts/test-push21.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required).
- Both runs logged in `logs/phase-push21-{harness,seed}.log`; harness re-run
  PASS post-cleanup in `logs/phase-push21-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push21/` created for scratch, removed at end of lane (verified
  absent); no other scratch. Logs + audit + harness are the deliverables,
  left uncommitted on disk.
