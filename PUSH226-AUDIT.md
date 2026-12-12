# PUSH226 — commit+push since PUSH225

## STEP0
- HEAD (expected, actual): `74dc6b17baab25dfb168ef098eaaa00c2b8c5807` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH225-AUDIT.md` (4322 B, absent vs HEAD)
  - `scripts/test-push225.py` (10476 B, absent vs HEAD)
  - `STATUS132-AUDIT.md` (52276 B, absent vs HEAD)
  - `scripts/test-status132.py` (17324 B, absent vs HEAD)
  - `RELEASE126-AUDIT.md` (28794 B, absent vs HEAD)
  - `scripts/test-release126.py` (15458 B, absent vs HEAD)
  - `HEALTH152-AUDIT.md` (17614 B, absent vs HEAD)
  - `scripts/test-health152.py` (4044 B, absent vs HEAD)
  - `ASSETS139-AUDIT.md` (47450 B, absent vs HEAD)
  - `scripts/test-assets139.py` (32705 B, absent vs HEAD)
  - `TMPIMAGE127-AUDIT.md` (21114 B, absent vs HEAD)
  - `scripts/test-tmpimage127.py` (5788 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes (poll0 2026-12-12T07:24:07+02:00 `STATUS135` both absent, `TMPIMAGE171` both absent; poll2 2026-12-12T07:24:31+02:00 `TMPIMAGE171` audit appeared 20731 B; poll3 2026-12-12T07:24:43+02:00 `STATUS135` audit appeared 41999 B; poll4 2026-12-12T07:24:55+02:00 `STATUS135` audit 42122 B + script appeared, `TMPIMAGE171` script appeared), so freeze poll4 2026-12-12T07:24:55+02:00 governs (all 12 candidate sizes/hashes unchanged across all polls poll0-poll4, 257365 B total). Actual list governs. No ambiguity.
- Total committed blobs 257365 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll4 2026-12-12T07:24:55+02:00), not staged: `STATUS135-AUDIT.md` (42122 B), `scripts/test-status135.py` (15382 B), `RELEASE142-AUDIT.md` (27078 B), `scripts/test-release142.py` (14876 B), `acpi/HANGSYNTH123-AUDIT.md` (104981 B), `scripts/test-hangsynth123.py` (18079 B), `ASSETS163-AUDIT.md` (47104 B), `scripts/test-assets163.py` (9096 B), `TMPIMAGE171-AUDIT.md` (20731 B), `scripts/test-tmpimage171.py` (4903 B), `PITGATE26-AUDIT.md` (8526 B), `scripts/test-pitgate26.py` (7511 B) (12 files). Present lane tokens tree-scoped (`STATUS135`, `RELEASE142`, `HANGSYNTH123`, `ASSETS163`, `TMPIMAGE171`, `PITGATE26`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 257365 B).
- Commit: `178e77456dd6293acb52d7cb56d6aca2bd24464a`
  - Subject: `work: push225 record, status132, release126, health152, assets139, tmpimage127`
  - Parent: `74dc6b17baab25dfb168ef098eaaa00c2b8c5807`
  - Diff: exactly 12 files, 257365 B, 2871 insertions, 0 deletions.
- Push: no-force, `74dc6b1..178e774 main`. `git ls-remote origin HEAD` == `178e77456dd6293acb52d7cb56d6aca2bd24464a` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push226.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 257365 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push226.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push226-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push226-run1.log`.
- Scratch `tmp/phase-push226/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push226-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH226-AUDIT.md` (this file)
- `scripts/test-push226.py`
- `logs/phase-push226-step0.log`, `logs/phase-push226-seed.log`, `logs/phase-push226-run1.log`, `logs/phase-push226-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
