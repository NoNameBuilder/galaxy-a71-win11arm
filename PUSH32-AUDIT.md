# PUSH32-AUDIT — whitelist commit+push since 20a78e9

## Commit / remote proof

- Parent (snapshot base): `20a78e95b97e43c3a91f5726bc9e8afa65a69bbd`
- Commit: `354b9fe692ee3fcf513999284935eb6c30d0535b`
- Subject: `work: DxeCore non-Length census (paraphrase likely wrong), R08 margin trace, push31 record`
- Push: no-force `git push origin main` → rc 0
  (`20a78e9..354b9fe main -> main`, `logs/phase-push32-push.log`)
- Remote verify: `git ls-remote origin HEAD` =
  `354b9fe692ee3fcf513999284935eb6c30d0535b HEAD` == `git rev-parse HEAD`
  (`logs/phase-push32-lsremote.log`)
- checker blob sha256 (`git show HEAD:scripts/check-acpi.py`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- stage-drivers blob sha256 (`git show HEAD:scripts/stage-drivers.py`):
  `db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831`
  (matches expected)
- fd-build-windows11 blob sha256 (`git show HEAD:scripts/fd-build-windows11.sh`):
  `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` (matches expected)
- Evidence: `logs/phase-push32-{precheck,staged,commit,push,lsremote,harness,seed,harness-postcleanup,cleanup}.log`
  (plus `add.log`)

## Staged / committed files (6 whitelist present, 6 in diff)

`git add --sparse -- <6 present whitelist paths>` (never `-A`).
Pre-commit staged set == whitelist exactly, no excluded path staged.
Commit stat: 6 files, 1036 insertions(+),
61,474 bytes total whitelist blob size (largest `scripts/test-r08trace.py`
15,392 bytes; none >1MB, total <1MB).
(`logs/phase-push32-{precheck,staged,commit}.log`)

| File | Change |
|---|---|
| PUSH31-AUDIT.md | new |
| scripts/test-push31.py | new |
| acpi/DXEASSERT-AUDIT.md | new |
| scripts/test-dxeassert.py | new |
| acpi/R08TRACE-AUDIT.md | new |
| scripts/test-r08trace.py | new |

## Exclusions held

- Not staged/committed: README3/GPUWIN/DEVSWEEP/GUIDE5/APCENSUS/
  HANGSYNTH/PAGEASSERT lane files; `README.md` (README3 editing);
  `BISECT-PROTOCOL.md` (GUIDE5 editing); `config/a71.env`;
  `vendor/**`; `tmp/**`; `logs/**`; `out/**` (incl driver-manifest.json).
  Harness asserts these paths/prefixes/tokens absent from commit diff and
  never-tracked paths absent from HEAD tree (historical `logs/**` tree paths,
  `README.md`/`BISECT-PROTOCOL.md`/`acpi/ASSERTSCAN-AUDIT.md`/
  `scripts/fd-build-windows9.sh`/`scripts/test-assertscan.py`/
  `scripts/test-winpe-image.py`, and historical FD11BUILD2 paths asserted
  diff-only/exact, not tree-token; DXEASSERT/R08TRACE/PUSH31 are whitelist
  this round so not in excluded tokens).
- Sibling-lane files present in worktree at/after commit time (modified
  `README.md`, `acpi/ASSERTSCAN-AUDIT.md`, `scripts/fd-build-windows9.sh`,
  `scripts/test-assertscan.py`, `scripts/test-winpe-image.py`; untracked
  FD11BUILD/PILPGMRECOVER/SCRIPTDIFF/AUDSTACK/BDSWIN/README3/GPUWIN/
  HANGSYNTH audits + tests, `patches/fd11-defaults.patch`,
  `patches/stage-drivers-audstack.patch`)
  left untouched and uncommitted (except this lane's deliverables
  `PUSH32-AUDIT.md`, `scripts/test-push32.py`, `logs/phase-push32-*.log`).

## Harness

- `scripts/test-push32.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, checker sha256 via
  `git show` (HEAD+commit) == expected `1a70f677…`, stage-drivers sha256 via
  `git show` (HEAD+commit) == expected `db6c118e…`,
  fd-build-windows11 sha256 via `git show` (HEAD+commit) == expected
  `f047066b…`, whitelist 6/6 in commit+HEAD tree, diff (20a78e9..commit)
  == 6 expected whitelist files exactly, excluded absent from tree+diff
  (incl. README3/GPUWIN/DEVSWEEP/GUIDE5/APCENSUS/HANGSYNTH/PAGEASSERT
  tokens, `config/a71.env`, `vendor/**`, `tmp/`+`out/` tree prefixes,
  `logs/**`+`README.md`+`BISECT-PROTOCOL.md` diff-only), blobs ≤1MiB,
  `remote==HEAD` via ls-remote → OVERALL PASS (exit 0,
  `logs/phase-push32-harness.log`).
- Seed: `python3 scripts/test-push32.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required, `logs/phase-push32-seed.log`).
- Harness re-run PASS post-cleanup in
  `logs/phase-push32-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push32/` created for scratch, removed at end of lane (verified
  absent in `logs/phase-push32-cleanup.log`); no other scratch. Logs + audit
  + harness are the deliverables, left uncommitted on disk.
