# PUSH27-AUDIT — whitelist commit+push since c9b477c

## Commit / remote proof

- Parent (snapshot base): `c9b477c06086250d9f32628bf37826cc1b6e4273`
- Commit: `54750685b785a80a5f6e27265e4803fc6a78b4e2`
- Subject: `work: boot12 canonical pack, mcfg live SEC20 (stage-drivers final), push26 record`
- Push: no-force `git push origin main` → rc 0
  (`c9b477c..5475068 main -> main`, `logs/phase-push27-push.log`)
- Remote verify: `git ls-remote origin HEAD` =
  `54750685b785a80a5f6e27265e4803fc6a78b4e2 HEAD` == `git rev-parse HEAD`
  (`logs/phase-push27-lsremote.log`)
- checker blob sha256 (`git show HEAD:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- stage-drivers blob sha256 (`git show HEAD:scripts/stage-drivers.py`):
  `db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831`
  (matches expected; final this round — mcfg live SEC20 step 6 integrated)
- fd-build-windows11 blob sha256 (`git show HEAD:scripts/fd-build-windows11.sh`):
  `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` (matches expected)
- Evidence: `logs/phase-push27-{precheck,staged,commit,push,lsremote,harness,seed,harness-postcleanup,cleanup}.log`

## Staged / committed files (7 whitelist present, 7 in diff)

`git add --sparse -- <7 present whitelist paths>` (never `-A`).
Pre-commit staged set == whitelist exactly, no excluded path staged.
Commit stat: 7 files, 953 insertions(+), 1 deletion(-),
73,230 bytes total whitelist blob size (largest `scripts/stage-drivers.py`
29,092 bytes; none >1MB, total <1MB).
(`logs/phase-push27-{precheck,staged,commit}.log`)

| File | Change |
|---|---|
| PUSH26-AUDIT.md | new |
| scripts/test-push26.py | new |
| BOOT12PACK-AUDIT.md | new |
| scripts/test-boot12pack.py | new |
| MCFGINT-AUDIT.md | new |
| scripts/test-mcfgint.py | new |
| scripts/stage-drivers.py | modified (mcfg step 6) |

## Exclusions held

- Not staged/committed: ENVDXE/DXEASSERT/CPUDXE/R01TRACE/R0911TRACE/
  REPRO8/VERIFY3 lane files; `config/a71.env`; `vendor/**`;
  `tmp/**`; `logs/**`; `out/**` (incl `boot12.img`, `windows11.fd`).
  Harness asserts these paths/prefixes/tokens absent from commit diff and
  never-tracked paths absent from HEAD tree (historical `logs/**` tree paths,
  `acpi/ASSERTSCAN-AUDIT.md`/`scripts/fd-build-windows9.sh`/
  `scripts/test-assertscan.py`/`scripts/test-winpe-image.py`, and historical
  FD11BUILD2 paths asserted diff-only/exact, not tree-token).
- Sibling-lane files present in worktree at/after commit time (modified
  `acpi/ASSERTSCAN-AUDIT.md`, `scripts/fd-build-windows9.sh`,
  `scripts/test-assertscan.py`, `scripts/test-winpe-image.py`; untracked
  FD11BUILD/PILPGMRECOVER/SCRIPTDIFF/AUDSTACK/BDSWIN/CPUDXE/R0911TRACE
  audits + tests, `patches/fd11-defaults.patch`,
  `patches/stage-drivers-audstack.patch` — CPUDXE/R0911TRACE files
  appeared during this lane)
  left untouched and uncommitted (except this lane's deliverables
  `PUSH27-AUDIT.md`, `scripts/test-push27.py`, `logs/phase-push27-*.log`).

## Harness

- `scripts/test-push27.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, checker sha256 via
  `git show` (HEAD+commit) == expected `1a70f677…`, stage-drivers sha256 via
  `git show` (HEAD+commit) == expected `db6c118e…`,
  fd-build-windows11 sha256 via `git show` (HEAD+commit) == expected
  `f047066b…`, whitelist 7/7 in commit+HEAD tree, diff (c9b477c..commit)
  == 7 expected whitelist files exactly, excluded absent from tree+diff
  (incl. ENVDXE/DXEASSERT/CPUDXE/R01TRACE/R0911TRACE/REPRO8/VERIFY3
  tokens, `config/a71.env`, `vendor/**`, `tmp/`+`out/` tree prefixes,
  `logs/**` diff-only), blobs ≤1MiB, `remote==HEAD` via ls-remote →
  OVERALL PASS (exit 0, `logs/phase-push27-harness.log`).
- Seed: `python3 scripts/test-push27.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required, `logs/phase-push27-seed.log`).
- Harness re-run PASS post-cleanup in `logs/phase-push27-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push27/` created for scratch, removed at end of lane (verified
  absent); no other scratch. Logs + audit + harness are the deliverables,
  left uncommitted on disk.
