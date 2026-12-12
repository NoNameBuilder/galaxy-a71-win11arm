# PUSH236 — commit+push since PUSH235

## STEP0
- HEAD (expected, actual): `106f87e2628c54c5cf884cc8444c5c431adb8d8d` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH235-AUDIT.md` (4574 B, absent vs HEAD)
  - `scripts/test-push235.py` (10927 B, absent vs HEAD)
  - `STATUS142-AUDIT.md` (49654 B, absent vs HEAD)
  - `scripts/test-status142.py` (15950 B, absent vs HEAD)
  - `RELEASE136-AUDIT.md` (27084 B, absent vs HEAD)
  - `scripts/test-release136.py` (14956 B, absent vs HEAD)
  - `HEALTH162-AUDIT.md` (21583 B, absent vs HEAD)
  - `scripts/test-health162.py` (5474 B, absent vs HEAD)
  - `ASSETS149-AUDIT.md` (47640 B, absent vs HEAD)
  - `scripts/test-assets149.py` (36893 B, absent vs HEAD)
  - `TMPIMAGE137-AUDIT.md` (20034 B, absent vs HEAD)
  - `scripts/test-tmpimage137.py` (4880 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes (poll0 2026-12-12T07:47:58+02:00 `DEVSESS31` pair + `STATUS143` pair + `TMPIMAGE184` pair present (6 files), `RELEASE154`/`HANGSYNTH131`/`ASSETS177` absent; poll1 2026-12-12T07:48:13+02:00 +`RELEASE154` pair, +`acpi/HANGSYNTH131-AUDIT.md`, `STATUS143-AUDIT.md` size 50964→51092 (9 files), `scripts/test-hangsynth131.py` and `ASSETS177` pair absent; poll2 2026-12-12T07:48:28+02:00 identical to poll1), so freeze poll2 2026-12-12T07:48:28+02:00 governs (polls ×12s until stable, ≤5 authorized; all 12 candidate sizes/hashes identical poll0-poll2, 259649 B total). Actual list governs. No ambiguity.
- Total committed blobs 259649 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll2 2026-12-12T07:48:28+02:00), not staged: `DEVSESS31-AUDIT.md`, `scripts/test-devsess31.py`, `RELEASE154-AUDIT.md`, `scripts/test-release154.py`, `STATUS143-AUDIT.md`, `scripts/test-status143.py`, `TMPIMAGE184-AUDIT.md`, `scripts/test-tmpimage184.py`, `acpi/HANGSYNTH131-AUDIT.md` (9 files; `scripts/test-hangsynth131.py` and `ASSETS177` pair absent at freeze). Present lane tokens tree-scoped (`STATUS143`, `RELEASE154`, `HANGSYNTH131`, `TMPIMAGE184`, `DEVSESS31`; `ASSETS177` diff-scoped only). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 259649 B).
- Commit: `9f6aa7f446d6d734eb48143b6feb99d0d99c5a52`
  - Subject: `work: push235 record, status142, release136, health162, assets149, tmpimage137`
  - Parent: `106f87e2628c54c5cf884cc8444c5c431adb8d8d`
  - Diff: exactly 12 files, 259649 B, 2830 insertions, 0 deletions.
- Push: no-force, `106f87e..9f6aa7f main`. `git ls-remote origin HEAD` == `9f6aa7f446d6d734eb48143b6feb99d0d99c5a52` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push236.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 259649 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push236.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push236-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push236-run1.log`.
- Scratch `tmp/phase-push236/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push236-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH236-AUDIT.md` (this file)
- `scripts/test-push236.py`
- `logs/phase-push236-seed.log`, `logs/phase-push236-run1.log`, `logs/phase-push236-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
