# PUSH241 — commit+push since PUSH240

## STEP0
- HEAD (expected, actual): `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH240-AUDIT.md` (4216 B, absent vs HEAD)
  - `scripts/test-push240.py` (10599 B, absent vs HEAD)
  - `STATUS147-AUDIT.md` (56031 B, absent vs HEAD)
  - `scripts/test-status147.py` (17705 B, absent vs HEAD)
  - `RELEASE141-AUDIT.md` (27254 B, absent vs HEAD)
  - `scripts/test-release141.py` (14973 B, absent vs HEAD)
  - `HEALTH167-AUDIT.md` (19111 B, absent vs HEAD)
  - `scripts/test-health167.py` (4107 B, absent vs HEAD)
  - `ASSETS154-AUDIT.md` (50935 B, absent vs HEAD)
  - `scripts/test-assets154.py` (40894 B, absent vs HEAD)
  - `TMPIMAGE142-AUDIT.md` (21643 B, absent vs HEAD)
  - `scripts/test-tmpimage142.py` (5828 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen (pre-poll initial probe `acpi/HANGSYNTH136-AUDIT.md`+`scripts/test-hangsynth136.py`, `ASSETS185-AUDIT.md`+`scripts/test-assets185.py`, `STATUS148-AUDIT.md`+`scripts/test-status148.py` absent, moments later present; formal polls poll0–poll4 ×12s, ≤5 authorized, used all 5: candidates identical poll0–poll4, poll0 excluded with `ASSETS185`/`STATUS148` absent and `HANGSYNTH136` present, poll1 +`ASSETS185-AUDIT.md` (`scripts/test-assets185.py` absent), poll2 +`STATUS148-AUDIT.md` (`scripts/test-status148.py` absent), poll3 +`scripts/test-status148.py`, poll4 +`scripts/test-assets185.py`), so freeze poll4 governs (all 12 candidate sizes/hashes identical poll0–poll4, 273296 B total). Actual list governs. No ambiguity.
- Total committed blobs 273296 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll4), not staged: `STATUS148-AUDIT.md`, `scripts/test-status148.py`, `RELEASE160-AUDIT.md`, `scripts/test-release160.py`, `acpi/HANGSYNTH136-AUDIT.md`, `scripts/test-hangsynth136.py`, `ASSETS185-AUDIT.md`, `scripts/test-assets185.py`, `TMPIMAGE191-AUDIT.md`, `scripts/test-tmpimage191.py`, `STOCKREADY35-AUDIT.md`, `scripts/test-stockready35.py` (12 files). Present lane tokens tree-scoped (`STATUS148`, `RELEASE160`, `HANGSYNTH136`, `ASSETS185`, `TMPIMAGE191`, `STOCKREADY35`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 273296 B).
- Commit: `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`
  - Subject: `work: push240 record, status147, release141, health167, assets154, tmpimage142`
  - Parent: `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca`
  - Diff: exactly 12 files, 273296 B, 2900 insertions, 0 deletions.
- Push: no-force, `d9d4d04..1697f04 main`. `git ls-remote origin HEAD` == `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push241.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 273296 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push241.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push241-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push241-run1.log`.
- Scratch `tmp/phase-push241/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push241-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH241-AUDIT.md` (this file)
- `scripts/test-push241.py`
- `logs/phase-push241-probe.log`, `logs/phase-push241-seed.log`, `logs/phase-push241-run1.log`, `logs/phase-push241-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
