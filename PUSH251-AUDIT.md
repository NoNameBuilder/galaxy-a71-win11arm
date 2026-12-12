# PUSH251 — commit+push since PUSH250

## STEP0
- HEAD (expected, actual): `9e44f179874847c369589714d11e4745a37d5726` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH250-AUDIT.md` (4415 B, absent vs HEAD)
  - `scripts/test-push250.py` (10824 B, absent vs HEAD)
  - `STATUS157-AUDIT.md` (50966 B, absent vs HEAD)
  - `scripts/test-status157.py` (15759 B, absent vs HEAD)
  - `RELEASE151-AUDIT.md` (27970 B, absent vs HEAD)
  - `scripts/test-release151.py` (15017 B, absent vs HEAD)
  - `HEALTH177-AUDIT.md` (23140 B, absent vs HEAD)
  - `scripts/test-health177.py` (4927 B, absent vs HEAD)
  - `ASSETS164-AUDIT.md` (17351 B, absent vs HEAD)
  - `scripts/test-assets164.py` (5724 B, absent vs HEAD)
  - `TMPIMAGE152-AUDIT.md` (21176 B, absent vs HEAD)
  - `scripts/test-tmpimage152.py` (5633 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen (formal polls poll0–poll4 ×12s, ≤5 authorized, used 5: candidates identical poll0–poll4, 202902 B total; excluded lanes grew — poll0: 12 files (`HANGSYNTH144` pair, `TMPIMAGE204-AUDIT.md` only, `ASSERTSCAN`×3, `HEALTH178` pair, `ASSETS165` pair, `TMPIMAGE153` pair); poll1 +`RELEASE174-AUDIT.md`, `ASSETS198-AUDIT.md`, `scripts/test-tmpimage204.py`, `PHOTOREC33` pair, `TMPIMAGE204-AUDIT.md` 24262→24207 B (17 files); poll2 +`STATUS158-AUDIT.md`, `scripts/test-release174.py`, `scripts/test-assets198.py` (20 files); poll3 identical (20 files); poll4 `scripts/test-release174.py` 16662→16611 B (20 files)), so freeze poll4 (last authorized poll) governs. Actual list governs. No ambiguity.
- Total committed blobs 202902 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll4), not staged: `STATUS158-AUDIT.md`, `RELEASE174-AUDIT.md`, `scripts/test-release174.py`, `acpi/HANGSYNTH144-AUDIT.md`, `scripts/test-hangsynth144.py`, `ASSETS198-AUDIT.md`, `scripts/test-assets198.py`, `TMPIMAGE204-AUDIT.md`, `scripts/test-tmpimage204.py`, `PHOTOREC33-AUDIT.md`, `scripts/test-photorec33.py`, `HEALTH178-AUDIT.md`, `scripts/test-health178.py`, `ASSETS165-AUDIT.md`, `scripts/test-assets165.py`, `TMPIMAGE153-AUDIT.md`, `scripts/test-tmpimage153.py` (17 lane files). Present lane tokens tree-scoped (`STATUS158`, `RELEASE174`, `HANGSYNTH144`, `ASSETS198`, `TMPIMAGE204`, `PHOTOREC33`, `HEALTH178`, `ASSETS165`, `TMPIMAGE153`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == freeze poll4; no excluded, <1 MiB, 202902 B).
- Commit: `21bbaf8a2caf9f324c745787262741a194301691`
  - Subject: `work: push250 record, status157, release151, health177, assets164, tmpimage152`
  - Parent: `9e44f179874847c369589714d11e4745a37d5726`
  - Diff: exactly 12 files, 202902 B, 2384 insertions, 0 deletions.
- Push: no-force, `9e44f17..21bbaf8 main -> main`. `git ls-remote origin HEAD` == `21bbaf8a2caf9f324c745787262741a194301691` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push251.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 202902 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push251.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push251-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push251-run1.log`.
- Scratch `tmp/phase-push251/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push251-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH251-AUDIT.md` (this file)
- `scripts/test-push251.py`
- `logs/phase-push251-probe.log`, `logs/phase-push251-stagecheck.log`, `logs/phase-push251-seed.log`, `logs/phase-push251-run1.log`, `logs/phase-push251-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
