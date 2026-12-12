# PUSH295 — commit+push since PUSH294

## STEP0
- HEAD (expected, actual): `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH294-AUDIT.md` (4780 B, absent vs HEAD)
  - `scripts/test-push294.py` (10933 B, absent vs HEAD)
  - `STATUS196-AUDIT.md` (61286 B, absent vs HEAD)
  - `scripts/test-status196.py` (18151 B, absent vs HEAD)
  - `RELEASE195-AUDIT.md` (31919 B, absent vs HEAD)
  - `scripts/test-release195.py` (16620 B, absent vs HEAD)
  - `HEALTH221-AUDIT.md` (20204 B, absent vs HEAD)
  - `scripts/test-health221.py` (4130 B, absent vs HEAD)
  - `ASSETS208-AUDIT.md` (32050 B, absent vs HEAD)
  - `scripts/test-assets208.py` (12693 B, absent vs HEAD)
  - `TMPIMAGE196-AUDIT.md` (22150 B, absent vs HEAD)
  - `scripts/test-tmpimage196.py` (5192 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen: poll0 excluded-lane scripts `scripts/test-status197.py`, `scripts/test-hangsynth182.py`, `scripts/test-assets256.py` absent and `STATUS197-AUDIT.md` 60027 B; poll1 those scripts appeared, `STATUS197-AUDIT.md` 60298 B; poll2 `acpi/HANGSYNTH182-AUDIT.md` 51603→52106 B; polls2-5 stable; 12 candidates stable size+sha polls0-5+final; polled 5 polls 12s apart (≤5×12s stability); re-derived final list governs (`logs/phase-push295-probe.log`); stagecheck disk==staged==probe. Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 240108 B < 1 MiB.

## Exclusions (STEP0 final actual)
- Present on disk at STEP0 final, not staged: `STATUS197-AUDIT.md`, `scripts/test-status197.py`, `RELEASE230-AUDIT.md`, `scripts/test-release230.py`, `acpi/HANGSYNTH182-AUDIT.md`, `scripts/test-hangsynth182.py`, `ASSETS256-AUDIT.md`, `scripts/test-assets256.py`, `TMPIMAGE268-AUDIT.md`, `scripts/test-tmpimage268.py`, `PITGATE45-AUDIT.md`, `scripts/test-pitgate45.py` (12 lane files; 6 lanes present at STEP0 final). Present lane tokens tree-scoped (`STATUS197`, `RELEASE230`, `HANGSYNTH182`, `ASSETS256`, `TMPIMAGE268`, `PITGATE45`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 240108 B; `logs/phase-push295-stagecheck.log`).
- Commit: `1c025a60d27608f4427fccb4072dd4f9fe483401`
  - Subject: `work: push294 record, status196, release195, health221, assets208, tmpimage196`
  - Parent: `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2`
  - Diff: exactly 12 files, 240108 B, 2430 insertions.
- Push: no-force, `83b26d7..1c025a6 main -> main`. `git ls-remote origin HEAD` == `1c025a60d27608f4427fccb4072dd4f9fe483401` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push295.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 240108 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push295.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push295-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push295-harness.log`.
- Scratch `tmp/phase-push295/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push295-cleanup.log`, `logs/phase-push295-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH295-AUDIT.md` (this file)
- `scripts/test-push295.py`
- `logs/phase-push295-probe.log`, `logs/phase-push295-stagecheck.log`, `logs/phase-push295-seed.log`, `logs/phase-push295-harness.log`, `logs/phase-push295-cleanup.log`, `logs/phase-push295-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
