# PUSH8-AUDIT — whitelist commit+push since 83ee59b

## Commit / remote proof

- Parent (snapshot base): `83ee59b2b5b710c243c8a5648a5d0c6c6ddc4ad5`
- Commit: `5cea624f3179d168b925e5e5029b02b91e628460`
- Subject: `work: SUBSYS/VENDRV/BOOT11/WINPECHK audits, push7 record`
- Push: no-force `git push origin HEAD` → `83ee59b..5cea624 HEAD -> main`
- Remote verify: `git ls-remote origin HEAD` =
  `5cea624f3179d168b925e5e5029b02b91e628460 HEAD` == `git rev-parse HEAD`
- check-acpi blob sha256 (`git show 5cea624…:scripts/check-acpi.py | sha256sum`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- Evidence: `logs/phase-push8-add.log`, `logs/phase-push8-commit.log`,
  `logs/phase-push8-push.log`, `logs/phase-push8-harness.log`,
  `logs/phase-push8-seed.log`, `logs/phase-push8-harness-postcleanup.log`

## Staged / committed files (11 whitelist files)

`git add --sparse -- <11 present whitelist paths>` (never `-A`).
Pre-commit `git diff --cached --stat` == commit stat: 11 files, 1714 insertions(+),
226 deletions(-), 93,351 bytes total blob size (largest
`VENDRV-AUDIT.md` 16,320 bytes; none >1MB).
Staged set verified == whitelist exactly, no excluded path/token staged, before commit.

| File | Change |
|---|---|
| BOOT11-AUDIT.md | +81 |
| PUSH7-AUDIT.md | +74 |
| VENDRV-AUDIT.md | +217 |
| WINPECHK-AUDIT.md | +185 |
| acpi/SUBSYS-AUDIT.md | +182 -226 |
| patches/subsys-strategy.patch | +14 |
| scripts/test-boot11.py | +243 |
| scripts/test-push7.py | +149 |
| scripts/test-subsys.py | +154 |
| scripts/test-vendrv.py | +159 |
| scripts/test-winpechk.py | +256 |

## Exclusions held

- Not staged/committed: GCD files (`acpi/GCD-AUDIT.md`,
  `patches/memmap-heap2-fix.patch`, `scripts/test-gcd.py`), PPC3 files
  (`acpi/PPC3-AUDIT.md`, `patches/tas256x-ppc3-fix.patch`,
  `scripts/test-ppc3.py`), MEMPROT/AMSSRECOVER/UKEWINBUILD/HEAP2INT/
  WINPESYNTH lane files, FD11BUILD files (`FD11BUILD-AUDIT.md`,
  `scripts/test-fd11build.py`), `config/a71.env`, `vendor/**`,
  `tmp/**`, `logs/**`, `out/**`. Harness asserts these paths/prefixes/
  tokens absent from commit tree+diff (winpe/fd9 mods diff-only).
- Pre-existing uncommitted mods excluded (still dirty, untouched):
  `scripts/fd-build-windows9.sh`, `scripts/make-winpe-image.py`,
  `scripts/test-winpe-image.py`.
- Sibling-lane untracked files left untouched (FD11BUILD/PPC3/UKEWINBUILD
  audits+harnesses seen in `git status` at end).

## Harness

- `scripts/test-push8.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD, check-acpi sha256 via
  `git show` == expected `1a70f677…`, whitelist 11/11 in commit+HEAD tree,
  diff (83ee59b..commit) == whitelist exactly (11 files), excluded absent
  from tree+diff (incl. GCD/PPC3/MEMPROT/AMSSRECOVER/UKEWINBUILD/HEAP2INT/
  WINPESYNTH/FD11BUILD/memmap-heap2 tokens, `vendor/`+`out/` prefixes,
  fd9/winpe mods diff-only), blobs ≤1MiB, `remote==HEAD` via ls-remote
  → OVERALL PASS (exit 0).
- Seed: `python3 scripts/test-push8.py --seed config/a71.env` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required).
- Both runs logged in `logs/phase-push8-{harness,seed}.log`; harness re-run
  PASS post-cleanup in `logs/phase-push8-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push8/` created for scratch, removed at end of lane (verified
  absent); no other scratch. Logs + audit + harness are the deliverables,
  left uncommitted on disk.
