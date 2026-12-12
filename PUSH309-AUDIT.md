# PUSH309 — commit+push since PUSH308

## STEP0
- HEAD (expected, actual): `7fe8a5e2a3f1c98255cf861d20526f6ed666fa51` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH308-AUDIT.md` (4563 B, absent vs HEAD)
  - `scripts/test-push308.py` (10631 B, absent vs HEAD)
  - `STATUS210-AUDIT.md` (67439 B, absent vs HEAD)
  - `scripts/test-status210.py` (21889 B, absent vs HEAD)
  - `RELEASE209-AUDIT.md` (30647 B, absent vs HEAD)
  - `scripts/test-release209.py` (15190 B, absent vs HEAD)
  - `HEALTH235-AUDIT.md` (14180 B, absent vs HEAD)
  - `scripts/test-health235.py` (4473 B, absent vs HEAD)
  - `ASSETS222-AUDIT.md` (31795 B, absent vs HEAD)
  - `scripts/test-assets222.py` (16495 B, absent vs HEAD)
  - `TMPIMAGE210-AUDIT.md` (20199 B, absent vs HEAD)
  - `scripts/test-tmpimage210.py` (3976 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen: initial derive 10 files 152149 B (STATUS210 pair absent); polls0-5 (5x12s) `STATUS210-AUDIT.md` 67439 B present polls0-5 (script absent polls0-1, total 219588 B polls0-1); `scripts/test-status210.py` 21889 B appeared poll2, total 241477 B polls2-5 all 12 size+sha256 unchanged (`logs/phase-push309-probe-poll.log`). Polled 5x12s stability re-derive; re-derived total governs. Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 241477 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at final STEP0 freeze poll5, not staged: `RELEASE254-AUDIT.md`, `scripts/test-release254.py`, `acpi/HANGSYNTH197-AUDIT.md`, `scripts/test-hangsynth197.py`, `ASSETS277-AUDIT.md`, `scripts/test-assets277.py`, `TMPIMAGE292-AUDIT.md`, `scripts/test-tmpimage292.py`, `PITGATE50-AUDIT.md`, `scripts/test-pitgate50.py` (10 lane files; 5 lanes present at freeze poll5). Present lane tokens tree-scoped (`RELEASE254`, `HANGSYNTH197`, `ASSETS277`, `TMPIMAGE292`, `PITGATE50`). `STATUS210` is a whitelist candidate present at final freeze in PUSH309, not an excluded lane. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (set verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 241477 B; `logs/phase-push309-stagecheck.log`).
- Commit: `5a3fd42a9b6881da75b1e794daf1f53ade8be223`
  - Subject: `work: push308 record, status210, release209, health235, assets222, tmpimage210`
  - Parent: `7fe8a5e2a3f1c98255cf861d20526f6ed666fa51`
  - Diff: exactly 12 files, 241477 B, 2331 insertions.
- Push: no-force, `7fe8a5e..5a3fd42 main -> main`. `git ls-remote origin HEAD` == `5a3fd42a9b6881da75b1e794daf1f53ade8be223` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push309.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 241477 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push309.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push309-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push309-harness.log`.
- Scratch `tmp/phase-push309/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push309-cleanup.log`, `logs/phase-push309-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH309-AUDIT.md` (this file)
- `scripts/test-push309.py`
- `logs/phase-push309-probe-poll.log`, `logs/phase-push309-stagecheck.log`, `logs/phase-push309-commit.log`, `logs/phase-push309-push.log`, `logs/phase-push309-seed.log`, `logs/phase-push309-harness.log`, `logs/phase-push309-cleanup.log`, `logs/phase-push309-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
