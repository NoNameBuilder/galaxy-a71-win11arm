# PUSH9-AUDIT — whitelist commit+push since 5cea624

## Commit / remote proof

- Parent (snapshot base): `5cea624f3179d168b925e5e5029b02b91e628460`
- Commit: `ef60f20d1e52d5d31789471972df678c1bca602f`
- Subject: `work: TAS PPC3 gate-off audit, push8 record`
- Push: no-force `git push origin HEAD` → `5cea624..ef60f20 HEAD -> main`
- Remote verify: `git ls-remote origin HEAD` =
  `ef60f20d1e52d5d31789471972df678c1bca602f HEAD` == `git rev-parse HEAD`
- check-acpi blob sha256 (`git show ef60f20…:scripts/check-acpi.py | sha256sum`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- Evidence: `logs/phase-push9-add.log`, `logs/phase-push9-commit.log`,
  `logs/phase-push9-push.log`, `logs/phase-push9-harness.log`,
  `logs/phase-push9-seed.log`, `logs/phase-push9-harness-postcleanup.log`

## Staged / committed files (5 whitelist files)

`git add --sparse -- <5 present whitelist paths>` (never `-A`).
Pre-commit `git diff --cached --stat` == commit stat: 5 files, 675 insertions(+),
32,511 bytes total blob size (largest `acpi/PPC3-AUDIT.md` 12,564 bytes; none >1MB).
Staged set verified == whitelist exactly, no excluded path/token staged, before commit.

| File | Change |
|---|---|
| PUSH8-AUDIT.md | +75 |
| acpi/PPC3-AUDIT.md | +230 |
| patches/tas256x-ppc3-fix.patch | +68 |
| scripts/test-ppc3.py | +157 |
| scripts/test-push8.py | +145 |

## Exclusions held

- Not staged/committed: GCD files (`acpi/GCD-AUDIT.md`,
  `patches/memmap-heap2-fix.patch`, `scripts/test-gcd.py`), MEMPROT/
  AMSSRECOVER/UKEWINBUILD/HEAP2INT/WINPESYNTH/TASDEFAULTS lane files,
  `config/a71.env`, `vendor/**`, `tmp/**`, `logs/**`, `out/**`.
  Harness asserts these paths/prefixes/tokens absent from commit tree+diff
  (winpe/fd9 mods diff-only).
- Pre-existing uncommitted mods excluded (still dirty, untouched):
  `scripts/fd-build-windows9.sh`, `scripts/make-winpe-image.py`,
  `scripts/test-winpe-image.py`.

## Harness

- `scripts/test-push9.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, check-acpi sha256 via
  `git show` == expected `1a70f677…`, whitelist 5/5 in commit+HEAD tree,
  diff (5cea624..commit) == whitelist exactly (5 files), excluded absent
  from tree+diff (incl. GCD/MEMPROT/AMSSRECOVER/UKEWINBUILD/HEAP2INT/
  WINPESYNTH/TASDEFAULTS/memmap-heap2 tokens, `vendor/`+`out/` prefixes,
  fd9/winpe mods diff-only), blobs ≤1MiB, `remote==HEAD` via ls-remote
  → OVERALL PASS (exit 0).
- Seed: `python3 scripts/test-push9.py --seed config/a71.env` (also
  `--seed config` and bare `--seed`) injects `config/a71.env` →
  FAIL `excluded-absent-tree bad=['config/a71.env']`, exit 1 (as required).
- Both runs logged in `logs/phase-push9-{harness,seed}.log`; harness re-run
  PASS post-cleanup in `logs/phase-push9-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push9/` created for scratch, removed at end of lane (verified
  absent); no other scratch. Logs + audit + harness are the deliverables,
  left uncommitted on disk.
