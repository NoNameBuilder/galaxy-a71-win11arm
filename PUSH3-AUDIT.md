# PUSH3-AUDIT — whitelist commit+push since 56f569ac

## Commit / remote proof

- Parent (snapshot base): `56f569ac82fd0d8ceb82e65d9f2e50adb3e66dec`
- Commit: `378512f556b8f6b06a2ff8211d30c51983422da8`
- Subject: `work: validator v9 (CAMP+6035), FD11 script vendor wiring, prod scripts restored, push2 audit`
- Body: `check-acpi v9 CAMP+6035; FD11 windows11 vendor wiring; prod scripts + prodimg/push2/audiostk/checkint/fd11vendor audits+harnesses`
- Push: no-force `git push origin HEAD` → `56f569a..378512f HEAD -> main`
- Remote verify: `git ls-remote origin HEAD` = `378512f556b8f6b06a2ff8211d30c51983422da8 HEAD` == `git rev-parse HEAD`
- check-acpi blob sha256 (`git show HEAD:scripts/check-acpi.py | sha256sum`):
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` (matches expected)
- Evidence: `logs/phase-push3-push.log`, `logs/phase-push3-harness.log`, `logs/phase-push3-seed.log`

## Staged / committed files (13, sparse add, none >1MB, no excluded path)

`git diff --cached --stat` pre-commit == commit stat: 13 files, 1846 insertions(+), 7 deletions(-).

| File | Change |
|---|---|
| PRODIMG-AUDIT.md | +116 |
| PUSH2-AUDIT.md | +168 |
| acpi/AUDIOSTK-AUDIT.md | +172 |
| acpi/CHECKINT-AUDIT.md | +115 |
| acpi/FD11VENDOR-AUDIT.md | +89 |
| acpi/extra-spkdep.dsl | +21 |
| scripts/check-acpi.py | +33/-7 (modified) |
| scripts/fd-build-windows11.sh | +306 |
| scripts/test-audiostk.py | +265 |
| scripts/test-checkint.py | +118 |
| scripts/test-fd11vendor.py | +177 |
| scripts/test-prodimg.py | +137 |
| scripts/test-push2.py | +129 |

Whitelist total 18 paths. 5 already clean in parent `56f569a` tree, so sparse-add
was a no-op for them and they do not appear in the commit diff (present in HEAD tree,
verified 18/18 by harness): `scripts/wim-stage.py`, `scripts/stage-drivers.py`,
`scripts/make-gpt.py`, `scripts/test-wim-stage.py`, `scripts/test-production-image.py`.

## Exclusions held

- Not staged/committed: PRODIMG2 outputs, GCD files, MMUALLOC files, GCCBCR files,
  TASADAPT files, FD11BUILD files + `out/SILICIUM_UEFI-windows11.fd`, `config/a71.env`,
  `vendor/**`, `tmp/**`, `logs/**`.
- Pre-existing uncommitted mods excluded (still dirty, untouched):
  `scripts/fd-build-windows9.sh`, `scripts/make-winpe-image.py`, `scripts/test-winpe-image.py`.
- Restored `scripts/test-production-e2e.py` pre-exists in parent tree history; not
  touched by this commit (absent from diff — the only honest scope for it).
- Sibling-lane untracked files left untouched (e.g. MMUALLOC/GCCBCR/TASADAPT/FD11BUILD
  audits, harnesses, patches seen in `git status`).

## Harness

- `scripts/test-push3.py` (stdlib only, uncommitted deliverable for next push lane):
  PASS all — commit exists/parent/ancestor, check-acpi sha256 == expected,
  whitelist 18/18 in commit tree, diff ⊆ whitelist (13 files, includes check-acpi),
  excluded absent from tree+diff, `remote==HEAD` via ls-remote → OVERALL PASS (exit 0).
- Seed: `python3 scripts/test-push3.py --seed` injects `config/a71.env` → FAIL
  `excluded-absent-tree bad=['config/a71.env']`, exit 1 (as required).
- Both runs logged in `logs/phase-push3-{harness,seed}.log`; harness re-run PASS
  post-cleanup below.

## Cleanup

- `tmp/phase-push3/` created for scratch, removed at end of lane (no other scratch;
  logs + audit + harness are the deliverables, left uncommitted on disk).
