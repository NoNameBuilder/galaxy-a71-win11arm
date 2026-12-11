# PUSH7-AUDIT — whitelist commit+push since 2b5e149

## Commit / remote proof

- Parent (snapshot base): `2b5e14990a38255c4ca4cb30b0b2043baadded5c`
- Commit: `83ee59b2b5b710c243c8a5648a5d0c6c6ddc4ad5`
- Subject: `work: FD11 iasl 6035 fix + build proof, BINSIZE audit, push6 record`
- Push: no-force `git push origin HEAD` → `2b5e149..83ee59b HEAD -> main`
- Remote verify: `git ls-remote origin HEAD` =
  `83ee59b2b5b710c243c8a5648a5d0c6c6ddc4ad5 HEAD` == `git rev-parse HEAD`
- check-acpi blob sha256 (`git show 83ee59b…:scripts/check-acpi.py | sha256sum`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- Evidence: `logs/phase-push7-add.log`, `logs/phase-push7-commit.log`,
  `logs/phase-push7-push.log`, `logs/phase-push7-harness.log`,
  `logs/phase-push7-seed.log`, `logs/phase-push7-harness-postcleanup.log`

## Staged / committed files (7 whitelist files)

`git add --sparse -- <7 present whitelist paths>` (never `-A`).
Pre-commit `git diff --cached --stat` == commit stat: 7 files, 869 insertions(+),
1 deletion(-), 61,016 bytes total blob size (largest
`scripts/fd-build-windows11.sh` 21,136 bytes; none >1MB).
Staged set verified == whitelist exactly, no excluded path/token staged, before commit.

| File | Change |
|---|---|
| FD11IASL-AUDIT.md | +93 |
| PUSH6-AUDIT.md | +73 |
| acpi/BINSIZE-AUDIT.md | +185 |
| scripts/fd-build-windows11.sh | +4 -1 (iasl `-vw 6035`) |
| scripts/test-binsize.py | +110 |
| scripts/test-fd11iasl.py | +260 |
| scripts/test-push6.py | +145 |

## Exclusions held

- Not staged/committed: GCD files (`acpi/GCD-AUDIT.md`,
  `patches/memmap-heap2-fix.patch`, `scripts/test-gcd.py`), SUBSYS lane files
  (`patches/subsys-strategy.patch`, `scripts/test-subsys.py`), PPC3 files
  (`patches/tas256x-ppc3-fix.patch`, `scripts/test-ppc3.py`), VENDRV files
  (`VENDRV-AUDIT.md`, `scripts/test-vendrv.py`), WINPECHK files
  (`WINPECHK-AUDIT.md`, `scripts/test-winpechk.py`), BOOT11 files
  (`BOOT11-AUDIT.md`, `scripts/test-boot11.py`, `out/Mu-a71-boot11.img`),
  MEMPROT/FD11BUILD lanes (`FD11BUILD-AUDIT.md`, `scripts/test-fd11build.py`),
  `out/SILICIUM_UEFI-windows11.fd` (gitignored anyway), `config/a71.env`,
  `vendor/**`, `tmp/**`, `logs/**`. Harness asserts these paths/prefixes/
  tokens absent from commit tree+diff (SUBSYS/PPC3 tokens diff-only: legacy
  SUBSYS files predate this commit in tree).
- Pre-existing uncommitted mods excluded (still dirty, untouched):
  `acpi/SUBSYS-AUDIT.md`, `scripts/fd-build-windows9.sh`,
  `scripts/make-winpe-image.py`, `scripts/test-winpe-image.py`.
- Sibling-lane untracked files left untouched (BOOT11/FD11BUILD/VENDRV/
  WINPECHK/SUBSYS/PPC3 audits+harnesses seen in `git status` at end).

## Harness

- `scripts/test-push7.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD, check-acpi sha256 via
  `git show` == expected `1a70f677…`, whitelist 7/7 in commit+HEAD tree,
  diff (2b5e149..commit) == whitelist exactly (7 files), excluded absent
  from tree+diff (incl. GCD/SUBSYS/PPC3/VENDRV/WINPECHK/BOOT11/MEMPROT/
  FD11BUILD tokens, `vendor/`+`out/` prefixes, fd9/winpe mods diff-only),
  blobs ≤1MiB, `remote==HEAD` via ls-remote → OVERALL PASS (exit 0).
- Seed: `python3 scripts/test-push7.py --seed config/a71.env` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required).
- Both runs logged in `logs/phase-push7-{harness,seed}.log`; harness re-run
  PASS post-cleanup in `logs/phase-push7-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push7/` created for scratch, removed at end of lane (verified
  absent); no other scratch. Logs + audit + harness are the deliverables,
  left uncommitted on disk.
