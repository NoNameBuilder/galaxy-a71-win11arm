# PUSH12-AUDIT — whitelist commit+push since 87d5549

## Commit / remote proof

- Parent (snapshot base): `87d5549a8242bcd52f4b55a9f54fe739f7eb9100`
- Commit: `2df6743ce87b7fa8ca8dc4e73f56168790d35d99`
- Subject: `work: MEMPROT unreachable proof, TAS defaults negative, WinPE builder live synth, push11 record`
- Push: no-force `git push origin HEAD` → rc 0 (`logs/phase-push12-push.log`)
- Remote verify: `git ls-remote origin HEAD` =
  `2df6743ce87b7fa8ca8dc4e73f56168790d35d99 HEAD` == `git rev-parse HEAD`
  (`logs/phase-push12-lsremote.log`)
- check-acpi blob sha256 (`git show 2df6743…:scripts/check-acpi.py | sha256sum`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- builder blob sha256 (`git show 2df6743…:scripts/make-winpe-image.py | sha256sum`):
  `594a157e34da860a002205067ece6080a909e66c99667ef5e4264053f32b4e49`
  (== WINPEINT-AUDIT post-patch sha)
- Evidence: `logs/phase-push12-{add,commit,push,lsremote,harness,seed,harness-postcleanup}.log`

## Staged / committed files (10 whitelist present, 10 in diff)

`git add --sparse -- <10 present whitelist paths>` (never `-A`).
Pre-commit `git diff --cached --stat` == commit stat: 10 files,
1526 insertions(+), 13 deletions(-), 93,495 bytes total staged blob size
(largest `acpi/MEMPROT-AUDIT.md` 15,655 bytes; none >1MB).
Staged set verified == 10 expected whitelist files exactly, no excluded
path/token staged, before commit.

| File | Change |
|---|---|
| PUSH11-AUDIT.md | new |
| WINPEINT-AUDIT.md | new |
| acpi/MEMPROT-AUDIT.md | new |
| acpi/TASDEFAULTS-AUDIT.md | new |
| patches/tas256x-defaults-fix.patch | new |
| scripts/make-winpe-image.py | modified (live synth, builder sha above) |
| scripts/test-memprot.py | new |
| scripts/test-push11.py | new |
| scripts/test-tasdefaults.py | new |
| scripts/test-winpeint.py | new |

## Exclusions held

- Not staged/committed: UKEREBASE/ASSERTSCAN/PILPGMRECOVER/FDMEMMAP/
  WINPEBUILD/TASSTAGE/DXESEQ lane files, FD11BUILD lane files
  (incl. `patches/uke-gccbcr-fix2.patch`), `config/a71.env`,
  `vendor/**`, `tmp/**`, `logs/**`, `out/**` (incl. `out/a71-winpe.img`).
  Harness asserts these paths/prefixes/tokens absent from commit tree+diff
  (fd9/test-winpe-image mods diff-only; historical `logs/**` tree paths
  asserted diff-only here).
- Pre-existing uncommitted mods excluded (still dirty, untouched):
  `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
  (`scripts/make-winpe-image.py` was whitelisted this lane and committed.)

## Harness

- `scripts/test-push12.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, check-acpi sha256 via
  `git show` == expected `1a70f677…`, builder sha256 via `git show` ==
  `594a157e…`, whitelist 10/10 in commit+HEAD tree, diff (87d5549..commit)
  == 10 expected whitelist files exactly, excluded absent from tree+diff
  (incl. UKEREBASE/ASSERTSCAN/PILPGMRECOVER/FDMEMMAP/WINPEBUILD/TASSTAGE/
  DXESEQ/FD11BUILD tokens, `config/a71.env`, `vendor/`+`out/`+`tmp/`
  prefixes, fd9/test-winpe mods diff-only), blobs ≤1MiB, `remote==HEAD` via
  ls-remote → OVERALL PASS (exit 0).
- Seed: `python3 scripts/test-push12.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required).
- Both runs logged in `logs/phase-push12-{harness,seed}.log`; harness re-run
  PASS post-cleanup in `logs/phase-push12-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push12/` created for scratch, removed at end of lane (verified
  absent); no other scratch. Logs + audit + harness are the deliverables,
  left uncommitted on disk.
