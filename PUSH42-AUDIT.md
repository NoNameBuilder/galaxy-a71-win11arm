# PUSH42-AUDIT — whitelist commit+push since ca593b0 (push41)

## Commit / remote proof

- Parent (push41 commit): `ca593b019faab9592979869b2de293ddab2fc382`
- Commit: `6488defa5a20ea93951b311653982d29ab442049`
- Subject: `work: image-attributes inert proof, surya RTC records negative, push41 record`
- Push: no-force `git push origin main` → rc 0
  (`ca593b0..6488def main -> main`, `logs/phase-push42-push.log`)
- Remote verify: `git ls-remote origin HEAD` =
  `6488defa5a20ea93951b311653982d29ab442049 HEAD` == `git rev-parse HEAD`
  (`logs/phase-push42-push.log`, `logs/phase-push42-status.log`)
- checker blob sha256 (`git show HEAD:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- stage-drivers blob sha256 (`git show HEAD:scripts/stage-drivers.py`):
  `db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831`
  (matches expected; HEAD blob, pre-DSDTFIX worktree edits excluded)
- fd-build-windows11 blob sha256 (`git show HEAD:scripts/fd-build-windows11.sh`):
  `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` (matches expected)
- Evidence: `logs/phase-push42-{inventory,preflight,stage,commit,push,status,harness,seed,harness-postcleanup,cleanup}.log`

## Staged / committed files (6 whitelist)

`git add --sparse -- <6 present whitelist paths>` (never `-A`/force).
Pre-commit staged set == whitelist exactly (set), no excluded path staged,
74,951 bytes total, none >1MB.
Commit stat: 6 files, 1,334 insertions(+) (`logs/phase-push42-{stage,commit,status}.log`).

| File | Change |
|---|---|
| PUSH41-AUDIT.md | new |
| scripts/test-push41.py | new |
| acpi/IMGATTR-AUDIT.md | new |
| scripts/test-imgattr.py | new |
| acpi/RTCSURYA-AUDIT.md | new |
| scripts/test-rtcsurya.py | new |

Pre-commit runs (`logs/phase-push42-preflight.log`):
`scripts/test-imgattr.py` rc0 PASS (RESULT PASS);
`scripts/test-rtcsurya.py` rc1 FAIL at push time — live-record counts
polluted by sibling SURYACLONE-AUDIT.md then present in worktree
(extra-hit `(5,5,2)`, surya/luana totals shifted). Whitelist file
committed unchanged per lane rules (no edits).

## Exclusions held

- Not staged/committed: SECASSERT/SHAFIX1/DSDTFIX/HANDLEDB/
  SHAFIX2/SURYACLONE/HANGSYNTH2 lane files; `scripts/stage-drivers.py` (DSDTFIX editing);
  `scripts/test-boot11.py` + `scripts/test-fd11iasl.py` (SHAFIX1 editing);
  `scripts/test-audint.py` (SHAFIX2 editing); `config/a71.env`; `vendor/**`;
  `tmp/**`; `logs/**`; `out/**`.
  Harness asserts hard-exclude tokens/prefixes and sibling exact paths
  absent from tree+diff (`logs/**` diff-only because historical logs are
  in tree; `fd11build` diff-only because FD11BUILD2 files are in tree;
  `scripts/stage-drivers.py`/`scripts/test-audint.py` diff-only because
  they are in the historical tree; `hangsynth2` token tree+diff).
  IMGATTR/RTCSURYA/PUSH41 are whitelist in this push (removed from
  excluded tokens).
- Sibling files present in worktree at/after commit time (modified
  `README.md`, `acpi/ASSERTSCAN-AUDIT.md`, `scripts/fd-build-windows9.sh`,
  `scripts/stage-drivers.py`, `scripts/test-amssrecover.py`,
  `scripts/test-audint.py`, `scripts/test-boot11.py`,
  `scripts/test-fd11iasl.py`, `scripts/test-winpe-image.py`; untracked
  DSDTFIX/HANGSYNTH2/SHAFIX1/SHAFIX2/SURYACLONE/FD11BUILD/PILPGMRECOVER/
  PRODREHEARSE/SCRIPTDIFF/AUDSTACK/BDSWIN/PAGETBL audits + tests,
  `patches/fd11-defaults.patch`, `patches/stage-drivers-audstack.patch`)
  left untouched and uncommitted
  (except this lane's deliverables `PUSH42-AUDIT.md`,
  `scripts/test-push42.py`, `logs/phase-push42-*.log`; see
  `logs/phase-push42-status.log`).

## Harness

- `scripts/test-push42.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, checker sha256 via
  `git show` (HEAD+commit) == expected `1a70f677…`, stage-drivers sha256 via
  `git show` (HEAD+commit) == expected `db6c118e…`,
  fd-build-windows11 sha256 via `git show` (HEAD+commit) == expected
  `f047066b…`, whitelist 6/6 in commit+HEAD tree, diff (ca593b0..commit)
  == 6 expected whitelist files exactly, excluded absent from tree+diff
  (incl. SECASSERT/SHAFIX/DSDTFIX/HANDLEDB/SURYACLONE/HANGSYNTH2 tokens,
  `config/a71.env`, `vendor/**`, `tmp/`+`out/` tree prefixes,
  `logs/**` diff-only), blobs ≤1MiB, `remote==HEAD` via
  ls-remote → OVERALL PASS (exit 0, `logs/phase-push42-harness.log`).
- Seed: `python3 scripts/test-push42.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required, `logs/phase-push42-seed.log`).
- Harness re-run PASS post-cleanup in
  `logs/phase-push42-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push42/` created for scratch, removed at end of lane (verified
  absent in `logs/phase-push42-cleanup.log`); no other scratch. Logs + audit
  + harness are the deliverables, left uncommitted on disk.
