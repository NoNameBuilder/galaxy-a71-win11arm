# PUSH277 — commit+push since PUSH276

## STEP0
- HEAD (expected, actual): `a46b3071d168a57264537c157d3ee805ef354f69` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 10 files (10 absent vs HEAD):
  - `PUSH276-AUDIT.md` (4079 B, absent vs HEAD)
  - `scripts/test-push276.py` (10149 B, absent vs HEAD)
  - `RELEASE177-AUDIT.md` (30256 B, absent vs HEAD)
  - `scripts/test-release177.py` (15663 B, absent vs HEAD)
  - `HEALTH203-AUDIT.md` (20385 B, absent vs HEAD)
  - `scripts/test-health203.py` (4409 B, absent vs HEAD)
  - `ASSETS190-AUDIT.md` (19786 B, absent vs HEAD)
  - `scripts/test-assets190.py` (6685 B, absent vs HEAD)
  - `TMPIMAGE178-AUDIT.md` (22436 B, absent vs HEAD)
  - `scripts/test-tmpimage178.py` (5881 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 10 derived. STATUS181 pair absent at STEP0. Transient probe seen in excluded lanes: polled 5×12s, candidates stable all polls, excluded lanes changed polls 0-2 then stable polls 3-4; re-derived final list governs (`logs/phase-push277-probe.log`). Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 139729 B < 1 MiB.

## Exclusions (STEP0 final actual)
- Present on disk at STEP0 final, not staged: `acpi/HANGSYNTH164-AUDIT.md`, `scripts/test-hangsynth164.py`, `ASSETS228-AUDIT.md`, `scripts/test-assets228.py`, `TMPIMAGE240-AUDIT.md`, `scripts/test-tmpimage240.py`, `STOCKSESS43-AUDIT.md`, `scripts/test-stocksess43.py` (8 lane files; 4 lanes present at STEP0 final; STATUS181, STATUS182, RELEASE203 absent at STEP0 final). Present lane tokens tree-scoped (`HANGSYNTH164`, `ASSETS228`, `TMPIMAGE240`, `STOCKSESS43`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <10 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 139729 B — `logs/phase-push277-stagecheck.log`).
- Commit: `812d238c0b2a8b1291003bcd96236df9684fac51`
  - Subject: `work: push276 record, status181, release177, health203, assets190, tmpimage178`
  - Parent: `a46b3071d168a57264537c157d3ee805ef354f69`
  - Diff: exactly 10 files, 139729 B, 1804 insertions.
- Push: no-force, `a46b307..812d238 main -> main`. `git ls-remote origin HEAD` == `812d238c0b2a8b1291003bcd96236df9684fac51` == HEAD — `logs/phase-push277-push.log`.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push277.py` (stdlib only): whitelist in commit/HEAD tree 10/10, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 139729 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push277.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push277-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push277-run1.log`.
- Scratch `tmp/phase-push277/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push277-cleanup.log`, `logs/phase-push277-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH277-AUDIT.md` (this file)
- `scripts/test-push277.py`
- `logs/phase-push277-probe.log`, `logs/phase-push277-stagecheck.log`, `logs/phase-push277-push.log`, `logs/phase-push277-seed.log`, `logs/phase-push277-run1.log`, `logs/phase-push277-cleanup.log`, `logs/phase-push277-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
