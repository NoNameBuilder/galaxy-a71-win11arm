# PUSH31-AUDIT — whitelist commit+push since 88c91d7

## Commit / remote proof

- Parent (snapshot base): `88c91d754de8204d933a085c8362fc8819abda84`
- Commit: `20a78e95b97e43c3a91f5726bc9e8afa65a69bbd`
- Subject: `work: R01 SecLog trace+restore patch, ROWSTRIAGE R08 RED, manifest refreshed, readback impossible, EnvDxe ruled out, push30`
- Push: no-force `git push origin main` → rc 0
  (`88c91d7..20a78e9 main -> main`, `logs/phase-push31-push.log`)
- Remote verify: `git ls-remote origin HEAD` =
  `20a78e95b97e43c3a91f5726bc9e8afa65a69bbd HEAD` == `git rev-parse HEAD`
  (`logs/phase-push31-lsremote.log`)
- checker blob sha256 (`git show HEAD:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- stage-drivers blob sha256 (`git show HEAD:scripts/stage-drivers.py`):
  `db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831`
  (matches expected)
- fd-build-windows11 blob sha256 (`git show HEAD:scripts/fd-build-windows11.sh`):
  `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` (matches expected)
- Evidence: `logs/phase-push31-{precheck,staged,commit,push,lsremote,harness,seed,harness-postcleanup,cleanup}.log`
  (plus `add.log`)

## Staged / committed files (15 whitelist present, 15 in diff)

`git add --sparse -- <15 present whitelist paths>` (never `-A`).
Pre-commit staged set == whitelist exactly, no excluded path staged.
Commit stat: 15 files, 2746 insertions(+),
143,489 bytes total whitelist blob size (largest `scripts/test-envdxe.py`
19,149 bytes; none >1MB, total <1MB).
(`logs/phase-push31-{precheck,staged,commit}.log`)

| File | Change |
|---|---|
| PUSH30-AUDIT.md | new |
| scripts/test-push30.py | new |
| acpi/R01TRACE-AUDIT.md | new |
| scripts/test-r01trace.py | new |
| acpi/ROWSTRIAGE-AUDIT.md | new |
| scripts/test-rowstriage.py | new |
| MANIFEST-AUDIT.md | new |
| scripts/test-manifest.py | new |
| READBACK-AUDIT.md | new |
| scripts/test-readback.py | new |
| SECLOG-AUDIT.md | new |
| patches/a71pkg-seclog-restore.patch | new |
| scripts/test-seclog.py | new |
| acpi/ENVDXE-AUDIT.md | new |
| scripts/test-envdxe.py | new |

## Exclusions held

- Not staged/committed: DXEASSERT/README3/GPUWIN/DEVSWEEP/R08TRACE/
  GUIDE5/APCENSUS lane files; `README.md` (README3 editing);
  `BISECT-PROTOCOL.md` (GUIDE5 editing); `config/a71.env`;
  `vendor/**`; `tmp/**`; `logs/**`; `out/**` (incl driver-manifest.json).
  Harness asserts these paths/prefixes/tokens absent from commit diff and
  never-tracked paths absent from HEAD tree (historical `logs/**` tree paths,
  `README.md`/`BISECT-PROTOCOL.md`/`acpi/ASSERTSCAN-AUDIT.md`/
  `scripts/fd-build-windows9.sh`/`scripts/test-assertscan.py`/
  `scripts/test-winpe-image.py`, and historical FD11BUILD2 paths asserted
  diff-only/exact, not tree-token; R01TRACE/ROWSTRIAGE/MANIFEST/READBACK/
  SECLOG/ENVDXE/PUSH30 are whitelist this round so not in excluded tokens).
- Sibling-lane files present in worktree at/after commit time (modified
  `README.md`, `acpi/ASSERTSCAN-AUDIT.md`, `scripts/fd-build-windows9.sh`,
  `scripts/test-assertscan.py`, `scripts/test-winpe-image.py`; untracked
  FD11BUILD/PILPGMRECOVER/SCRIPTDIFF/AUDSTACK/BDSWIN/DXEASSERT/R08TRACE/
  README3 audits + tests, `patches/fd11-defaults.patch`,
  `patches/stage-drivers-audstack.patch`)
  left untouched and uncommitted (except this lane's deliverables
  `PUSH31-AUDIT.md`, `scripts/test-push31.py`, `logs/phase-push31-*.log`).

## Harness

- `scripts/test-push31.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, checker sha256 via
  `git show` (HEAD+commit) == expected `1a70f677…`, stage-drivers sha256 via
  `git show` (HEAD+commit) == expected `db6c118e…`,
  fd-build-windows11 sha256 via `git show` (HEAD+commit) == expected
  `f047066b…`, whitelist 15/15 in commit+HEAD tree, diff (88c91d7..commit)
  == 15 expected whitelist files exactly, excluded absent from tree+diff
  (incl. DXEASSERT/README3/GPUWIN/DEVSWEEP/R08TRACE/GUIDE5/APCENSUS
  tokens, `config/a71.env`, `vendor/**`, `tmp/`+`out/` tree prefixes,
  `logs/**`+`README.md`+`BISECT-PROTOCOL.md` diff-only), blobs ≤1MiB,
  `remote==HEAD` via ls-remote → OVERALL PASS (exit 0,
  `logs/phase-push31-harness.log`).
- Seed: `python3 scripts/test-push31.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required, `logs/phase-push31-seed.log`).
- Harness re-run PASS post-cleanup in
  `logs/phase-push31-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push31/` created for scratch, removed at end of lane (verified
  absent in `logs/phase-push31-cleanup.log`); no other scratch. Logs + audit
  + harness are the deliverables, left uncommitted on disk.
