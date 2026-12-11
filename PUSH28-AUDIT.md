# PUSH28-AUDIT — whitelist commit+push since 5475068

## Commit / remote proof

- Parent (snapshot base): `54750685b785a80a5f6e27265e4803fc6a78b4e2`
- Commit: `255f3afdb8adcf049c220ddfb3ff2ca39034e504`
- Subject: `work: ArmCpuDxe attributes clean, R09/R11 SEC-static traces, push27 record`
- Push: no-force `git push origin main` → rc 0
  (`5475068..255f3af main -> main`, `logs/phase-push28-push.log`)
- Remote verify: `git ls-remote origin HEAD` =
  `255f3afdb8adcf049c220ddfb3ff2ca39034e504 HEAD` == `git rev-parse HEAD`
  (`logs/phase-push28-lsremote.log`)
- checker blob sha256 (`git show HEAD:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- stage-drivers blob sha256 (`git show HEAD:scripts/stage-drivers.py`):
  `db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831`
  (matches expected)
- fd-build-windows11 blob sha256 (`git show HEAD:scripts/fd-build-windows11.sh`):
  `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` (matches expected)
- Evidence: `logs/phase-push28-{precheck,staged,commit,push,lsremote,harness,seed,harness-postcleanup,cleanup}.log`

## Staged / committed files (6 whitelist present, 6 in diff)

`git add --sparse -- <6 present whitelist paths>` (never `-A`).
Pre-commit staged set == whitelist exactly, no excluded path staged.
Commit stat: 6 files, 1389 insertions(+),
89,475 bytes total whitelist blob size (largest `scripts/test-cpudxe.py`
30,258 bytes; none >1MB, total <1MB).
(`logs/phase-push28-{precheck,staged,commit}.log`)

| File | Change |
|---|---|
| PUSH27-AUDIT.md | new |
| scripts/test-push27.py | new |
| acpi/CPUDXE-AUDIT.md | new |
| scripts/test-cpudxe.py | new |
| acpi/R0911TRACE-AUDIT.md | new |
| scripts/test-r0911trace.py | new |

## Exclusions held

- Not staged/committed: ENVDXE/DXEASSERT/R01TRACE/REPRO8/VERIFY3/
  R1214TRACE/ROWSTRIAGE lane files; `config/a71.env`; `vendor/**`;
  `tmp/**`; `logs/**`; `out/**` (incl `boot12.img`, `windows11.fd`).
  Harness asserts these paths/prefixes/tokens absent from commit diff and
  never-tracked paths absent from HEAD tree (historical `logs/**` tree paths,
  `acpi/ASSERTSCAN-AUDIT.md`/`scripts/fd-build-windows9.sh`/
  `scripts/test-assertscan.py`/`scripts/test-winpe-image.py`, and historical
  FD11BUILD2 paths asserted diff-only/exact, not tree-token; CPUDXE/
  R0911TRACE are whitelist this round so not in excluded tokens).
- Sibling-lane files present in worktree at/after commit time (modified
  `acpi/ASSERTSCAN-AUDIT.md`, `scripts/fd-build-windows9.sh`,
  `scripts/test-assertscan.py`, `scripts/test-winpe-image.py`; untracked
  FD11BUILD/PILPGMRECOVER/SCRIPTDIFF/AUDSTACK/BDSWIN/VERIFY3
  audits + tests, `patches/fd11-defaults.patch`,
  `patches/stage-drivers-audstack.patch`)
  left untouched and uncommitted (except this lane's deliverables
  `PUSH28-AUDIT.md`, `scripts/test-push28.py`, `logs/phase-push28-*.log`).

## Harness

- `scripts/test-push28.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, checker sha256 via
  `git show` (HEAD+commit) == expected `1a70f677…`, stage-drivers sha256 via
  `git show` (HEAD+commit) == expected `db6c118e…`,
  fd-build-windows11 sha256 via `git show` (HEAD+commit) == expected
  `f047066b…`, whitelist 6/6 in commit+HEAD tree, diff (5475068..commit)
  == 6 expected whitelist files exactly, excluded absent from tree+diff
  (incl. ENVDXE/DXEASSERT/R01TRACE/REPRO8/VERIFY3/R1214TRACE/ROWSTRIAGE
  tokens, `config/a71.env`, `vendor/**`, `tmp/`+`out/` tree prefixes,
  `logs/**` diff-only), blobs ≤1MiB, `remote==HEAD` via ls-remote →
  OVERALL PASS (exit 0, `logs/phase-push28-harness.log`).
- Seed: `python3 scripts/test-push28.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required, `logs/phase-push28-seed.log`).
- Harness re-run PASS post-cleanup in `logs/phase-push28-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push28/` created for scratch, removed at end of lane (verified
  absent); no other scratch. Logs + audit + harness are the deliverables,
  left uncommitted on disk.
