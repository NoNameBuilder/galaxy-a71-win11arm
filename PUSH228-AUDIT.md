# PUSH228 — commit+push since PUSH227

## STEP0
- HEAD (expected, actual): `9a483dfe1cec786fc26dc355e25907ff7e03d99b` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH227-AUDIT.md` (4487 B, absent vs HEAD)
  - `scripts/test-push227.py` (10671 B, absent vs HEAD)
  - `STATUS134-AUDIT.md` (47933 B, absent vs HEAD)
  - `scripts/test-status134.py` (17810 B, absent vs HEAD)
  - `RELEASE128-AUDIT.md` (29160 B, absent vs HEAD)
  - `scripts/test-release128.py` (16300 B, absent vs HEAD)
  - `HEALTH154-AUDIT.md` (17358 B, absent vs HEAD)
  - `scripts/test-health154.py` (3944 B, absent vs HEAD)
  - `ASSETS141-AUDIT.md` (49383 B, absent vs HEAD)
  - `scripts/test-assets141.py` (33480 B, absent vs HEAD)
  - `TMPIMAGE129-AUDIT.md` (21004 B, absent vs HEAD)
  - `scripts/test-tmpimage129.py` (5967 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes (poll0 2026-12-12T07:29:16+02:00 `ASSETS166`/`RELEASE145` present, `STATUS137`/`TMPIMAGE174`/`PHONEREADY29`/`HANGSYNTH126` absent; poll1 2026-12-12T07:29:28+02:00 `PHONEREADY29` appeared 10320+9296 B; poll2 2026-12-12T07:29:40+02:00 `STATUS137` audit appeared 49633 B; poll4 2026-12-12T07:30:04+02:00 `STATUS137` 49652+15252 B, `TMPIMAGE174` 21589+5302 B appeared, `HANGSYNTH126` still absent), so freeze poll4 2026-12-12T07:30:04+02:00 governs (all 12 candidate sizes/hashes unchanged across all polls poll0-poll4, 257497 B total). Actual list governs. No ambiguity.
- Total committed blobs 257497 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll4 2026-12-12T07:30:04+02:00), not staged: `STATUS137-AUDIT.md` (49652 B), `scripts/test-status137.py` (15252 B), `RELEASE145-AUDIT.md` (26897 B), `scripts/test-release145.py` (14700 B), `ASSETS166-AUDIT.md` (19013 B), `scripts/test-assets166.py` (6239 B), `TMPIMAGE174-AUDIT.md` (21589 B), `scripts/test-tmpimage174.py` (5302 B), `PHONEREADY29-AUDIT.md` (10320 B), `scripts/test-phoneready29.py` (9296 B) (10 files). Present lane tokens tree-scoped (`STATUS137`, `RELEASE145`, `ASSETS166`, `TMPIMAGE174`, `PHONEREADY29`). `HANGSYNTH126` lane absent at freeze (diff-scoped only). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 257497 B).
- Commit: `67187280a58b5349dda8b4e67b6e7c73b024ab10`
  - Subject: `work: push227 record, status134, release128, health154, assets141, tmpimage129`
  - Parent: `9a483dfe1cec786fc26dc355e25907ff7e03d99b`
  - Diff: exactly 12 files, 257497 B, 2872 insertions, 0 deletions.
- Push: no-force, `9a483df..6718728 main`. `git ls-remote origin HEAD` == `67187280a58b5349dda8b4e67b6e7c73b024ab10` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push228.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 257497 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push228.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push228-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push228-run1.log`.
- Scratch `tmp/phase-push228/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push228-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH228-AUDIT.md` (this file)
- `scripts/test-push228.py`
- `logs/phase-push228-step0.log`, `logs/phase-push228-seed.log`, `logs/phase-push228-run1.log`, `logs/phase-push228-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
