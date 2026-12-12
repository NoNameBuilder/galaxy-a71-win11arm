# PUSH317 — commit+push since PUSH316

## STEP0
- HEAD (expected, actual): `7dade916729b866e0e002ee50d21e131d666a44c` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH316-AUDIT.md` (4577 B, absent vs HEAD)
  - `scripts/test-push316.py` (10366 B, absent vs HEAD)
  - `STATUS218-AUDIT.md` (58653 B, absent vs HEAD)
  - `scripts/test-status218.py` (18229 B, absent vs HEAD)
  - `RELEASE217-AUDIT.md` (29829 B, absent vs HEAD)
  - `scripts/test-release217.py` (14820 B, absent vs HEAD)
  - `HEALTH243-AUDIT.md` (15837 B, absent vs HEAD)
  - `scripts/test-health243.py` (5049 B, absent vs HEAD)
  - `ASSETS230-AUDIT.md` (34493 B, absent vs HEAD)
  - `scripts/test-assets230.py` (18220 B, absent vs HEAD)
  - `TMPIMAGE218-AUDIT.md` (21188 B, absent vs HEAD)
  - `scripts/test-tmpimage218.py` (4150 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen: `STATUS218-AUDIT.md` (58340→58653 B) and `scripts/test-status218.py` (17672→18229 B) changed during initial probe; polled 5×12s stability (`logs/phase-push317-transient-poll.log`), stable, re-derived 12/12 (disk==staged sha256 all 12 at freeze; `logs/phase-push317-stagecheck.log`). Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 235411 B < 1 MiB.

## Exclusions (re-derived STEP0 actual)
- Present on disk at re-derived STEP0, not staged: `RELEASE269-AUDIT.md`, `scripts/test-release269.py`, `acpi/HANGSYNTH205-AUDIT.md`, `ASSETS290-AUDIT.md`, `scripts/test-assets290.py`, `TMPIMAGE307-AUDIT.md`, `scripts/test-tmpimage307.py`, `STOCKSESS57-AUDIT.md`, `scripts/test-stocksess57.py` (9 lane files; 5 lanes present at re-derived STEP0; `scripts/test-hangsynth205.py` absent at re-derived STEP0, token present via audit). Present lane tokens tree-scoped (`RELEASE269`, `HANGSYNTH205`, `ASSETS290`, `TMPIMAGE307`, `STOCKSESS57`). `STATUS218` is a whitelist candidate present at STEP0 in PUSH317, not an excluded lane. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (set verified before commit; staged blob sizes+sha256 == disk, no excluded, <1 MiB, 235411 B; `logs/phase-push317-stagecheck.log`).
- Commit: `24345ae1435fedf1264af37af4244d9eeec4c22a`
  - Subject: `work: push316 record, status218, release217, health243, assets230, tmpimage218`
  - Parent: `7dade916729b866e0e002ee50d21e131d666a44c`
  - Diff: exactly 12 files, 235411 B, 2281 insertions.
- Push: no-force, `7dade91..24345ae main -> main`. `git ls-remote origin HEAD` == `24345ae1435fedf1264af37af4244d9eeec4c22a` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push317.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 235411 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push317.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push317-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push317-harness.log`.
- Scratch `tmp/phase-push317/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push317-cleanup.log`, `logs/phase-push317-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH317-AUDIT.md` (this file)
- `scripts/test-push317.py`
- `logs/phase-push317-probe.log`, `logs/phase-push317-probe2.log`, `logs/phase-push317-transient-poll.log`, `logs/phase-push317-stagecheck.log`, `logs/phase-push317-commit.log`, `logs/phase-push317-push.log`, `logs/phase-push317-seed.log`, `logs/phase-push317-harness.log`, `logs/phase-push317-cleanup.log`, `logs/phase-push317-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
