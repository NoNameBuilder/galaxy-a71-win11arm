# PUSH249 — commit+push since PUSH248

## STEP0
- HEAD (expected, actual): `36925baae5644921d928475fb7de253ab37776fd` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH248-AUDIT.md` (4507 B, absent vs HEAD)
  - `scripts/test-push248.py` (10575 B, absent vs HEAD)
  - `STATUS155-AUDIT.md` (53863 B, absent vs HEAD)
  - `scripts/test-status155.py` (16232 B, absent vs HEAD)
  - `RELEASE149-AUDIT.md` (28038 B, absent vs HEAD)
  - `scripts/test-release149.py` (14932 B, absent vs HEAD)
  - `HEALTH175-AUDIT.md` (22020 B, absent vs HEAD)
  - `scripts/test-health175.py` (4638 B, absent vs HEAD)
  - `ASSETS162-AUDIT.md` (44835 B, absent vs HEAD)
  - `scripts/test-assets162.py` (6120 B, absent vs HEAD)
  - `TMPIMAGE150-AUDIT.md` (20683 B, absent vs HEAD)
  - `scripts/test-tmpimage150.py` (5351 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen (formal polls poll0–poll4 ×12s, ≤5 authorized, used 5: candidates identical poll0–poll4, 231794 B total; excluded lanes grew — poll0: 5 files (`ASSETS195` pair, `STATUS156-AUDIT.md`, `STOCKSESS35-AUDIT.md`, `acpi/HANGSYNTH143-AUDIT.md`); poll1 +`scripts/test-hangsynth143.py`, `scripts/test-stocksess35.py` (7 files); poll2 +`scripts/test-status156.py`, `acpi/HANGSYNTH143-AUDIT.md` 57245→59084 B (8 files); poll3 +`RELEASE172-AUDIT.md`, `TMPIMAGE202-AUDIT.md` (10 files); poll4 +`scripts/test-tmpimage202.py` (11 files)), so freeze poll4 (last authorized poll) governs. Actual list governs. No ambiguity.
- Total committed blobs 231794 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll4), not staged: `STATUS156-AUDIT.md`, `scripts/test-status156.py`, `RELEASE172-AUDIT.md`, `acpi/HANGSYNTH143-AUDIT.md`, `scripts/test-hangsynth143.py`, `ASSETS195-AUDIT.md`, `scripts/test-assets195.py`, `TMPIMAGE202-AUDIT.md`, `scripts/test-tmpimage202.py`, `STOCKSESS35-AUDIT.md`, `scripts/test-stocksess35.py` (11 files). Present lane tokens tree-scoped (`STATUS156`, `RELEASE172`, `HANGSYNTH143`, `ASSETS195`, `TMPIMAGE202`, `STOCKSESS35`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == freeze poll4; no excluded, <1 MiB, 231794 B).
- Commit: `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b`
  - Subject: `work: push248 record, status155, release149, health175, assets162, tmpimage150`
  - Parent: `36925baae5644921d928475fb7de253ab37776fd`
  - Diff: exactly 12 files, 231794 B, 2832 insertions, 0 deletions.
- Push: no-force, `36925ba..159c2d4 HEAD -> main`. `git ls-remote origin HEAD` == `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push249.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 231794 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push249.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push249-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push249-run1.log`.
- Scratch `tmp/phase-push249/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push249-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH249-AUDIT.md` (this file)
- `scripts/test-push249.py`
- `logs/phase-push249-probe.log`, `logs/phase-push249-stagecheck.log`, `logs/phase-push249-seed.log`, `logs/phase-push249-run1.log`, `logs/phase-push249-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
