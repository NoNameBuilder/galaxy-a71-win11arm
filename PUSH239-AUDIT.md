# PUSH239 — commit+push since PUSH238

## STEP0
- HEAD (expected, actual): `7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH238-AUDIT.md` (4345 B, absent vs HEAD)
  - `scripts/test-push238.py` (10782 B, absent vs HEAD)
  - `STATUS145-AUDIT.md` (54337 B, absent vs HEAD)
  - `scripts/test-status145.py` (16710 B, absent vs HEAD)
  - `RELEASE139-AUDIT.md` (27097 B, absent vs HEAD)
  - `scripts/test-release139.py` (14888 B, absent vs HEAD)
  - `HEALTH165-AUDIT.md` (20610 B, absent vs HEAD)
  - `scripts/test-health165.py` (4718 B, absent vs HEAD)
  - `ASSETS152-AUDIT.md` (48702 B, absent vs HEAD)
  - `scripts/test-assets152.py` (39189 B, absent vs HEAD)
  - `TMPIMAGE140-AUDIT.md` (20704 B, absent vs HEAD)
  - `scripts/test-tmpimage140.py` (5456 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes (poll0 `STATUS146`/`RELEASE158`/`TMPIMAGE188`/`DEVSESS32` pairs present (8 files), `HANGSYNTH134`/`ASSETS182` absent; poll1 no changes; poll2 +`ASSETS182-AUDIT.md`; poll3 +`scripts/test-assets182.py`; poll4 no changes; polls ×12s, ≤5 authorized, used all 5), so freeze poll4 governs (all 12 candidate sizes/hashes identical poll0–poll4, 267538 B total). Actual list governs. No ambiguity.
- Total committed blobs 267538 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll4), not staged: `ASSETS182-AUDIT.md`, `scripts/test-assets182.py`, `DEVSESS32-AUDIT.md`, `scripts/test-devsess32.py`, `RELEASE158-AUDIT.md`, `scripts/test-release158.py`, `STATUS146-AUDIT.md`, `scripts/test-status146.py`, `TMPIMAGE188-AUDIT.md`, `scripts/test-tmpimage188.py` (10 files). Present lane tokens tree-scoped (`ASSETS182`, `DEVSESS32`, `RELEASE158`, `STATUS146`, `TMPIMAGE188`). `HANGSYNTH134` absent at freeze (diff-scoped only). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 267538 B).
- Commit: `922e45fc4ac9995de5bff6fe60388457b6404590`
  - Subject: `work: push238 record, status145, release139, health165, assets152, tmpimage140`
  - Parent: `7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f`
  - Diff: exactly 12 files, 267538 B, 2868 insertions, 0 deletions.
- Push: no-force, `7d53cd4..922e45f main`. `git ls-remote origin HEAD` == `922e45fc4ac9995de5bff6fe60388457b6404590` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push239.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 267538 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push239.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push239-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push239-run1.log`.
- Scratch `tmp/phase-push239/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push239-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH239-AUDIT.md` (this file)
- `scripts/test-push239.py`
- `logs/phase-push239-probe.log`, `logs/phase-push239-seed.log`, `logs/phase-push239-run1.log`, `logs/phase-push239-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
