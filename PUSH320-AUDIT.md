# PUSH320 — commit+push since PUSH319

## STEP0
- HEAD (expected, actual): `48c32e66559a0783056b7e75e84bec406b473792` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (10 absent vs HEAD, 2 modified vs HEAD):
  - `PUSH319-AUDIT.md` (4566 B, absent vs HEAD)
  - `scripts/test-push319.py` (10631 B, absent vs HEAD)
  - `STATUS219-AUDIT.md` (60391 B, modified vs HEAD)
  - `scripts/test-status219.py` (18577 B, modified vs HEAD)
  - `RELEASE220-AUDIT.md` (29348 B, absent vs HEAD)
  - `scripts/test-release220.py` (14823 B, absent vs HEAD)
  - `HEALTH246-AUDIT.md` (16970 B, absent vs HEAD)
  - `scripts/test-health246.py` (5674 B, absent vs HEAD)
  - `ASSETS233-AUDIT.md` (36118 B, absent vs HEAD)
  - `scripts/test-assets233.py` (19457 B, absent vs HEAD)
  - `TMPIMAGE221-AUDIT.md` (20505 B, absent vs HEAD)
  - `scripts/test-tmpimage221.py` (4059 B, absent vs HEAD)
- Candidates checked: 12 expected, 12 derived. Transient probe seen: tracked `STATUS219-AUDIT.md` changed 59499→60101→60391 B and `scripts/test-status219.py` changed 18000→18577 B during initial probes/poll probe0-1; polled 5×12s stability (`logs/phase-push320-transient-poll.log`), candidates stable probes 1-5, re-derived 12/12 (disk==staged sha256 all 12 at freeze; `logs/phase-push320-stagecheck.log`). Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 241119 B < 1 MiB.

## Exclusions (re-derived STEP0 actual)
- Present on disk at re-derived STEP0, not staged: `RELEASE273-AUDIT.md`, `scripts/test-release273.py`, `acpi/HANGSYNTH207-AUDIT.md`, `scripts/test-hangsynth207.py`, `ASSETS294-AUDIT.md`, `scripts/test-assets294.py`, `TMPIMAGE310-AUDIT.md`, `scripts/test-tmpimage310.py`, `PHONEREADY56-AUDIT.md`, `scripts/test-phoneready56.py` (10 lane files; 5 lanes present at re-derived STEP0, stable all poll probes). Present lane tokens tree-scoped (`RELEASE273`, `HANGSYNTH207`, `ASSETS294`, `TMPIMAGE310`, `PHONEREADY56`). `STATUS219` is a derived whitelist candidate (modified pair, already in parent HEAD tree), so not tree/diff-excluded. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (set verified before commit; staged blob sizes+sha256 == disk, no excluded, <1 MiB, 241119 B; `logs/phase-push320-stagecheck.log`).
- Commit: `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096`
  - Subject: `work: push319 record, status219, release220, health246, assets233, tmpimage221`
  - Parent: `48c32e66559a0783056b7e75e84bec406b473792`
  - Diff: exactly 12 files, 241119 B, 1823 insertions, 216 deletions.
- Push: no-force, `48c32e6..f48f69e main -> main`. `git ls-remote origin HEAD` == `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push320.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 241119 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push320.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push320-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push320-harness.log`.
- Scratch `tmp/phase-push320/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push320-cleanup.log`, `logs/phase-push320-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH320-AUDIT.md` (this file)
- `scripts/test-push320.py`
- `logs/phase-push320-transient-poll.log`, `logs/phase-push320-stagecheck.log`, `logs/phase-push320-commit.log`, `logs/phase-push320-push.log`, `logs/phase-push320-seed.log`, `logs/phase-push320-harness.log`, `logs/phase-push320-cleanup.log`, `logs/phase-push320-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
