# PUSH271 — commit+push since PUSH270

## STEP0
- HEAD (expected, actual): `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH270-AUDIT.md` (4349 B, absent vs HEAD)
  - `scripts/test-push270.py` (10769 B, absent vs HEAD)
  - `STATUS175-AUDIT.md` (47358 B, absent vs HEAD)
  - `scripts/test-status175.py` (15650 B, absent vs HEAD)
  - `RELEASE171-AUDIT.md` (30682 B, absent vs HEAD)
  - `scripts/test-release171.py` (16014 B, absent vs HEAD)
  - `HEALTH197-AUDIT.md` (24210 B, absent vs HEAD)
  - `scripts/test-health197.py` (5348 B, absent vs HEAD)
  - `ASSETS184-AUDIT.md` (22174 B, absent vs HEAD)
  - `scripts/test-assets184.py` (7344 B, absent vs HEAD)
  - `TMPIMAGE172-AUDIT.md` (21644 B, absent vs HEAD)
  - `scripts/test-tmpimage172.py` (5022 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen (polls1-4 excluded lanes absent, derived12 sizes/hashes stable; poll5 `STATUS176-AUDIT.md` and `DEVSESS40-AUDIT.md` appeared; by stagecheck also `scripts/test-status176.py`, `scripts/test-devsess40.py`, `ASSETS219` pair and `TMPIMAGE231` pair present). Re-derive polls1-5 (5×12s): derived 12 stable at poll sizes, hashes stable. Actual list governs; no ambiguity at freeze/stagecheck — `logs/phase-push271-probe.log`.
- Total committed blobs 210564 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 stagecheck freeze, not staged: `STATUS176-AUDIT.md`, `scripts/test-status176.py`, `ASSETS219-AUDIT.md`, `scripts/test-assets219.py`, `TMPIMAGE231-AUDIT.md`, `scripts/test-tmpimage231.py`, `DEVSESS40-AUDIT.md`, `scripts/test-devsess40.py` (8 lane files; 4 lanes present at stagecheck; `RELEASE196` pair and `HANGSYNTH160` pair absent). Present lane tokens tree-scoped (`STATUS176`, `ASSETS219`, `TMPIMAGE231`, `DEVSESS40`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == freeze/stagecheck, disk==staged, no excluded, <1 MiB, 210564 B — `logs/phase-push271-stagecheck.log`).
- Commit: `046a34b9228f93cce79e75a876f78657bfd7aa2c`
  - Subject: `work: push270 record, status175, release171, health197, assets184, tmpimage172`
  - Parent: `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502`
  - Diff: exactly 12 files, 210564 B, 2416 insertions.
- Push: no-force, `cc7d3b7..046a34b main -> main`. `git ls-remote origin HEAD` == `046a34b9228f93cce79e75a876f78657bfd7aa2c` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push271.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 210564 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push271.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push271-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push271-run1.log`.
- Scratch `tmp/phase-push271/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push271-cleanup.log`, `logs/phase-push271-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH271-AUDIT.md` (this file)
- `scripts/test-push271.py`
- `logs/phase-push271-probe.log`, `logs/phase-push271-stagecheck.log`, `logs/phase-push271-seed.log`, `logs/phase-push271-run1.log`, `logs/phase-push271-cleanup.log`, `logs/phase-push271-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
