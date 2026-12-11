# PUSH25-AUDIT — whitelist commit+push since 96825e7

## Commit / remote proof

- Parent (snapshot base): `96825e776f5d61b335cd5fcd4c7ad0c8db6ce345`
- Commit: `58f71fbf1e46c5ed426f772714618a952926aa9b`
- Subject: `work: FD11 canonical rebuild, CheckSum+MEMPROT gaps refuted, PIL binds clean, push24 record`
- Push: no-force `git push origin main` → rc 0
  (`96825e7..58f71fb main -> main`, `logs/phase-push25-push.log`)
- Remote verify: `git ls-remote origin HEAD` =
  `58f71fbf1e46c5ed426f772714618a952926aa9b HEAD` == `git rev-parse HEAD`
  (`logs/phase-push25-lsremote.log`)
- check-acpi blob sha256 (`git show HEAD:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- stage-drivers blob sha256 (`git show HEAD:scripts/stage-drivers.py`):
  `070ccd46f3af7bd1695320f2f11d23d7493fad68747a72ad298c2365cd54949d` (matches expected, pre-audint)
- fd-build-windows11 blob sha256 (`git show HEAD:scripts/fd-build-windows11.sh`):
  `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` (matches expected)
- Evidence: `logs/phase-push25-{precheck,staged,commit,push,lsremote,harness,seed,harness-postcleanup,cleanup}.log`

## Staged / committed files (10 whitelist present, 10 in diff)

`git add --sparse -- <10 present whitelist paths>` (never `-A`).
Pre-commit staged set == whitelist exactly, no excluded path staged.
Commit stat: 10 files, 2079 insertions(+),
116,944 bytes total whitelist blob size (largest `acpi/PILWIN-AUDIT.md`
21,129 bytes; none >1MB, total <1MB).
(`logs/phase-push25-{precheck,staged,commit}.log`)

| File | Change |
|---|---|
| PUSH24-AUDIT.md | new |
| scripts/test-push24.py | new |
| FD11BUILD2-AUDIT.md | new |
| scripts/test-fd11build2.py | new |
| acpi/CHKSUM2-AUDIT.md | new |
| scripts/test-chksum2.py | new |
| acpi/MEMPROT3-AUDIT.md | new |
| scripts/test-memprot3.py | new |
| acpi/PILWIN-AUDIT.md | new |
| scripts/test-pilwin.py | new |

## Exclusions held

- Not staged/committed: ENVDXE/MCFG/DXEASSERT/BOOT12PACK/AUDINT/CPUDXE/
  BDSWIN/HAKIOSDIFF lane files; `scripts/stage-drivers.py` (AUDINT live);
  `config/a71.env`; `vendor/**`; `tmp/**`; `logs/**`; `out/**` (incl.
  new windows11.fd + boot12).
  Harness asserts these paths/prefixes/tokens absent from commit diff and
  never-tracked paths absent from HEAD tree (historical `logs/**` tree paths
  and `scripts/stage-drivers.py` asserted diff-only for stage-drivers).
- Sibling-lane files present in worktree at commit time (modified
  `acpi/ASSERTSCAN-AUDIT.md`, `scripts/fd-build-windows9.sh`,
  `scripts/stage-drivers.py`, `scripts/test-assertscan.py`,
  `scripts/test-winpe-image.py`; untracked FD11BUILD/PILPGMRECOVER/
  SCRIPTDIFF/AUDSTACK/MCFG audits + tests, `scripts/test-audint.py`,
  `scripts/test-bdswin.py`, `scripts/test-boot12pack.py`,
  `scripts/test-cpudxe.py`, `patches/fd11-defaults.patch`,
  `patches/mcfg-subsys-fix.patch`,
  `patches/stage-drivers-audstack.patch`) left untouched and uncommitted.
- Further sibling files appeared in the worktree after the commit
  (HAKIOSDIFF/MEMPROT2 audits + tests, `patches/stage-drivers-mcfgstack.patch`,
  `scripts/test-mcfgstack.py`). All untracked, none in the commit
  (harness `diff-eq-expected10` + `excluded-absent-*` PASS).

## Harness

- `scripts/test-push25.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, check-acpi sha256 via
  `git show` (HEAD+commit) == expected `1a70f677…`, stage-drivers sha256 via
  `git show` (HEAD+commit) == expected `070ccd46…` (pre-audint),
  fd-build-windows11 sha256 via `git show` (HEAD+commit) == expected
  `f047066b…`, whitelist 10/10 in commit+HEAD tree, diff (96825e7..commit)
  == 10 expected whitelist files exactly, excluded absent from tree+diff
  (incl. ENVDXE/MCFG/DXEASSERT/BOOT12PACK/AUDINT/CPUDXE/BDSWIN/HAKIOSDIFF
  tokens, `config/a71.env`, `vendor/**`, `tmp/`+`out/` tree prefixes,
  `logs/**` diff-only), blobs ≤1MiB, `remote==HEAD` via ls-remote →
  OVERALL PASS (exit 0).
- Seed: `python3 scripts/test-push25.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required).
- Both runs logged in `logs/phase-push25-{harness,seed}.log`; harness re-run
  PASS post-cleanup in `logs/phase-push25-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push25/` created for scratch, removed at end of lane (verified
  absent); no other scratch. Logs + audit + harness are the deliverables,
  left uncommitted on disk.
