# PUSH272 — commit+push since PUSH271

## STEP0
- HEAD (expected, actual): `046a34b9228f93cce79e75a876f78657bfd7aa2c` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH271-AUDIT.md` (4310 B, absent vs HEAD)
  - `scripts/test-push271.py` (10439 B, absent vs HEAD)
  - `STATUS176-AUDIT.md` (49823 B, absent vs HEAD)
  - `scripts/test-status176.py` (16528 B, absent vs HEAD)
  - `RELEASE172-AUDIT.md` (30876 B, absent vs HEAD)
  - `scripts/test-release172.py` (16161 B, absent vs HEAD)
  - `HEALTH198-AUDIT.md` (21477 B, absent vs HEAD)
  - `scripts/test-health198.py` (4622 B, absent vs HEAD)
  - `ASSETS185-AUDIT.md` (23099 B, absent vs HEAD)
  - `scripts/test-assets185.py` (7852 B, absent vs HEAD)
  - `TMPIMAGE173-AUDIT.md` (21467 B, absent vs HEAD)
  - `scripts/test-tmpimage173.py` (5307 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen (polls1-5, 12s each: derived12 hashes/sizes stable, total 211961 B; excluded lanes appeared progressively — poll1 `PHOTOREC38-AUDIT.md`, poll2 `scripts/test-photorec38.py`, poll4 `STATUS177-AUDIT.md` and `RELEASE197-AUDIT.md`, poll5 `scripts/test-release197.py` and `ASSETS220` pair; by stagecheck also `scripts/test-status177.py` present). Re-derive polls1-5: derived 12 stable. Actual list governs; no ambiguity at freeze/stagecheck — `logs/phase-push272-probe.log`.
- Total committed blobs 211961 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 stagecheck freeze, not staged: `STATUS177-AUDIT.md`, `scripts/test-status177.py`, `RELEASE197-AUDIT.md`, `scripts/test-release197.py`, `acpi/HANGSYNTH160-AUDIT.md`, `scripts/test-hangsynth160.py`, `ASSETS220-AUDIT.md`, `scripts/test-assets220.py`, `TMPIMAGE232-AUDIT.md`, `scripts/test-tmpimage232.py`, `PHOTOREC38-AUDIT.md`, `scripts/test-photorec38.py` (12 lane files; 6 lanes present at stagecheck). Present lane tokens tree-scoped (`STATUS177`, `RELEASE197`, `HANGSYNTH160`, `ASSETS220`, `TMPIMAGE232`, `PHOTOREC38`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == freeze/stagecheck, disk==staged, no excluded, <1 MiB, 211961 B — `logs/phase-push272-stagecheck.log`).
- Commit: `665422da681519d4ce2d3dd39496efdf21e08213`
  - Subject: `work: push271 record, status176, release172, health198, assets185, tmpimage173`
  - Parent: `046a34b9228f93cce79e75a876f78657bfd7aa2c`
  - Diff: exactly 12 files, 211961 B, 2428 insertions.
- Push: no-force, `046a34b..665422d main -> main`. `git ls-remote origin HEAD` == `665422da681519d4ce2d3dd39496efdf21e08213` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push272.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 211961 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push272.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push272-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push272-run1.log`.
- Scratch `tmp/phase-push272/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push272-cleanup.log`, `logs/phase-push272-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH272-AUDIT.md` (this file)
- `scripts/test-push272.py`
- `logs/phase-push272-probe.log`, `logs/phase-push272-stagecheck.log`, `logs/phase-push272-push.log`, `logs/phase-push272-seed.log`, `logs/phase-push272-run1.log`, `logs/phase-push272-cleanup.log`, `logs/phase-push272-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
