# PUSH10-AUDIT — whitelist commit+push since ef60f20

## Commit / remote proof

- Parent (snapshot base): `ef60f20d1e52d5d31789471972df678c1bca602f`
- Commit: `1eb8eddb48430c2e363755168606da0a54b45acc`
- Subject: `work: GCD negative verdict (size assert unreachable), UKE build spec, push9 record`
- Push: no-force `git push origin HEAD` → `ef60f20..1eb8edd HEAD -> main`
- Remote verify: `git ls-remote origin HEAD` =
  `1eb8eddb48430c2e363755168606da0a54b45acc HEAD` == `git rev-parse HEAD`
- check-acpi blob sha256 (`git show 1eb8edd…:scripts/check-acpi.py | sha256sum`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- Evidence: `logs/phase-push10-add.log`, `logs/phase-push10-commit.log`,
  `logs/phase-push10-push.log`, `logs/phase-push10-harness.log`,
  `logs/phase-push10-seed.log`, `logs/phase-push10-harness-postcleanup.log`

## Staged / committed files (7 whitelist files)

`git add --sparse -- <7 present whitelist paths>` (never `-A`).
Pre-commit `git diff --cached --stat` == commit stat: 7 files, 1165 insertions(+),
59,665 bytes total blob size (largest `scripts/test-gcd.py` 18,571 bytes; none >1MB).
Staged set verified == whitelist exactly, no excluded path/token staged, before commit.

| File | Change |
|---|---|
| PUSH9-AUDIT.md | +64 |
| acpi/GCD-AUDIT.md | +176 |
| acpi/UKEWINBUILD-AUDIT.md | +224 |
| patches/memmap-heap2-fix.patch | +20 |
| scripts/test-gcd.py | +350 |
| scripts/test-push9.py | +148 |
| scripts/test-ukewinbuild.py | +183 |

## Exclusions held

- Not staged/committed: MEMPROT/AMSSRECOVER/HEAP2INT/WINPESYNTH/TASDEFAULTS/
  UKEREBASE/ASSERTSCAN lane files, FD11BUILD files, `config/a71.env`,
  `vendor/**`, `tmp/**`, `logs/**`, `out/**`.
  Harness asserts these paths/prefixes/tokens absent from commit tree+diff
  (fd11/winpe/fd9 mods diff-only; `scripts/fd-build-windows11.sh` is a
  historical-tree path, asserted diff-only here).
- Pre-existing uncommitted mods excluded (still dirty, untouched):
  `scripts/fd-build-windows9.sh`, `scripts/make-winpe-image.py`,
  `scripts/test-winpe-image.py`.

## Harness

- `scripts/test-push10.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, check-acpi sha256 via
  `git show` == expected `1a70f677…`, whitelist 7/7 in commit+HEAD tree,
  diff (ef60f20..commit) == whitelist exactly (7 files), excluded absent
  from tree+diff (incl. MEMPROT/AMSSRECOVER/HEAP2INT/WINPESYNTH/TASDEFAULTS/
  UKEREBASE/ASSERTSCAN/FD11BUILD tokens, `config/a71.env`, `vendor/`+`out/`
  prefixes, fd11/fd9/winpe mods diff-only), blobs ≤1MiB, `remote==HEAD` via
  ls-remote → OVERALL PASS (exit 0).
- Seed: `python3 scripts/test-push10.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required). Bare `--seed` and `--seed config/a71.env` same path.
- Both runs logged in `logs/phase-push10-{harness,seed}.log`; harness re-run
  PASS post-cleanup in `logs/phase-push10-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push10/` created for scratch, removed at end of lane (verified
  absent); no other scratch. Logs + audit + harness are the deliverables,
  left uncommitted on disk.
