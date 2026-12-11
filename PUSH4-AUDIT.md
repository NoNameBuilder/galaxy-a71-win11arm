# PUSH4-AUDIT — whitelist commit+push since 378512f

## Commit / remote proof

- Parent (snapshot base): `378512f556b8f6b06a2ff8211d30c51983422da8`
- Commit: `13d6308f868feb3ae88da0e24007e58f0f1a9f10`
- Subject: `work: UKE GCCBCR removal, MMU alloc audit, push3 record`
- Body: `UKE GCCBCR removal patch+audit+harness; MMU alloc audit+note+harness; push3 audit+harness for 378512f`
- Push: no-force `git push origin HEAD` → `378512f..13d6308 HEAD -> main`
- Remote verify: `git ls-remote origin HEAD` = `13d6308f868feb3ae88da0e24007e58f0f1a9f10 HEAD` == `git rev-parse HEAD`
- check-acpi blob sha256 (`git show 13d6308f868feb3ae88da0e24007e58f0f1a9f10:scripts/check-acpi.py | sha256sum`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- Evidence: `logs/phase-push4-push.log`, `logs/phase-push4-harness.log`,
  `logs/phase-push4-seed.log`, `logs/phase-push4-harness-postcleanup.log`

## Staged / committed files (8, sparse add, none >1MB, no excluded path)

`git add --sparse -- <8 present whitelist paths>` (never `-A`).
Pre-commit `git diff --cached --stat` == commit stat: 8 files, 1284 insertions(+),
75,836 bytes total (largest `scripts/test-mmualoc.py` 28,395 bytes).

| File | Change |
|---|---|
| PUSH3-AUDIT.md | +66 |
| acpi/GCCBCR-AUDIT.md | +212 |
| acpi/MMUALLOC-AUDIT.md | +259 |
| patches/mmualoc-note.patch | +19 |
| patches/uke-gccbcr-fix.patch | +103 |
| scripts/test-gccbcr.py | +146 |
| scripts/test-mmualoc.py | +368 |
| scripts/test-push3.py | +111 |

## Exclusions held

- Not staged/committed: GCD files (`acpi/GCD-AUDIT.md`,
  `patches/memmap-heap2-fix.patch`, `scripts/test-gcd.py`), TASADAPT files
  (`acpi/TASADAPT-AUDIT.md`, `patches/tas256x-adapt-draft.patch`,
  `scripts/test-tasadapt.py`), PRODIMG2 outputs, FD11BUILD files +
  `out/` artifact, HOBZERO files, UFSWIN files, `config/a71.env`,
  `vendor/**`, `tmp/**`, `logs/**`.
- Pre-existing uncommitted mods excluded (still dirty, untouched):
  `scripts/fd-build-windows9.sh`, `scripts/make-winpe-image.py`,
  `scripts/test-winpe-image.py`.
- Sibling-lane untracked files left untouched (e.g. FD11BUILD, TASADAPT,
  PRODIMG2, UFSWIN audits/harnesses/patches seen in `git status`).

## Harness

- `scripts/test-push4.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD, check-acpi sha256 via
  `git show` == expected, whitelist 8/8 in commit+HEAD tree, diff ==
  whitelist (8 files), excluded absent from tree+diff (incl. HOBZERO/UFSWIN
  tokens, `vendor/`+`out/` prefixes), blobs ≤1MiB, `remote==HEAD` via
  ls-remote → OVERALL PASS (exit 0).
- Seed: `python3 scripts/test-push4.py --seed config/a71.env` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required).
- Both runs logged in `logs/phase-push4-{harness,seed}.log`; harness re-run
  PASS post-cleanup in `logs/phase-push4-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push4/` created for scratch, removed at end of lane (verified
  absent); no other scratch. Logs + audit + harness are the deliverables,
  left uncommitted on disk.
