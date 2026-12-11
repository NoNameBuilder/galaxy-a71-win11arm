# PUSH5-AUDIT — whitelist commit+push since 13d6308

## Commit / remote proof

- Parent (snapshot base): `13d6308f868feb3ae88da0e24007e58f0f1a9f10`
- Commit: `5ef94e691d5da3c33abbd263ec216f6fdca22868`
- Subject: `work: TAS256X adapt draft, prodimg2 restores (e2e PASS), push4 record`
- Body: `TAS256X adapt draft patch+audit+harness; PRODIMG2 audit+harness, five restored scripts already in HEAD (e2e PASS); push4 audit+harness for 13d6308`
- Push: no-force `git push origin HEAD` → `13d6308..5ef94e6 HEAD -> main`
- Remote verify: `git ls-remote origin HEAD` = `5ef94e691d5da3c33abbd263ec216f6fdca22868 HEAD` == `git rev-parse HEAD`
- check-acpi blob sha256 (`git show 5ef94e6…:scripts/check-acpi.py | sha256sum`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- Evidence: `logs/phase-push5-add.log`, `logs/phase-push5-commit.log`,
  `logs/phase-push5-push.log`, `logs/phase-push5-harness.log`,
  `logs/phase-push5-seed.log`, `logs/phase-push5-harness-postcleanup.log`

## Staged / committed files (7 new; 12 whitelist paths incl. restored five)

`git add --sparse -- <7 present whitelist paths + 5 restored paths>` (never `-A`).
Pre-commit `git diff --cached --stat` == commit stat: 7 files, 1155 insertions(+),
57,114 bytes total (largest `acpi/TASADAPT-AUDIT.md` 18,530 bytes; none >1MB).
The 5 restored paths added but produced no diff: already in parent `13d6308`
byte-identical (PRODIMG2 restore, `H` cached, clean `git status`), so commit
diff = exactly the 7 new whitelist files; HEAD/commit tree contains all 12.

Note: spec named `TASADAPT-AUDIT.md`; present-only path confirmed via
`git status` is `acpi/TASADAPT-AUDIT.md` (no root copy) — that path committed.

| File | Change |
|---|---|
| PRODIMG2-AUDIT.md | +112 |
| PUSH4-AUDIT.md | +65 |
| acpi/TASADAPT-AUDIT.md | +356 |
| patches/tas256x-adapt-draft.patch | +215 |
| scripts/test-prodimg2.py | +83 |
| scripts/test-push4.py | +147 |
| scripts/test-tasadapt.py | +177 |

Restored five (in HEAD tree, blob sha256 == PRODIMG2-AUDIT recorded):
`scripts/test-production-e2e.py` `83eb8a8e…` (23,884 B),
`scripts/test-preinjected-wim.py` `998dc226…` (32,189 B),
`scripts/make-image-rehearsal.py` `0b2eb6d8…` (11,781 B),
`scripts/test-image-rehearsal.py` `1d1a0190…` (12,111 B),
`scripts/validate.py` `34bc0695…` (3,673 B). No diff vs parent.

## Exclusions held

- Not staged/committed: GCD files (`acpi/GCD-AUDIT.md`,
  `patches/memmap-heap2-fix.patch`, `scripts/test-gcd.py`), FD11BUILD/FD11IASL
  files (`FD11BUILD-AUDIT.md`, `scripts/test-fd11build.py`) + `out/` artifact,
  HOBZERO files (`patches/hobzero-note.patch`, `scripts/test-hobzero.py`),
  UFSWIN files (`acpi/UFSWIN-AUDIT.md`, `patches/ufs-inf-fix.patch`,
  `scripts/test-ufswin.py`), Q6AFE/VENDRV tokens (none present), `config/a71.env`,
  `vendor/**`, `tmp/**`, `logs/**`.
- Pre-existing uncommitted mods excluded (still dirty, untouched):
  `scripts/fd-build-windows11.sh` (FD11IASL-edited), `scripts/fd-build-windows9.sh`,
  `scripts/make-winpe-image.py`, `scripts/test-winpe-image.py`.
- Sibling-lane untracked files left untouched (FD11BUILD, HOBZERO, UFSWIN
  audits/harnesses/patches seen in `git status`).

## Harness

- `scripts/test-push5.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor/HEAD, check-acpi sha256 via
  `git show` == expected, whitelist+restored5 12/12 in commit+HEAD tree,
  restored5 blob sha256 match, diff == whitelist (7 files), excluded absent
  from tree+diff (incl. HOBZERO/UFSWIN/Q6AFE/VENDRV tokens, `vendor/`+`out/`
  prefixes, fd11/winpe mods diff-only), blobs ≤1MiB, `remote==HEAD` via
  ls-remote → OVERALL PASS (exit 0).
- Seed: `python3 scripts/test-push5.py --seed config/a71.env` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  exit 1 (as required).
- Both runs logged in `logs/phase-push5-{harness,seed}.log`; harness re-run
  PASS post-cleanup in `logs/phase-push5-harness-postcleanup.log`.

## Cleanup

- `tmp/phase-push5/` created for scratch, removed at end of lane (verified
  absent); no other scratch. Logs + audit + harness are the deliverables,
  left uncommitted on disk.
