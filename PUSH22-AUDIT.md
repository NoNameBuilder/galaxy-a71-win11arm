# PUSH22-AUDIT — whitelist commit+push since 1faaef4

## Commit / remote proof

- Parent (snapshot base): `1faaef4119fc8f52cfdaefd00bb28854ccb31587`
- Commit: `a820da747789b6064ec87b3ff04240f983b78a48`
- Subject: `work: SecMain ruled out, ESP destination resolved, MEMPROT2 gap ranking, verify2 loop close, push21 record`
- Push: no-force `git push origin main` → rc 0
  (`1faaef4..a820da7 main -> main`, `logs/phase-push22-push.log`)
- Remote verify: `git ls-remote origin HEAD` =
  `a820da747789b6064ec87b3ff04240f983b78a48 HEAD` == `git rev-parse HEAD`
  (`logs/phase-push22-lsremote.log`)
- check-acpi blob sha256 (`git show HEAD:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- stage-drivers blob sha256 (`git show HEAD:scripts/stage-drivers.py`):
  `070ccd46f3af7bd1695320f2f11d23d7493fad68747a72ad298c2365cd54949d` (matches expected)
- fd-build-windows11 blob sha256 (`git show HEAD:scripts/fd-build-windows11.sh`):
  `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` (matches expected)
- Evidence: `logs/phase-push22-{commit,push,lsremote,harness,seed,harness-postcleanup,cleanup}.log`

## Staged / committed files (9 whitelist present, 9 in diff)

`git add --sparse -- <9 present whitelist paths>` (never `-A`).
Pre-commit staged set == whitelist exactly, no excluded path staged.
Commit stat: 9 files, 1844 insertions(+),
114,766 bytes total whitelist blob size (largest `scripts/test-espdest.py`
~17K; none >1MB, total <1MB).

| File | Change |
|---|---|
| PUSH21-AUDIT.md | new |
| scripts/test-push21.py | new |
| VERIFY2-AUDIT.md | new |
| scripts/test-verify2.py | new |
| acpi/SECMAIN-AUDIT.md | new |
| scripts/test-secmain.py | new |
| ESPDEST-AUDIT.md | new |
| scripts/test-espdest.py | new |
| acpi/MEMPROT-AUDIT.md | modified (§6 by MEMPROT2, whole file included) |

## Exclusions held

- Not staged/committed: AUDWIN/CHKSUM2/CPUDXE/FLASHREADY/EXCHANDLER/GUIDE4/
  MEMPROT3 lane files; `TEST-GUIDE.md` (GUIDE4 editing, modified in worktree);
  `config/a71.env`; `vendor/**`; `tmp/**`; `logs/**`; `out/**`.
  Harness asserts these paths/prefixes/tokens absent from commit diff and
  never-tracked paths absent from HEAD tree (historical `logs/**` tree paths
  and pre-existing `TEST-GUIDE.md` asserted diff-only).
- Sibling-lane files present in worktree at commit time (modified
  `acpi/ASSERTSCAN-AUDIT.md`, `scripts/fd-build-windows9.sh`,
  `scripts/test-assertscan.py`, `scripts/test-winpe-image.py`; untracked
  FD11BUILD/FLASHREADY/PILPGMRECOVER/SCRIPTDIFF audits,
  `acpi/EXCHANDLER-AUDIT.md`, `patches/audio-subsys-fix.patch`,
  `patches/fd11-defaults.patch`, `scripts/test-exchandler.py`,
  `scripts/test-fd11build.py`, `scripts/test-flashready.py`,
  `scripts/test-pilpgmrecover.py`, `scripts/test-scriptdiff.py`) left
  untouched and uncommitted.

## Harness

- `scripts/test-push22.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, check-acpi sha256 via
  `git show` (HEAD+commit) == expected `1a70f677…`, stage-drivers sha256 via
  `git show` (HEAD+commit) == expected `070ccd46…`, fd-build-windows11
  sha256 via `git show` (HEAD+commit) == expected `f047066b…`, whitelist 9/9 in
  commit+HEAD tree, diff (1faaef4..commit) == 9 expected whitelist files
  exactly, excluded absent from tree+diff (incl. AUDWIN/CHKSUM2/CPUDXE/
  FLASHREADY/EXCHANDLER/GUIDE4/MEMPROT3 tokens, `TEST-GUIDE.md` diff-only,
  `config/a71.env`, `vendor/**`, `tmp/`+`out/` tree prefixes, `logs/**`
  diff-only), blobs ≤1MiB, `remote==HEAD` via ls-remote → OVERALL PASS (exit 0).
- Seed: `python3 scripts/test-push22.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required).
- Both runs logged in `logs/phase-push22-{harness,seed}.log`; harness re-run
  PASS post-cleanup in `logs/phase-push22-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push22/` created for scratch, removed at end of lane (verified
  absent); no other scratch. Logs + audit + harness are the deliverables,
  left uncommitted on disk.
