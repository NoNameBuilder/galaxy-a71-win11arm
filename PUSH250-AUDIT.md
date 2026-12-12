# PUSH250 — commit+push since PUSH249

## STEP0
- HEAD (expected, actual): `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH249-AUDIT.md` (4426 B, absent vs HEAD)
  - `scripts/test-push249.py` (10784 B, absent vs HEAD)
  - `STATUS156-AUDIT.md` (60234 B, absent vs HEAD)
  - `scripts/test-status156.py` (17274 B, absent vs HEAD)
  - `RELEASE150-AUDIT.md` (27663 B, absent vs HEAD)
  - `scripts/test-release150.py` (14925 B, absent vs HEAD)
  - `HEALTH176-AUDIT.md` (23084 B, absent vs HEAD)
  - `scripts/test-health176.py` (5017 B, absent vs HEAD)
  - `ASSETS163-AUDIT.md` (47104 B, absent vs HEAD)
  - `scripts/test-assets163.py` (9096 B, absent vs HEAD)
  - `TMPIMAGE151-AUDIT.md` (20910 B, absent vs HEAD)
  - `scripts/test-tmpimage151.py` (5604 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen (formal polls poll0–poll4 ×12s, ≤5 authorized, used 5: candidates identical poll0–poll4, 246121 B total; excluded lanes grew — poll0: 6 files (`ASSERTSCAN`×3, `RELEASE173` pair, `STATUS157-AUDIT.md`); poll1 +`DEVSESS35` pair, `TMPIMAGE203` pair, `scripts/test-status157.py` (11 files); poll2 +`ASSETS197-AUDIT.md`, `STATUS157-AUDIT.md` 50726→50966 B (12 files); poll3 identical (12 files); poll4 +`acpi/HANGSYNTH144-AUDIT.md`, `scripts/test-assets197.py`, `scripts/test-release173.py` 16286→16166 B (14 files)), so freeze poll4 (last authorized poll) governs. Actual list governs. No ambiguity.
- Total committed blobs 246121 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll4), not staged: `STATUS157-AUDIT.md`, `scripts/test-status157.py`, `RELEASE173-AUDIT.md`, `scripts/test-release173.py`, `acpi/HANGSYNTH144-AUDIT.md`, `ASSETS197-AUDIT.md`, `scripts/test-assets197.py`, `TMPIMAGE203-AUDIT.md`, `scripts/test-tmpimage203.py`, `DEVSESS35-AUDIT.md`, `scripts/test-devsess35.py` (11 lane files). Present lane tokens tree-scoped (`STATUS157`, `RELEASE173`, `HANGSYNTH144`, `ASSETS197`, `TMPIMAGE203`, `DEVSESS35`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == freeze poll4; no excluded, <1 MiB, 246121 B).
- Commit: `9e44f179874847c369589714d11e4745a37d5726`
  - Subject: `work: push249 record, status156, release150, health176, assets163, tmpimage151`
  - Parent: `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b`
  - Diff: exactly 12 files, 246121 B, 2874 insertions, 0 deletions.
- Push: no-force, `159c2d4..9e44f17 HEAD -> main`. `git ls-remote origin HEAD` == `9e44f179874847c369589714d11e4745a37d5726` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push250.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 246121 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push250.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push250-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push250-run1.log`.
- Scratch `tmp/phase-push250/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push250-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH250-AUDIT.md` (this file)
- `scripts/test-push250.py`
- `logs/phase-push250-probe.log`, `logs/phase-push250-stagecheck.log`, `logs/phase-push250-seed.log`, `logs/phase-push250-run1.log`, `logs/phase-push250-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
