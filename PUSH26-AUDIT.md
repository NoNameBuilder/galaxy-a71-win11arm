# PUSH26-AUDIT — whitelist commit+push since 58f71fb

## Commit / remote proof

- Parent (snapshot base): `58f71fbf1e46c5ed426f772714618a952926aa9b`
- Commit: `c9b477c06086250d9f32628bf37826cc1b6e4273`
- Subject: `work: hakios diff 20 rows, mcfg patch+stack, audio stack live restage, MEMPROT2 record, push25`
- Push: no-force `git push origin main` → rc 0
  (`58f71fb..c9b477c main -> main`, `logs/phase-push26-push.log`)
- Remote verify: `git ls-remote origin HEAD` =
  `c9b477c06086250d9f32628bf37826cc1b6e4273 HEAD` == `git rev-parse HEAD`
  (`logs/phase-push26-lsremote.log`)
- checker blob sha256 (`git show HEAD:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- stage-drivers blob sha256 (`git show HEAD:scripts/stage-drivers.py`):
  `070ccd46f3af7bd1695320f2f11d23d7493fad68747a72ad298c2365cd54949d`
  (matches expected; HEAD blob stays `070ccd46…` this round —
  `scripts/stage-drivers.py` is being edited by the MCFGINT lane and
  was excluded, left modified-uncommitted in the worktree)
- fd-build-windows11 blob sha256 (`git show HEAD:scripts/fd-build-windows11.sh`):
  `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` (matches expected)
- Evidence: `logs/phase-push26-{precheck,staged,commit,push,lsremote,harness,seed,harness-postcleanup,cleanup}.log`

## Staged / committed files (14 whitelist present, 14 in diff)

`git add --sparse -- <14 present whitelist paths>` (never `-A`).
Pre-commit staged set == whitelist exactly, no excluded path staged.
Commit stat: 14 files, 1939 insertions(+),
109,518 bytes total whitelist blob size (largest `HAKIOSDIFF-AUDIT.md`
14,961 bytes; none >1MB, total <1MB).
(`logs/phase-push26-{precheck,staged,commit}.log`)

| File | Change |
|---|---|
| PUSH25-AUDIT.md | new |
| scripts/test-push25.py | new |
| HAKIOSDIFF-AUDIT.md | new |
| scripts/test-hakiosdiff.py | new |
| acpi/MCFG-AUDIT.md | new |
| patches/mcfg-subsys-fix.patch | new |
| scripts/test-mcfg.py | new |
| acpi/MEMPROT2-AUDIT.md | new |
| scripts/test-memprot2.py | new |
| AUDINT-AUDIT.md | new |
| scripts/test-audint.py | new |
| acpi/MCFGSTACK-AUDIT.md | new |
| patches/stage-drivers-mcfgstack.patch | new |
| scripts/test-mcfgstack.py | new |

## Exclusions held

- Not staged/committed: ENVDXE/DXEASSERT/BOOT12PACK/CPUDXE/BDSWIN/
  R01TRACE/MCFGINT lane files; `scripts/stage-drivers.py` (MCFGINT
  editing; HEAD blob stays `070ccd46…` this round); `config/a71.env`;
  `vendor/**`; `tmp/**`; `logs/**`; `out/**`.
  Harness asserts these paths/prefixes/tokens absent from commit diff and
  never-tracked paths absent from HEAD tree (historical `logs/**` tree paths
  and `scripts/stage-drivers.py` asserted diff-only for stage-drivers).
- Sibling-lane files present in worktree at/after commit time (modified
  `acpi/ASSERTSCAN-AUDIT.md`, `scripts/fd-build-windows9.sh`,
  `scripts/stage-drivers.py`, `scripts/test-assertscan.py`,
  `scripts/test-winpe-image.py`; untracked BOOT12PACK/FD11BUILD/
  MCFGINT/PILPGMRECOVER/SCRIPTDIFF/BDSWIN/AUDSTACK audits + tests,
  `patches/fd11-defaults.patch`, `patches/stage-drivers-audstack.patch`)
  left untouched and uncommitted (except this lane's deliverables
  `PUSH26-AUDIT.md`, `scripts/test-push26.py`, `logs/phase-push26-*.log`).

## Harness

- `scripts/test-push26.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, checker sha256 via
  `git show` (HEAD+commit) == expected `1a70f677…`, stage-drivers sha256 via
  `git show` (HEAD+commit) == expected `070ccd46…` (HEAD stays this round),
  fd-build-windows11 sha256 via `git show` (HEAD+commit) == expected
  `f047066b…`, whitelist 14/14 in commit+HEAD tree, diff (58f71fb..commit)
  == 14 expected whitelist files exactly, excluded absent from tree+diff
  (incl. ENVDXE/DXEASSERT/BOOT12PACK/CPUDXE/BDSWIN/R01TRACE/MCFGINT
  tokens, `config/a71.env`, `vendor/**`, `tmp/`+`out/` tree prefixes,
  `logs/**` diff-only), blobs ≤1MiB, `remote==HEAD` via ls-remote →
  OVERALL PASS (exit 0).
- Seed: `python3 scripts/test-push26.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required).
- Both runs logged in `logs/phase-push26-{harness,seed}.log`; harness re-run
  PASS post-cleanup in `logs/phase-push26-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push26/` created for scratch, removed at end of lane (verified
  absent); no other scratch. Logs + audit + harness are the deliverables,
  left uncommitted on disk.
