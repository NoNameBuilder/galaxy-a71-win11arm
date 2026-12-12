# PUSH265 — commit+push since PUSH264

## STEP0
- HEAD (expected, actual): `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH264-AUDIT.md` (4155 B, absent vs HEAD)
  - `scripts/test-push264.py` (10490 B, absent vs HEAD)
  - `STATUS171-AUDIT.md` (49790 B, absent vs HEAD)
  - `scripts/test-status171.py` (18055 B, absent vs HEAD)
  - `RELEASE165-AUDIT.md` (29475 B, absent vs HEAD)
  - `scripts/test-release165.py` (16162 B, absent vs HEAD)
  - `HEALTH191-AUDIT.md` (23798 B, absent vs HEAD)
  - `scripts/test-health191.py` (5217 B, absent vs HEAD)
  - `ASSETS178-AUDIT.md` (19340 B, absent vs HEAD)
  - `scripts/test-assets178.py` (6040 B, absent vs HEAD)
  - `TMPIMAGE166-AUDIT.md` (20854 B, absent vs HEAD)
  - `scripts/test-tmpimage166.py` (4966 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes during probe (`RELEASE191` appeared poll2, `STATUS172` audit poll3, `TMPIMAGE224` script poll5, `release191` script size changed poll4→poll5); candidates count 12 and total 208342 B stable all polls — 5×12s polls in `logs/phase-push265-probe.log`. Actual list governs. No ambiguity.
- Total committed blobs 208342 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze (poll5), not staged: `STATUS172-AUDIT.md`, `RELEASE191-AUDIT.md`, `scripts/test-release191.py`, `acpi/HANGSYNTH155-AUDIT.md`, `scripts/test-hangsynth155.py`, `ASSETS214-AUDIT.md`, `scripts/test-assets214.py`, `TMPIMAGE224-AUDIT.md`, `scripts/test-tmpimage224.py`, `STOCKREADY41-AUDIT.md`, `scripts/test-stockready41.py` (11 lane files; 6 lanes present at freeze; `STATUS172` script absent poll5). Present lane tokens tree-scoped (`STATUS172`, `RELEASE191`, `HANGSYNTH155`, `ASSETS214`, `TMPIMAGE224`, `STOCKREADY41`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == freeze; no excluded, <1 MiB, 208342 B — `logs/phase-push265-stagecheck.log`).
- Commit: `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b`
  - Subject: `work: push264 record, status171, release165, health191, assets178, tmpimage166`
  - Parent: `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`
  - Diff: exactly 12 files, 208342 B, 2407 insertions, 0 deletions.
- Push: no-force, `f84f38c..feb60d1 main -> main`. `git ls-remote origin HEAD` == `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push265.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 208342 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push265.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push265-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push265-run1.log`.
- Scratch `tmp/phase-push265/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push265-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH265-AUDIT.md` (this file)
- `scripts/test-push265.py`
- `logs/phase-push265-probe.log`, `logs/phase-push265-stagecheck.log`, `logs/phase-push265-seed.log`, `logs/phase-push265-run1.log`, `logs/phase-push265-cleanup.log`, `logs/phase-push265-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
