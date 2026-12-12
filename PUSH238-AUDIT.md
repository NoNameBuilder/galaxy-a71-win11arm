# PUSH238 — commit+push since PUSH237

## STEP0
- HEAD (expected, actual): `a3078cf82f89862211c657b8a780f5773d711774` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH237-AUDIT.md` (4273 B, absent vs HEAD)
  - `scripts/test-push237.py` (10747 B, absent vs HEAD)
  - `STATUS144-AUDIT.md` (52031 B, absent vs HEAD)
  - `scripts/test-status144.py` (16347 B, absent vs HEAD)
  - `RELEASE138-AUDIT.md` (27071 B, absent vs HEAD)
  - `scripts/test-release138.py` (14842 B, absent vs HEAD)
  - `HEALTH164-AUDIT.md` (21242 B, absent vs HEAD)
  - `scripts/test-health164.py` (5404 B, absent vs HEAD)
  - `ASSETS151-AUDIT.md` (47899 B, absent vs HEAD)
  - `scripts/test-assets151.py` (38543 B, absent vs HEAD)
  - `TMPIMAGE139-AUDIT.md` (20552 B, absent vs HEAD)
  - `scripts/test-tmpimage139.py` (5564 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes (poll0 `STATUS145`/`RELEASE156`/`TMPIMAGE187`/`STOCKREADY34` pairs + `acpi/HANGSYNTH133-AUDIT.md` present (9 files), `ASSETS180` absent; poll1 `scripts/test-status145.py` 16827→16710 B, +`scripts/test-hangsynth133.py`, +`ASSETS180-AUDIT.md`; poll2 +`scripts/test-assets180.py`; poll3 lanes identical to poll2; poll4 `acpi/HANGSYNTH133-AUDIT.md` 45204→45305 B hash changed, others same; polls ×12s, ≤5 authorized, exhausted), so freeze poll4 governs (all 12 candidate sizes/hashes identical poll0–poll4, 264515 B total). Actual list governs. No ambiguity.
- Total committed blobs 264515 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll4), not staged: `STATUS145-AUDIT.md`, `scripts/test-status145.py`, `RELEASE156-AUDIT.md`, `scripts/test-release156.py`, `acpi/HANGSYNTH133-AUDIT.md`, `scripts/test-hangsynth133.py`, `ASSETS180-AUDIT.md`, `scripts/test-assets180.py`, `TMPIMAGE187-AUDIT.md`, `scripts/test-tmpimage187.py`, `STOCKREADY34-AUDIT.md`, `scripts/test-stockready34.py` (12 files). Present lane tokens tree-scoped (`STATUS145`, `RELEASE156`, `HANGSYNTH133`, `ASSETS180`, `TMPIMAGE187`, `STOCKREADY34`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 264515 B).
- Commit: `7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f`
  - Subject: `work: push237 record, status144, release138, health164, assets151, tmpimage139`
  - Parent: `a3078cf82f89862211c657b8a780f5773d711774`
  - Diff: exactly 12 files, 264515 B, 2870 insertions, 0 deletions.
- Push: no-force, `a3078cf..7d53cd4 main`. `git ls-remote origin HEAD` == `7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push238.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 264515 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push238.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push238-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push238-run1.log`.
- Scratch `tmp/phase-push238/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push238-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH238-AUDIT.md` (this file)
- `scripts/test-push238.py`
- `logs/phase-push238-probe.log`, `logs/phase-push238-seed.log`, `logs/phase-push238-run1.log`, `logs/phase-push238-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
