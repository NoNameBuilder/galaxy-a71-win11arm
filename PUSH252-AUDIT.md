# PUSH252 — commit+push since PUSH251

## STEP0
- HEAD (expected, actual): `21bbaf8a2caf9f324c745787262741a194301691` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH251-AUDIT.md` (4714 B, absent vs HEAD)
  - `scripts/test-push251.py` (10933 B, absent vs HEAD)
  - `STATUS158-AUDIT.md` (48872 B, absent vs HEAD)
  - `scripts/test-status158.py` (15455 B, absent vs HEAD)
  - `RELEASE152-AUDIT.md` (30151 B, absent vs HEAD)
  - `scripts/test-release152.py` (15385 B, absent vs HEAD)
  - `HEALTH178-AUDIT.md` (23445 B, absent vs HEAD)
  - `scripts/test-health178.py` (5073 B, absent vs HEAD)
  - `ASSETS165-AUDIT.md` (17989 B, absent vs HEAD)
  - `scripts/test-assets165.py` (5962 B, absent vs HEAD)
  - `TMPIMAGE153-AUDIT.md` (22632 B, absent vs HEAD)
  - `scripts/test-tmpimage153.py` (5899 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen (`STATUS159`/`RELEASE175` absent at initial STEP0 derivation, present by post-commit probe; `scripts/test-assets199.py` 8881→8869 B; formal polls poll0–poll2 ×12s, ≤5 authorized, used 3: candidates identical all polls and vs initial STEP0, 206510 B total), so final re-derive governs. Actual list governs. No ambiguity.
- Total committed blobs 206510 B < 1 MiB.

## Exclusions (STEP0 actual, final re-derive)
- Present on disk at final re-derive (poll0–poll2), not staged: `STATUS159-AUDIT.md`, `scripts/test-status159.py`, `RELEASE175-AUDIT.md`, `scripts/test-release175.py`, `acpi/HANGSYNTH145-AUDIT.md`, `scripts/test-hangsynth145.py`, `ASSETS199-AUDIT.md`, `scripts/test-assets199.py`, `TMPIMAGE205-AUDIT.md`, `scripts/test-tmpimage205.py`, `PHONEREADY35-AUDIT.md` (11 lane files). Present lane tokens tree-scoped (`STATUS159`, `RELEASE175`, `HANGSYNTH145`, `ASSETS199`, `TMPIMAGE205`, `PHONEREADY35`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == freeze; no excluded, <1 MiB, 206510 B).
- Commit: `8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e`
  - Subject: `work: push251 record, status158, release152, health178, assets165, tmpimage153`
  - Parent: `21bbaf8a2caf9f324c745787262741a194301691`
  - Diff: exactly 12 files, 206510 B, 2408 insertions, 0 deletions.
- Push: no-force, `21bbaf8..8cedc7c main -> main`. `git ls-remote origin HEAD` == `8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push252.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 206510 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push252.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push252-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push252-run1.log`.
- Scratch `tmp/phase-push252/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push252-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH252-AUDIT.md` (this file)
- `scripts/test-push252.py`
- `logs/phase-push252-probe.log`, `logs/phase-push252-stagecheck.log`, `logs/phase-push252-seed.log`, `logs/phase-push252-run1.log`, `logs/phase-push252-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
