# PUSH158 — commit+push since PUSH157

## STEP0
- HEAD (expected, actual): `ac4bf5bff93ac13dc7669b9856747d065c78863f` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH157-AUDIT.md` (3616 B, absent vs HEAD)
  - `scripts/test-push157.py` (9993 B, absent vs HEAD)
  - `STATUS65-AUDIT.md` (42219 B, absent vs HEAD)
  - `scripts/test-status65.py` (14264 B, absent vs HEAD)
  - `RELEASE57-AUDIT.md` (31805 B, absent vs HEAD)
  - `scripts/test-release57.py` (21494 B, absent vs HEAD)
  - `HEALTH85-AUDIT.md` (15544 B, absent vs HEAD)
  - `scripts/test-health85.py` (3503 B, absent vs HEAD)
  - `ASSETS71-AUDIT.md` (17259 B, absent vs HEAD)
  - `scripts/test-assets71.py` (10894 B, absent vs HEAD)
  - `TMPIMAGE59-AUDIT.md` (19113 B, absent vs HEAD)
  - `scripts/test-tmpimage59.py` (4518 B, absent vs HEAD)
- Candidates checked: 12 expected; all 12 present on disk, so derived whitelist = 12. No ambiguity.
- Total committed blobs 194222 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze, not staged (6 audit/script lane files): `acpi/HANGSYNTH57-AUDIT.md`, `scripts/test-hangsynth57.py`, `TMPIMAGE66-AUDIT.md`, `scripts/test-tmpimage66.py`, `PHONEREADY9-AUDIT.md`, `scripts/test-phoneready9.py`. STATUS66, RELEASE58, ASSETS73 lane audit/script files absent at STEP0 freeze. All excluded lane tokens (`STATUS66`, `RELEASE58`, `HANGSYNTH57`, `ASSETS73`, `TMPIMAGE66`, `PHONEREADY9`) are token-checked in tree/diff as scoped. `STATUSRC1-AUDIT.md` and `scripts/test-statusrc1.py` present modified tracked in HEAD tree, diff-scoped only.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `ASSERTSCANFIX-AUDIT.md` (tracked), `scripts/test-assertscan.py` (tracked), HOLDs `scripts/fd-build-windows9.sh` (tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `8c766bfb89689084da9d1e55b34c3a530088ac76`
  - Subject: `work: push157 record, status65, release57, health85, assets71, tmpimage59`
  - Parent: `ac4bf5bff93ac13dc7669b9856747d065c78863f`
  - Diff: exactly 12 files, 194222 B, 2783 insertions.
- Push: no-force, `ac4bf5b..8c766bf main -> main`. `git ls-remote origin HEAD` == `8c766bfb89689084da9d1e55b34c3a530088ac76` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push158.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs/STATUSRC1 in diff), blobs ≤1 MiB total 194222 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push158.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push158-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push158-pass.log`.
- Scratch `tmp/phase-push158/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push158-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH158-AUDIT.md` (this file)
- `scripts/test-push158.py`
- `logs/phase-push158-seed.log`, `logs/phase-push158-pass.log`, `logs/phase-push158-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
