# PUSH318 — commit+push since PUSH317

## STEP0
- HEAD (expected, actual): `24345ae1435fedf1264af37af4244d9eeec4c22a` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH317-AUDIT.md` (4547 B, absent vs HEAD)
  - `scripts/test-push317.py` (10406 B, absent vs HEAD)
  - `STATUS219-AUDIT.md` (60487 B, absent vs HEAD)
  - `scripts/test-status219.py` (18947 B, absent vs HEAD)
  - `RELEASE218-AUDIT.md` (28733 B, absent vs HEAD)
  - `scripts/test-release218.py` (14546 B, absent vs HEAD)
  - `HEALTH244-AUDIT.md` (15860 B, absent vs HEAD)
  - `scripts/test-health244.py` (5211 B, absent vs HEAD)
  - `ASSETS231-AUDIT.md` (34723 B, absent vs HEAD)
  - `scripts/test-assets231.py` (18740 B, absent vs HEAD)
  - `TMPIMAGE219-AUDIT.md` (20929 B, absent vs HEAD)
  - `scripts/test-tmpimage219.py` (4063 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen: `STATUS219-AUDIT.md` (59861→60487 B) changed during initial probe; polled 5×12s stability (`logs/phase-push318-transient-poll.log`), candidates stable 5/5, re-derived 12/12 (disk==staged sha256 all 12 at freeze; `logs/phase-push318-stagecheck.log`). Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 237192 B < 1 MiB.

## Exclusions (re-derived STEP0 actual)
- Present on disk at re-derived STEP0, not staged: `RELEASE270-AUDIT.md`, `scripts/test-release270.py`, `acpi/HANGSYNTH206-AUDIT.md`, `scripts/test-hangsynth206.py`, `ASSETS292-AUDIT.md`, `scripts/test-assets292.py`, `TMPIMAGE308-AUDIT.md`, `scripts/test-tmpimage308.py`, `DEVSESS56-AUDIT.md`, `scripts/test-devsess56.py` (10 lane files; 5 lanes present at re-derived STEP0). Present lane tokens tree-scoped (`RELEASE270`, `HANGSYNTH206`, `ASSETS292`, `TMPIMAGE308`, `DEVSESS56`). `STATUS219` is a whitelist candidate present at STEP0 in PUSH318, not an excluded lane. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (set verified before commit; staged blob sizes+sha256 == disk, no excluded, <1 MiB, 237192 B; `logs/phase-push318-stagecheck.log`).
- Commit: `897e79cd00d160359fec77611728cadb8a8714a5`
  - Subject: `work: push317 record, status219, release218, health244, assets231, tmpimage219`
  - Parent: `24345ae1435fedf1264af37af4244d9eeec4c22a`
  - Diff: exactly 12 files, 237192 B, 2285 insertions.
- Push: no-force, `24345ae..897e79c main -> main`. `git ls-remote origin HEAD` == `897e79cd00d160359fec77611728cadb8a8714a5` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push318.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 237192 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push318.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push318-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push318-harness.log`.
- Scratch `tmp/phase-push318/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push318-cleanup.log`, `logs/phase-push318-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH318-AUDIT.md` (this file)
- `scripts/test-push318.py`
- `logs/phase-push318-transient-poll.log`, `logs/phase-push318-stagecheck.log`, `logs/phase-push318-commit.log`, `logs/phase-push318-push.log`, `logs/phase-push318-seed.log`, `logs/phase-push318-harness.log`, `logs/phase-push318-cleanup.log`, `logs/phase-push318-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
