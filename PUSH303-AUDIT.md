# PUSH303 — commit+push since PUSH302

## STEP0
- HEAD (expected, actual): `954e2cfba64019f82c70ec0ead31e60fdf25ffc0` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH302-AUDIT.md` (4901 B, absent vs HEAD)
  - `scripts/test-push302.py` (10844 B, absent vs HEAD)
  - `STATUS204-AUDIT.md` (54330 B, absent vs HEAD)
  - `scripts/test-status204.py` (16687 B, absent vs HEAD)
  - `RELEASE203-AUDIT.md` (34131 B, absent vs HEAD)
  - `scripts/test-release203.py` (15979 B, absent vs HEAD)
  - `HEALTH229-AUDIT.md` (21281 B, absent vs HEAD)
  - `scripts/test-health229.py` (4443 B, absent vs HEAD)
  - `ASSETS216-AUDIT.md` (31883 B, absent vs HEAD)
  - `scripts/test-assets216.py` (15196 B, absent vs HEAD)
  - `TMPIMAGE204-AUDIT.md` (24207 B, absent vs HEAD)
  - `scripts/test-tmpimage204.py` (5697 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen: `STATUS204-AUDIT.md` + `scripts/test-status204.py` both missing at poll 1 (whitelist 10, 168562 B); poll 2 audit appeared 54330 B, test missing (11, 222892 B); poll 3 both present 54330/16580 B (12, 239472 B); poll 4 test 16687 B new sha (12, 239579 B); poll 5 final 54330/16687 B, test sha `247dbda3d02e` (12, 239579 B); post-poll stability samples 3x12s unchanged (mtime 12:21:14/12:21:47) and stagecheck (disk==staged==probe; `logs/phase-push303-stagecheck.log`). Polled 5x12s stability re-derive; re-derived total governs. Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 239579 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 poll 1, not staged: `scripts/test-release243.py` (`RELEASE243-AUDIT.md` absent poll 1, present poll 2), `acpi/HANGSYNTH190-AUDIT.md`, `scripts/test-hangsynth190.py`, `ASSETS267-AUDIT.md`, `scripts/test-assets267.py`, `TMPIMAGE280-AUDIT.md`, `scripts/test-tmpimage280.py`, `STOCKREADY53-AUDIT.md`, `scripts/test-stockready53.py` (9 lane files; 5 lanes present at STEP0 poll 1). Present lane tokens tree-scoped (`RELEASE243`, `HANGSYNTH190`, `ASSETS267`, `TMPIMAGE280`, `STOCKREADY53`). `STATUS204` absent at STEP0 poll 1 and a whitelist candidate after re-derive in PUSH303, not an excluded lane. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (set verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 239579 B; `logs/phase-push303-stagecheck.log`).
- Commit: `c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea`
  - Subject: `work: push302 record, status204, release203, health229, assets216, tmpimage204`
  - Parent: `954e2cfba64019f82c70ec0ead31e60fdf25ffc0`
  - Diff: exactly 12 files, 239579 B, 2410 insertions.
- Push: no-force, `954e2cf..c9a00b1 main -> main`. `git ls-remote origin HEAD` == `c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push303.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 239579 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push303.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push303-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push303-harness.log`.
- Scratch `tmp/phase-push303/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push303-cleanup.log`, `logs/phase-push303-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH303-AUDIT.md` (this file)
- `scripts/test-push303.py`
- `logs/phase-push303-probe-poll.log`, `logs/phase-push303-stagecheck.log`, `logs/phase-push303-commit.log`, `logs/phase-push303-push.log`, `logs/phase-push303-seed.log`, `logs/phase-push303-harness.log`, `logs/phase-push303-cleanup.log`, `logs/phase-push303-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
