# PUSH263 — commit+push since PUSH262

## STEP0
- HEAD (expected, actual): `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH262-AUDIT.md` (4137 B, absent vs HEAD)
  - `scripts/test-push262.py` (10478 B, absent vs HEAD)
  - `STATUS169-AUDIT.md` (46556 B, absent vs HEAD)
  - `scripts/test-status169.py` (16589 B, absent vs HEAD)
  - `RELEASE163-AUDIT.md` (27744 B, absent vs HEAD)
  - `scripts/test-release163.py` (15315 B, absent vs HEAD)
  - `HEALTH189-AUDIT.md` (22738 B, absent vs HEAD)
  - `scripts/test-health189.py` (5139 B, absent vs HEAD)
  - `ASSETS176-AUDIT.md` (20463 B, absent vs HEAD)
  - `scripts/test-assets176.py` (6238 B, absent vs HEAD)
  - `TMPIMAGE164-AUDIT.md` (23903 B, absent vs HEAD)
  - `scripts/test-tmpimage164.py` (7383 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes during probe (`ASSETS212` audit appeared poll3, script poll5); candidates count 12 and total 206683 B stable all polls — 5×12s polls in `logs/phase-push263-probe.log`. Actual list governs. No ambiguity.
- Total committed blobs 206683 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze (poll5), not staged: `STATUS170-AUDIT.md`, `scripts/test-status170.py`, `RELEASE189-AUDIT.md`, `scripts/test-release189.py`, `acpi/HANGSYNTH154-AUDIT.md`, `scripts/test-hangsynth154.py`, `ASSETS212-AUDIT.md`, `scripts/test-assets212.py`, `TMPIMAGE221-AUDIT.md`, `scripts/test-tmpimage221.py`, `DEVSESS38-AUDIT.md`, `scripts/test-devsess38.py` (12 lane files; 6 lanes present at freeze). Present lane tokens tree-scoped (`STATUS170`, `RELEASE189`, `HANGSYNTH154`, `ASSETS212`, `TMPIMAGE221`, `DEVSESS38`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == freeze; no excluded, <1 MiB, 206683 B — `logs/phase-push263-stagecheck.log`).
- Commit: `9e99e450a89a692f4df4c74cdd0f9071b978b7bf`
  - Subject: `work: push262 record, status169, release163, health189, assets176, tmpimage164`
  - Parent: `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1`
  - Diff: exactly 12 files, 206683 B, 2530 insertions, 0 deletions.
- Push: no-force, `c2f0b33..9e99e45 main -> main`. `git ls-remote origin HEAD` == `9e99e450a89a692f4df4c74cdd0f9071b978b7bf` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push263.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 206683 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push263.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push263-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push263-run1.log`.
- Scratch `tmp/phase-push263/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push263-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH263-AUDIT.md` (this file)
- `scripts/test-push263.py`
- `logs/phase-push263-probe.log`, `logs/phase-push263-stagecheck.log`, `logs/phase-push263-seed.log`, `logs/phase-push263-run1.log`, `logs/phase-push263-cleanup.log`, `logs/phase-push263-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
