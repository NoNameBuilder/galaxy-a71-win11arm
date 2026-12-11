# PUSH6-AUDIT — whitelist commit+push since 5ef94e6

## Commit / remote proof

- Parent (snapshot base): `5ef94e691d5da3c33abbd263ec216f6fdca22868`
- Commit: `2b5e14990a38255c4ca4cb30b0b2043baadded5c`
- Subject: `work: UFSWIN/HOBZERO/Q6AFE audits, TAS mono S16 fix, push5 record`
- Push: no-force `git push origin HEAD` → `5ef94e6..2b5e149 HEAD -> main`
- Remote verify: `git ls-remote origin HEAD` =
  `2b5e14990a38255c4ca4cb30b0b2043baadded5c HEAD` == `git rev-parse HEAD`
- check-acpi blob sha256 (`git show 2b5e149…:scripts/check-acpi.py | sha256sum`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- Evidence: `logs/phase-push6-add.log`, `logs/phase-push6-commit.log`,
  `logs/phase-push6-push.log`, `logs/phase-push6-harness.log`,
  `logs/phase-push6-seed.log`, `logs/phase-push6-harness-postcleanup.log`

## Staged / committed files (11 new whitelist files)

`git add --sparse -- <11 present whitelist paths>` (never `-A`).
Pre-commit `git diff --cached --stat` == commit stat: 11 files, 1578 insertions(+),
84,530 bytes total (largest `scripts/test-hobzero.py` 18,803 bytes; none >1MB).
Staged set verified == whitelist exactly, no excluded path/token staged, before commit.

| File | Change |
|---|---|
| PUSH5-AUDIT.md | +80 |
| acpi/HOBZERO-AUDIT.md | +259 |
| acpi/Q6AFE-AUDIT.md | +230 |
| acpi/UFSWIN-AUDIT.md | +221 |
| patches/hobzero-note.patch | +19 |
| patches/tas256x-mono-fix.patch | +21 |
| patches/ufs-inf-fix.patch | +15 |
| scripts/test-hobzero.py | +253 |
| scripts/test-push5.py | +160 |
| scripts/test-q6afe.py | +151 |
| scripts/test-ufswin.py | +169 |

## Exclusions held

- Not staged/committed: GCD files (`acpi/GCD-AUDIT.md`,
  `patches/memmap-heap2-fix.patch`, `scripts/test-gcd.py`), WINPECHK files,
  FD11IASL files (`FD11IASL-AUDIT.md`, `scripts/test-fd11iasl.py`), FD11BUILD
  files (`FD11BUILD-AUDIT.md`, `scripts/test-fd11build.py`) + `out/` artifact,
  VENDRV/SUBSYS/BINSIZE/PPC3 lane files, `config/a71.env`, `vendor/**`,
  `tmp/**`, `logs/**`. Harness asserts these tokens/paths absent from commit
  tree+diff (SUBSYS/memmap-heap2 diff-only: legacy SUBSYS/MEMMAP files
  predate this commit in tree).
- Pre-existing uncommitted mods excluded (still dirty, untouched):
  `scripts/fd-build-windows11.sh` (FD11IASL-edited), `scripts/fd-build-windows9.sh`,
  `scripts/make-winpe-image.py`, `scripts/test-winpe-image.py`.
- Sibling-lane untracked files left untouched (FD11BUILD/FD11IASL/VENDRV/
  WINPECHK/BINSIZE/SUBSYS audits+harnesses seen in `git status` at end).

## Harness

- `scripts/test-push6.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD, check-acpi sha256 via
  `git show` == expected `1a70f677…`, whitelist 11/11 in commit+HEAD tree,
  diff (5ef94e6..commit) == whitelist exactly (11 files), excluded absent
  from tree+diff (incl. GCD/WINPECHK/FD11IASL/FD11BUILD/VENDRV/BINSIZE/PPC3
  tokens, `vendor/`+`out/` prefixes, fd11/winpe mods diff-only), blobs
  ≤1MiB, `remote==HEAD` via ls-remote → OVERALL PASS (exit 0).
- Seed: `python3 scripts/test-push6.py --seed config/a71.env` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required).
- Both runs logged in `logs/phase-push6-{harness,seed}.log`; harness re-run
  PASS post-cleanup in `logs/phase-push6-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push6/` created for scratch, removed at end of lane (verified
  absent); no other scratch. Logs + audit + harness are the deliverables,
  left uncommitted on disk.
