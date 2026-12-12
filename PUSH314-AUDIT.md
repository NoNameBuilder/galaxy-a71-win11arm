# PUSH314 — commit+push since PUSH313

## STEP0
- HEAD (expected, actual): `2dd786ee093cd00cbae83662243f9d1343ab0442` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH313-AUDIT.md` (4768 B, absent vs HEAD)
  - `scripts/test-push313.py` (10769 B, absent vs HEAD)
  - `STATUS215-AUDIT.md` (58089 B, absent vs HEAD)
  - `scripts/test-status215.py` (17963 B, absent vs HEAD)
  - `RELEASE214-AUDIT.md` (29411 B, absent vs HEAD)
  - `scripts/test-release214.py` (14596 B, absent vs HEAD)
  - `HEALTH240-AUDIT.md` (15994 B, absent vs HEAD)
  - `scripts/test-health240.py` (5079 B, absent vs HEAD)
  - `ASSETS227-AUDIT.md` (32589 B, absent vs HEAD)
  - `scripts/test-assets227.py` (17090 B, absent vs HEAD)
  - `TMPIMAGE215-AUDIT.md` (20660 B, absent vs HEAD)
  - `scripts/test-tmpimage215.py` (4094 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen: poll0 derived 11 files 213139 B (`scripts/test-status215.py` absent); poll1 `scripts/test-status215.py` 18158 B appeared, derived 12, total 231297 B; poll2 `scripts/test-status215.py` 17963 B (changed), total 231102 B; polls2-5 identical; immediate recheck0 == poll5, recheck1 after 12s identical size+sha256 all 12, stable recheck0==recheck1 over 12s. Polled 5x12s stability re-derive plus immediate recheck; re-derived total governs. Actual list governs; no ambiguity at freeze/stagecheck (`logs/phase-push314-probe-poll.log`).
- Total committed blobs 231102 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at final STEP0 freeze recheck1, not staged: `RELEASE262-AUDIT.md`, `scripts/test-release262.py`, `ASSETS286-AUDIT.md`, `scripts/test-assets286.py`, `TMPIMAGE301-AUDIT.md`, `scripts/test-tmpimage301.py`, `STOCKREADY57-AUDIT.md`, `scripts/test-stockready57.py` (8 lane files; 4 lanes present at freeze recheck1 — `HANGSYNTH202` absent at freeze, both audit paths and script). Present lane tokens tree-scoped (`RELEASE262`, `ASSETS286`, `TMPIMAGE301`, `STOCKREADY57`). `STATUS215` is a whitelist candidate present at final recheck in PUSH314, not an excluded lane. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (set verified before commit; staged blob sizes == recheck1, disk==staged, no excluded, <1 MiB, 231102 B; `logs/phase-push314-stagecheck.log`).
- Commit: `451ba728982b6820e2fc14e4eb093ed23d8ac89c`
  - Subject: `work: push313 record, status215, release214, health240, assets227, tmpimage215`
  - Parent: `2dd786ee093cd00cbae83662243f9d1343ab0442`
  - Diff: exactly 12 files, 231102 B, 2295 insertions.
- Push: no-force, `2dd786e..451ba72 main -> main`. `git ls-remote origin HEAD` == `451ba728982b6820e2fc14e4eb093ed23d8ac89c` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push314.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 231102 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push314.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push314-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push314-harness.log`.
- Scratch `tmp/phase-push314/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push314-cleanup.log`, `logs/phase-push314-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH314-AUDIT.md` (this file)
- `scripts/test-push314.py`
- `logs/phase-push314-probe-poll.log`, `logs/phase-push314-stagecheck.log`, `logs/phase-push314-commit.log`, `logs/phase-push314-push.log`, `logs/phase-push314-seed.log`, `logs/phase-push314-harness.log`, `logs/phase-push314-cleanup.log`, `logs/phase-push314-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
