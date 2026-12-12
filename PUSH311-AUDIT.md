# PUSH311 — commit+push since PUSH310

## STEP0
- HEAD (expected, actual): `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH310-AUDIT.md` (4550 B, absent vs HEAD)
  - `scripts/test-push310.py` (10552 B, absent vs HEAD)
  - `STATUS212-AUDIT.md` (57527 B, absent vs HEAD)
  - `scripts/test-status212.py` (16891 B, absent vs HEAD)
  - `RELEASE211-AUDIT.md` (30549 B, absent vs HEAD)
  - `scripts/test-release211.py` (15423 B, absent vs HEAD)
  - `HEALTH237-AUDIT.md` (15774 B, absent vs HEAD)
  - `scripts/test-health237.py` (4619 B, absent vs HEAD)
  - `ASSETS224-AUDIT.md` (32205 B, absent vs HEAD)
  - `scripts/test-assets224.py` (17216 B, absent vs HEAD)
  - `TMPIMAGE212-AUDIT.md` (20753 B, absent vs HEAD)
  - `scripts/test-tmpimage212.py` (4055 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen: initial derive 10 files 155696 B (STATUS212 pair absent poll0); polls0-5 (5x12s) `STATUS212-AUDIT.md` 57323 B present polls1-2 (script absent polls0-3, total 213019 B polls1-2); audit 57527 B polls3-5, total 213223 B poll3; `scripts/test-status212.py` 16998 B appeared poll4, total 230221 B poll4, then 16891 B poll5, total 230114 B poll5 (`logs/phase-push311-probe-poll.log`). Immediate post-poll recheck and stagecheck matched poll5 size+sha256 for all 12. Polled 5x12s stability re-derive; re-derived total governs. Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 230114 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at final STEP0 freeze poll5, not staged: `RELEASE257-AUDIT.md`, `scripts/test-release257.py`, `acpi/HANGSYNTH198-AUDIT.md`, `scripts/test-hangsynth198.py`, `ASSETS280-AUDIT.md`, `scripts/test-assets280.py`, `TMPIMAGE295-AUDIT.md`, `scripts/test-tmpimage295.py`, `STOCKREADY56-AUDIT.md`, `scripts/test-stockready56.py` (10 lane files; 5 lanes present at freeze poll5). Present lane tokens tree-scoped (`RELEASE257`, `HANGSYNTH198`, `ASSETS280`, `TMPIMAGE295`, `STOCKREADY56`). `STATUS212` is a whitelist candidate present at final freeze in PUSH311, not an excluded lane. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (set verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 230114 B; `logs/phase-push311-stagecheck.log`).
- Commit: `51b5981fc18f32f29436e2dc46e14815040d69a4`
  - Subject: `work: push310 record, status212, release211, health237, assets224, tmpimage212`
  - Parent: `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f`
  - Diff: exactly 12 files, 230114 B, 2287 insertions.
- Push: no-force, `e3a889c..51b5981 main -> main`. `git ls-remote origin HEAD` == `51b5981fc18f32f29436e2dc46e14815040d69a4` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push311.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 230114 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push311.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push311-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push311-harness.log`.
- Scratch `tmp/phase-push311/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push311-cleanup.log`, `logs/phase-push311-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH311-AUDIT.md` (this file)
- `scripts/test-push311.py`
- `logs/phase-push311-probe-poll.log`, `logs/phase-push311-stagecheck.log`, `logs/phase-push311-commit.log`, `logs/phase-push311-push.log`, `logs/phase-push311-seed.log`, `logs/phase-push311-harness.log`, `logs/phase-push311-cleanup.log`, `logs/phase-push311-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
