# PUSH30-AUDIT — whitelist commit+push since 3032e45

## Commit / remote proof

- Parent (snapshot base): `3032e45e1f4ec597fd09e91ba416d53051bc2f50`
- Commit: `88c91d754de8204d933a085c8362fc8819abda84`
- Subject: `work: R12/R14 non-firing traces, PDB-GUID reproducibility verdict, push29 record`
- Push: no-force `git push origin main` → rc 0
  (`3032e45..88c91d7 main -> main`, `logs/phase-push30-push.log`)
- Remote verify: `git ls-remote origin HEAD` =
  `88c91d754de8204d933a085c8362fc8819abda84 HEAD` == `git rev-parse HEAD`
  (`logs/phase-push30-lsremote.log`)
- checker blob sha256 (`git show HEAD:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- stage-drivers blob sha256 (`git show HEAD:scripts/stage-drivers.py`):
  `db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831`
  (matches expected)
- fd-build-windows11 blob sha256 (`git show HEAD:scripts/fd-build-windows11.sh`):
  `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` (matches expected)
- Evidence: `logs/phase-push30-{precheck,staged,commit,push,lsremote,harness,seed,harness-postcleanup,cleanup}.log`
  (plus `add.log`)

## Staged / committed files (6 whitelist present, 6 in diff)

`git add --sparse -- <6 present whitelist paths>` (never `-A`).
Pre-commit staged set == whitelist exactly, no excluded path staged.
Commit stat: 6 files, 1221 insertions(+),
66,819 bytes total whitelist blob size (largest `scripts/test-repro8.py`
16,891 bytes; none >1MB, total <1MB).
(`logs/phase-push30-{precheck,staged,commit}.log`)

| File | Change |
|---|---|
| PUSH29-AUDIT.md | new |
| scripts/test-push29.py | new |
| acpi/R1214TRACE-AUDIT.md | new |
| scripts/test-r1214trace.py | new |
| acpi/REPRO8-AUDIT.md | new |
| scripts/test-repro8.py | new |

## Exclusions held

- Not staged/committed: ENVDXE/DXEASSERT/R01TRACE/ROWSTRIAGE/MANIFEST/
  READBACK/README3 lane files; `README.md` (README3 editing);
  `config/a71.env`; `vendor/**`; `tmp/**`; `logs/**`; `out/**` (incl manifest).
  Harness asserts these paths/prefixes/tokens absent from commit diff and
  never-tracked paths absent from HEAD tree (historical `logs/**` tree paths,
  `README.md`/`acpi/ASSERTSCAN-AUDIT.md`/`scripts/fd-build-windows9.sh`/
  `scripts/test-assertscan.py`/`scripts/test-winpe-image.py`, and historical
  FD11BUILD2 paths asserted diff-only/exact, not tree-token; REPRO8/R1214TRACE
  are whitelist this round so not in excluded tokens).
- Sibling-lane files present in worktree at/after commit time (modified
  `README.md`, `acpi/ASSERTSCAN-AUDIT.md`, `scripts/fd-build-windows9.sh`,
  `scripts/test-assertscan.py`, `scripts/test-winpe-image.py`; untracked
  FD11BUILD/PILPGMRECOVER/SCRIPTDIFF/AUDSTACK/BDSWIN/ENVDXE/DXEASSERT/
  R01TRACE/ROWSTRIAGE/MANIFEST/READBACK audits + tests,
  `patches/fd11-defaults.patch`,
  `patches/stage-drivers-audstack.patch`)
  left untouched and uncommitted (except this lane's deliverables
  `PUSH30-AUDIT.md`, `scripts/test-push30.py`, `logs/phase-push30-*.log`).

## Harness

- `scripts/test-push30.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, checker sha256 via
  `git show` (HEAD+commit) == expected `1a70f677…`, stage-drivers sha256 via
  `git show` (HEAD+commit) == expected `db6c118e…`,
  fd-build-windows11 sha256 via `git show` (HEAD+commit) == expected
  `f047066b…`, whitelist 6/6 in commit+HEAD tree, diff (3032e45..commit)
  == 6 expected whitelist files exactly, excluded absent from tree+diff
  (incl. ENVDXE/DXEASSERT/R01TRACE/ROWSTRIAGE/MANIFEST/READBACK/README3
  tokens, `config/a71.env`, `vendor/**`, `tmp/`+`out/` tree prefixes,
  `logs/**`+`README.md` diff-only), blobs ≤1MiB, `remote==HEAD` via ls-remote →
  OVERALL PASS (exit 0, `logs/phase-push30-harness.log`).
- Seed: `python3 scripts/test-push30.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required, `logs/phase-push30-seed.log`).
- Harness re-run PASS post-cleanup in `logs/phase-push30-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push30/` created for scratch, removed at end of lane (verified
  absent in `logs/phase-push30-cleanup.log`); no other scratch. Logs + audit
  + harness are the deliverables, left uncommitted on disk.
