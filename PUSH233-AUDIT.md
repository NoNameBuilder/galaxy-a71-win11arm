# PUSH233 — commit+push since PUSH232

## STEP0
- HEAD (expected, actual): `abaa5edc9a314386a75e4422dfe3fca5ed8b737c` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH232-AUDIT.md` (4274 B, absent vs HEAD)
  - `scripts/test-push232.py` (10668 B, absent vs HEAD)
  - `STATUS139-AUDIT.md` (45260 B, absent vs HEAD)
  - `scripts/test-status139.py` (14873 B, absent vs HEAD)
  - `RELEASE133-AUDIT.md` (27890 B, absent vs HEAD)
  - `scripts/test-release133.py` (15098 B, absent vs HEAD)
  - `HEALTH159-AUDIT.md` (19211 B, absent vs HEAD)
  - `scripts/test-health159.py` (4523 B, absent vs HEAD)
  - `ASSETS146-AUDIT.md` (41071 B, absent vs HEAD)
  - `scripts/test-assets146.py` (33507 B, absent vs HEAD)
  - `TMPIMAGE134-AUDIT.md` (19373 B, absent vs HEAD)
  - `scripts/test-tmpimage134.py` (4838 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes (initial probe 2026-12-12T07:39:11+02:00 `STATUS140`/`RELEASE149`/`DEVSESS30` audit+script, `HANGSYNTH128` script present (7 files), `ASSETS172`/`TMPIMAGE180` absent; poll0 2026-12-12T07:39:45+02:00 +`ASSETS172-AUDIT.md`; poll1 2026-12-12T07:39:57+02:00 +`scripts/test-assets172.py`; poll2 2026-12-12T07:40:09+02:00 +`TMPIMAGE180` audit+script (11 files); poll3 2026-12-12T07:40:21+02:00 same present list), so freeze poll3 2026-12-12T07:40:21+02:00 governs (poll2==poll3 stable; all 12 candidate sizes/hashes unchanged across initial probe + all polls poll0-poll3, 240586 B total). Actual list governs. No ambiguity.
- Total committed blobs 240586 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll3 2026-12-12T07:40:21+02:00), not staged: `STATUS140-AUDIT.md`, `scripts/test-status140.py`, `RELEASE149-AUDIT.md`, `scripts/test-release149.py`, `scripts/test-hangsynth128.py`, `ASSETS172-AUDIT.md`, `scripts/test-assets172.py`, `TMPIMAGE180-AUDIT.md`, `scripts/test-tmpimage180.py`, `DEVSESS30-AUDIT.md`, `scripts/test-devsess30.py` (11 files; `HANGSYNTH128-AUDIT.md` absent). Present lane tokens tree-scoped (`STATUS140`, `RELEASE149`, `HANGSYNTH128`, `ASSETS172`, `TMPIMAGE180`, `DEVSESS30`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 240586 B).
- Commit: `a2aa749d164da4df6faaab91f65fe6ef3becaf55`
  - Subject: `work: push232 record, status139, release133, health159, assets146, tmpimage134`
  - Parent: `abaa5edc9a314386a75e4422dfe3fca5ed8b737c`
  - Diff: exactly 12 files, 240586 B, 2654 insertions, 0 deletions.
- Push: no-force, `abaa5ed..a2aa749 main`. `git ls-remote origin HEAD` == `a2aa749d164da4df6faaab91f65fe6ef3becaf55` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push233.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 240586 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push233.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push233-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push233-run1.log`.
- Scratch `tmp/phase-push233/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push233-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH233-AUDIT.md` (this file)
- `scripts/test-push233.py`
- `logs/phase-push233-seed.log`, `logs/phase-push233-run1.log`, `logs/phase-push233-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
