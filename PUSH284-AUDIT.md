# PUSH284 — commit+push since PUSH283

## STEP0
- HEAD (expected, actual): `e49d1e39c00f724de7ab3d487144a3ec11a6e409` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH283-AUDIT.md` (4562 B, absent vs HEAD)
  - `scripts/test-push283.py` (10534 B, absent vs HEAD)
  - `STATUS186-AUDIT.md` (53084 B, absent vs HEAD)
  - `scripts/test-status186.py` (17882 B, absent vs HEAD)
  - `RELEASE184-AUDIT.md` (30738 B, absent vs HEAD)
  - `scripts/test-release184.py` (15962 B, absent vs HEAD)
  - `HEALTH210-AUDIT.md` (21281 B, absent vs HEAD)
  - `scripts/test-health210.py` (4415 B, absent vs HEAD)
  - `ASSETS197-AUDIT.md` (23143 B, absent vs HEAD)
  - `scripts/test-assets197.py` (8353 B, absent vs HEAD)
  - `TMPIMAGE185-AUDIT.md` (20367 B, absent vs HEAD)
  - `scripts/test-tmpimage185.py` (4404 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen: `STATUS186-AUDIT.md` absent polls1-2, appeared poll3 (52700 B), `scripts/test-status186.py` absent polls3-4, audit 53084 B + script 17882 B poll5; other 10 candidates stable all polls. Excluded lanes changed during polls (HANGSYNTH171 script appeared poll2, its audit 55083→55431 B poll3, TMPIMAGE249 audit poll3 + script poll4, ASSETS239 pair poll4, STOCKSESS45 pair present from poll1); polled 5×12s; re-derived final list governs (`logs/phase-push284-probe.log`); stagecheck disk==staged==probe. Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 214725 B < 1 MiB.

## Exclusions (STEP0 final actual)
- Present on disk at STEP0 final, not staged: `RELEASE211-AUDIT.md`, `scripts/test-release211.py`, `acpi/HANGSYNTH171-AUDIT.md`, `scripts/test-hangsynth171.py`, `ASSETS239-AUDIT.md`, `scripts/test-assets239.py`, `TMPIMAGE249-AUDIT.md`, `scripts/test-tmpimage249.py`, `STOCKSESS45-AUDIT.md`, `scripts/test-stocksess45.py`, `RELEASE210-AUDIT.md`, `scripts/test-release210.py`, `acpi/HANGSYNTH170-AUDIT.md`, `scripts/test-hangsynth170.py`, `ASSETS238-AUDIT.md`, `scripts/test-assets238.py`, `TMPIMAGE247-AUDIT.md`, `scripts/test-tmpimage247.py`, `PHONEREADY43-AUDIT.md`, `scripts/test-phoneready43.py`, `STOCKSESS44-AUDIT.md`, `scripts/test-stocksess44.py` (22 lane files; 11 lanes present at STEP0 final; STATUS187 absent at STEP0 final). Present lane tokens tree-scoped (`RELEASE211`, `HANGSYNTH171`, `ASSETS239`, `TMPIMAGE249`, `STOCKSESS45`, `RELEASE210`, `HANGSYNTH170`, `ASSETS238`, `TMPIMAGE247`, `PHONEREADY43`, `STOCKSESS44`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 214725 B — `logs/phase-push284-stagecheck.log`).
- Commit: `a054e7cbd894af1e6326720647ec171a6dc00c55`
  - Subject: `work: push283 record, status186, release184, health210, assets197, tmpimage185`
  - Parent: `e49d1e39c00f724de7ab3d487144a3ec11a6e409`
  - Diff: exactly 12 files, 214725 B, 2258 insertions.
- Push: no-force, `e49d1e3..a054e7c main -> main`. `git ls-remote origin HEAD` == `a054e7cbd894af1e6326720647ec171a6dc00c55` == HEAD — `logs/phase-push284-push.log`.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push284.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 214725 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push284.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push284-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push284-run1.log`.
- Scratch `tmp/phase-push284/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push284-cleanup.log`, `logs/phase-push284-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH284-AUDIT.md` (this file)
- `scripts/test-push284.py`
- `logs/phase-push284-probe.log`, `logs/phase-push284-stagecheck.log`, `logs/phase-push284-commit.log`, `logs/phase-push284-push.log`, `logs/phase-push284-seed.log`, `logs/phase-push284-run1.log`, `logs/phase-push284-cleanup.log`, `logs/phase-push284-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
