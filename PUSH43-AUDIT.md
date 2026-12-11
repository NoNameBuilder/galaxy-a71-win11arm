# PUSH43-AUDIT — whitelist commit+push since 6488defa (push42)

## Commit / remote proof

- Parent (push42 commit): `6488defa5a20ea93951b311653982d29ab442049`
- Commit: `c82cfe4dcfdb2c6bb8eb3d87f67b4bafe72e280f`
- Subject: `work: stage-drivers merged8 candidate (7b45ef9c), harness sha fixes batch, README v4, hang synthesis v2, surya clone negative, push42 record`
- Push: no-force `git push origin main` → rc 0
  (`6488def..c82cfe4 main -> main`, `logs/phase-push43-push.log`)
- Remote verify: `git ls-remote origin HEAD` =
  `c82cfe4dcfdb2c6bb8eb3d87f67b4bafe72e280f HEAD` == `git rev-parse HEAD`
  (`logs/phase-push43-push.log`, `logs/phase-push43-status.log`)
- checker blob sha256 (`git show HEAD:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- stage-drivers blob sha256 (`git show HEAD:scripts/stage-drivers.py`):
  `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  (matches expected; post-DSDTFIX pin, pre-guard == working-tree sha)
- fd-build-windows11 blob sha256 (`git show HEAD:scripts/fd-build-windows11.sh`):
  `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` (matches expected)
- Evidence: `logs/phase-push43-{preguard,whitelist,tree-inventory,worktree-scan,stage,commit,push,blob-check,status,harness,seed,harness-postcleanup,cleanup}.log`

## Staged / committed files (17 whitelist)

`git add --sparse -- <17 present whitelist paths>` (never `-A`/force).
Pre-guards PASS: HEAD == `6488defa5a20ea93951b311653982d29ab442049`,
working-tree `scripts/stage-drivers.py` sha256 ==
`7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
(`logs/phase-push43-preguard.log`, `logs/phase-push43-stage.log`).
Pre-commit staged set == whitelist exactly (set), no excluded path staged,
162,230 bytes total, none >1MB.
Commit stat: 17 files, 1,552 insertions(+), 35 deletions(-)
(`logs/phase-push43-{stage,commit,status}.log`).

| File | Change |
|---|---|
| PUSH42-AUDIT.md | new |
| scripts/test-push42.py | new |
| DSDTFIX-AUDIT.md | new |
| scripts/test-dsdtfix.py | new |
| scripts/stage-drivers.py | modified |
| SHAFIX1-AUDIT.md | new |
| scripts/test-boot11.py | modified |
| scripts/test-fd11iasl.py | modified |
| SHAFIX2-AUDIT.md | new |
| scripts/test-audint.py | modified |
| README4-AUDIT.md | new |
| scripts/test-readme4.py | new |
| README.md | modified |
| acpi/HANGSYNTH2-AUDIT.md | new |
| scripts/test-hangsynth2.py | new |
| acpi/SURYACLONE-AUDIT.md | new |
| scripts/test-suryaclone.py | new |

## Exclusions held

- Not staged/committed: SECASSERT/HANDLEDB/SHAFIX3/RTCUEFI/GUIDE7/
  PUSH43PREP lane files; `config/a71.env`; `vendor/**`;
  `tmp/**`; `logs/**`; `out/**`.
  Harness asserts hard-exclude tokens/prefixes and sibling exact paths
  absent from tree+diff (`logs/**` diff-only because historical logs are
  in tree; `fd11build` diff-only because FD11BUILD2 files are in tree;
  modified sibling files diff-only because they are in the historical tree;
  `secassert`/`handledb`/`shafix3`/`rtcuefi`/`guide7`/`push43prep`
  token tree+diff).
  SHAFIX1/SHAFIX2/DSDTFIX/SURYACLONE/HANGSYNTH2/PUSH42 are whitelist in
  this push (removed from excluded tokens; shafix3/shafix4 stay excluded).
- Sibling files present in worktree at/after commit time (see
  `logs/phase-push43-status.log` snapshot: modified
  `acpi/ASSERTSCAN-AUDIT.md`, `scripts/fd-build-windows9.sh`,
  `scripts/test-amssrecover.py`, `scripts/test-pilextrecover.py`,
  `scripts/test-winpe-image.py`; untracked FD11BUILD/GUIDE7/
  PILPGMRECOVER/PRODREHEARSE/SCRIPTDIFF/SHAFIX3/SHAFIX4/AUDSTACK/
  BDSWIN/PAGETBL/RTCUEFI audits + tests,
  `patches/fd11-defaults.patch`, `patches/stage-drivers-audstack.patch`)
  left untouched and uncommitted
  (except this lane's deliverables `PUSH43-AUDIT.md`,
  `scripts/test-push43.py`, `logs/phase-push43-*.log`; see
  `logs/phase-push43-status.log`).

## Harness

- `scripts/test-push43.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, checker sha256 via
  `git show` (HEAD+commit) == expected `1a70f677…`, stage-drivers sha256 via
  `git show` (HEAD+commit) == expected `7b45ef9c…`,
  fd-build-windows11 sha256 via `git show` (HEAD+commit) == expected
  `f047066b…`, whitelist 17/17 in commit+HEAD tree, diff (6488defa..commit)
  == 17 expected whitelist files exactly, excluded absent from tree+diff
  (incl. SECASSERT/HANDLEDB/SHAFIX3/RTCUEFI/GUIDE7/PUSH43PREP tokens,
  `config/a71.env`, `vendor/**`, `tmp/`+`out/` tree prefixes,
  `logs/**` diff-only), blobs ≤1MiB, `remote==HEAD` via
  ls-remote → OVERALL PASS (exit 0, `logs/phase-push43-harness.log`).
- Seed: `python3 scripts/test-push43.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required, `logs/phase-push43-seed.log`).
- Harness re-run PASS post-cleanup in
  `logs/phase-push43-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push43/` created for scratch, removed at end of lane (verified
  absent in `logs/phase-push43-cleanup.log`); no other scratch. Logs + audit
  + harness are the deliverables, left uncommitted on disk.
