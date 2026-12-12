# PUSH310 — commit+push since PUSH309

## STEP0
- HEAD (expected, actual): `5a3fd42a9b6881da75b1e794daf1f53ade8be223` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH309-AUDIT.md` (4517 B, absent vs HEAD)
  - `scripts/test-push309.py` (10552 B, absent vs HEAD)
  - `STATUS211-AUDIT.md` (56172 B, absent vs HEAD)
  - `scripts/test-status211.py` (16760 B, absent vs HEAD)
  - `RELEASE210-AUDIT.md` (30323 B, absent vs HEAD)
  - `scripts/test-release210.py` (15759 B, absent vs HEAD)
  - `HEALTH236-AUDIT.md` (14604 B, absent vs HEAD)
  - `scripts/test-health236.py` (4574 B, absent vs HEAD)
  - `ASSETS223-AUDIT.md` (33164 B, absent vs HEAD)
  - `scripts/test-assets223.py` (16916 B, absent vs HEAD)
  - `TMPIMAGE211-AUDIT.md` (20310 B, absent vs HEAD)
  - `scripts/test-tmpimage211.py` (3920 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen: initial derive 10 files 154639 B (STATUS211 pair absent); polls0-5 (5x12s) `STATUS211-AUDIT.md` 56172 B present polls1-5 (script absent polls0-2, total 210811 B polls1-2); `scripts/test-status211.py` 16760 B appeared poll3, total 227571 B polls3-5 all 12 size+sha256 unchanged (`logs/phase-push310-probe-poll.log`). Polled 5x12s stability re-derive; re-derived total governs. Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 227571 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at final STEP0 freeze poll5, not staged: `RELEASE255-AUDIT.md`, `scripts/test-release255.py`, `acpi/HANGSYNTH197-AUDIT.md`, `scripts/test-hangsynth197.py`, `ASSETS279-AUDIT.md`, `scripts/test-assets279.py`, `TMPIMAGE293-AUDIT.md`, `scripts/test-tmpimage293.py`, `DEVSESS53-AUDIT.md`, `scripts/test-devsess53.py` (10 lane files; 5 lanes present at freeze poll5; `ASSETS279` pair appeared poll4). Present lane tokens tree-scoped (`RELEASE255`, `HANGSYNTH197`, `ASSETS279`, `TMPIMAGE293`, `DEVSESS53`). `STATUS211` is a whitelist candidate present at final freeze in PUSH310, not an excluded lane. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (set verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 227571 B; `logs/phase-push310-stagecheck.log`).
- Commit: `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f`
  - Subject: `work: push309 record, status211, release210, health236, assets223, tmpimage211`
  - Parent: `5a3fd42a9b6881da75b1e794daf1f53ade8be223`
  - Diff: exactly 12 files, 227571 B, 2264 insertions.
- Push: no-force, `5a3fd42..e3a889c main -> main`. `git ls-remote origin HEAD` == `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push310.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 227571 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push310.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push310-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push310-harness.log`.
- Scratch `tmp/phase-push310/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push310-cleanup.log`, `logs/phase-push310-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH310-AUDIT.md` (this file)
- `scripts/test-push310.py`
- `logs/phase-push310-probe-poll.log`, `logs/phase-push310-stagecheck.log`, `logs/phase-push310-commit.log`, `logs/phase-push310-push.log`, `logs/phase-push310-seed.log`, `logs/phase-push310-harness.log`, `logs/phase-push310-cleanup.log`, `logs/phase-push310-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
