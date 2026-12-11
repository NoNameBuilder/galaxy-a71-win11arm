# PUSH11-AUDIT — whitelist commit+push since 1eb8edd

## Commit / remote proof

- Parent (snapshot base): `1eb8eddb48430c2e363755168606da0a54b45acc`
- Commit: `87d5549a8242bcd52f4b55a9f54fe739f7eb9100`
- Subject: `work: WinPE synth patch, AMSS subsys recover, heap2 gate audit, push10 record`
- Push: no-force `git push origin HEAD` → `1eb8edd..87d5549 HEAD -> main`
- Remote verify: `git ls-remote origin HEAD` =
  `87d5549a8242bcd52f4b55a9f54fe739f7eb9100 HEAD` == `git rev-parse HEAD`
- check-acpi blob sha256 (`git show 87d5549…:scripts/check-acpi.py | sha256sum`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- Evidence: `logs/phase-push11-add.log`, `logs/phase-push11-commit.log`,
  `logs/phase-push11-push.log`, `logs/phase-push11-harness.log`,
  `logs/phase-push11-seed.log`, `logs/phase-push11-harness-postcleanup.log`

## Staged / committed files (10 whitelist present, 9 new)

`git add --sparse -- <10 present whitelist paths>` (never `-A`).
`patches/moorea-amss-subsys.patch` is already tracked unchanged in parent
(`9ad0c807dec1729056964aceafbeca6dad0383cc282697f58598a948ed0b6203` in both
parent and commit), so the add is a no-op for it and the diff is 9 files.
Pre-commit `git diff --cached --stat` == commit stat: 9 files, 1340 insertions(+),
69,708 bytes total staged blob size (largest `scripts/test-heap2int.py` 12,632
bytes; none >1MB).
Staged set verified == 9 expected new whitelist files exactly, no excluded
path/token staged, before commit.

| File | Change |
|---|---|
| AMSSRECOVER-AUDIT.md | +119 |
| HEAP2INT-AUDIT.md | +139 |
| PUSH10-AUDIT.md | +66 |
| WINPESYNTH-AUDIT.md | +118 |
| patches/winpe-bootmgfw-synth.patch | +76 |
| scripts/test-amssrecover.py | +195 |
| scripts/test-heap2int.py | +254 |
| scripts/test-push10.py | +150 |
| scripts/test-winpesynth.py | +223 |
| patches/moorea-amss-subsys.patch | whitelist present, pre-tracked unchanged (not in diff) |

## Exclusions held

- Not staged/committed: MEMPROT/TASDEFAULTS/UKEREBASE/ASSERTSCAN/WINPEINT/
  PILPGMRECOVER/FDMEMMAP lane files (incl. FD11BUILD files),
  `scripts/make-winpe-image.py`, `scripts/fd-build-windows11.sh`,
  `config/a71.env`, `vendor/**`, `tmp/**`, `logs/**`, `out/**`.
  Harness asserts these paths/prefixes/tokens absent from commit tree+diff
  (fd11/fd9/winpe mods diff-only; `scripts/fd-build-windows11.sh` is a
  historical-tree path, asserted diff-only here).
- Pre-existing uncommitted mods excluded (still dirty, untouched):
  `scripts/fd-build-windows9.sh`, `scripts/make-winpe-image.py`,
  `scripts/test-winpe-image.py`.

## Harness

- `scripts/test-push11.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD tree, check-acpi sha256 via
  `git show` == expected `1a70f677…`, whitelist 10/10 in commit+HEAD tree,
  diff (1eb8edd..commit) == 9 expected new whitelist files exactly,
  pre-tracked moorea patch unchanged parent→commit, excluded absent
  from tree+diff (incl. MEMPROT/TASDEFAULTS/UKEREBASE/ASSERTSCAN/WINPEINT/
  PILPGMRECOVER/FDMEMMAP/FD11BUILD tokens, `config/a71.env`, `vendor/`+`out/`
  prefixes, fd11/fd9/winpe mods diff-only), blobs ≤1MiB, `remote==HEAD` via
  ls-remote → OVERALL PASS (exit 0).
- Seed: `python3 scripts/test-push11.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required). Bare `--seed` and `--seed config/a71.env` same path.
- Both runs logged in `logs/phase-push11-{harness,seed}.log`; harness re-run
  PASS post-cleanup in `logs/phase-push11-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push11/` created for scratch, removed at end of lane (verified
  absent); no other scratch. Logs + audit + harness are the deliverables,
  left uncommitted on disk.
