# PUSH278 — commit+push since PUSH277

## STEP0
- HEAD (expected, actual): `812d238c0b2a8b1291003bcd96236df9684fac51` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 10 files (10 absent vs HEAD):
  - `PUSH277-AUDIT.md` (4125 B, absent vs HEAD)
  - `scripts/test-push277.py` (10338 B, absent vs HEAD)
  - `RELEASE178-AUDIT.md` (29992 B, absent vs HEAD)
  - `scripts/test-release178.py` (15545 B, absent vs HEAD)
  - `HEALTH204-AUDIT.md` (20510 B, absent vs HEAD)
  - `scripts/test-health204.py` (4322 B, absent vs HEAD)
  - `ASSETS191-AUDIT.md` (20374 B, absent vs HEAD)
  - `scripts/test-assets191.py` (7030 B, absent vs HEAD)
  - `TMPIMAGE179-AUDIT.md` (22780 B, absent vs HEAD)
  - `scripts/test-tmpimage179.py` (5403 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 10 derived. STATUS181 pair absent at STEP0. Transient probe seen in excluded lanes: polled 5×12s, candidates stable all polls, excluded lanes changed polls 0-3 then stable polls 3-4 (poll3==poll4); re-derived final list governs (`logs/phase-push278-probe.log`). Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 140419 B < 1 MiB.

## Exclusions (STEP0 final actual)
- Present on disk at STEP0 final, not staged: `RELEASE204-AUDIT.md`, `scripts/test-release204.py`, `acpi/HANGSYNTH165-AUDIT.md`, `scripts/test-hangsynth165.py`, `ASSETS230-AUDIT.md`, `scripts/test-assets230.py`, `TMPIMAGE240-AUDIT.md`, `scripts/test-tmpimage240.py`, `DEVSESS42-AUDIT.md`, `scripts/test-devsess42.py` (10 lane files; 5 lanes present at STEP0 final; STATUS181, STATUS182 absent at STEP0 final). Present lane tokens tree-scoped (`RELEASE204`, `HANGSYNTH165`, `ASSETS230`, `TMPIMAGE240`, `DEVSESS42`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <10 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 140419 B — `logs/phase-push278-stagecheck.log`).
- Commit: `8b5323cad066a27b19a7bdfde76b8de566e48cd6`
  - Subject: `work: push277 record, status181, release178, health204, assets191, tmpimage179`
  - Parent: `812d238c0b2a8b1291003bcd96236df9684fac51`
  - Diff: exactly 10 files, 140419 B, 1669 insertions.
- Push: no-force, `812d238..8b5323c main -> main`. `git ls-remote origin HEAD` == `8b5323cad066a27b19a7bdfde76b8de566e48cd6` == HEAD — `logs/phase-push278-push.log`.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push278.py` (stdlib only): whitelist in commit/HEAD tree 10/10, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 140419 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push278.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push278-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push278-run1.log`.
- Scratch `tmp/phase-push278/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push278-cleanup.log`, `logs/phase-push278-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH278-AUDIT.md` (this file)
- `scripts/test-push278.py`
- `logs/phase-push278-probe.log`, `logs/phase-push278-stagecheck.log`, `logs/phase-push278-commit.log`, `logs/phase-push278-push.log`, `logs/phase-push278-seed.log`, `logs/phase-push278-run1.log`, `logs/phase-push278-cleanup.log`, `logs/phase-push278-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
