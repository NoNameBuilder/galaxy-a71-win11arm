# PUSH298 — commit+push since PUSH297

## STEP0
- HEAD (expected, actual): `1da7ca692e6807399931b205906b8fea4625cb73` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH297-AUDIT.md` (4384 B, absent vs HEAD)
  - `scripts/test-push297.py` (10405 B, absent vs HEAD)
  - `STATUS199-AUDIT.md` (65332 B, absent vs HEAD)
  - `scripts/test-status199.py` (20065 B, absent vs HEAD)
  - `RELEASE198-AUDIT.md` (29241 B, absent vs HEAD)
  - `scripts/test-release198.py` (15594 B, absent vs HEAD)
  - `HEALTH224-AUDIT.md` (20508 B, absent vs HEAD)
  - `scripts/test-health224.py` (4084 B, absent vs HEAD)
  - `ASSETS211-AUDIT.md` (36280 B, absent vs HEAD)
  - `scripts/test-assets211.py` (16384 B, absent vs HEAD)
  - `TMPIMAGE199-AUDIT.md` (22768 B, absent vs HEAD)
  - `scripts/test-tmpimage199.py` (5521 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. 12 candidates stable size+sha across probe passes and stagecheck (disk==staged==probe; `logs/phase-push298-probe.log`, `logs/phase-push298-stagecheck.log`). Actual list governs; no ambiguity at freeze/stagecheck. Post-STEP0 transient in excluded lanes only: poll 5x12s re-derive — 12 candidates stable all polls, excluded lanes active (RELEASE235/ASSETS260/STATUS200 files and `scripts/test-hangsynth185.py`, `scripts/test-stocksess50.py` appeared/changed after STEP0); STEP0 actual governs tree scoping.
- Total committed blobs 250566 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged: `acpi/HANGSYNTH185-AUDIT.md`, `TMPIMAGE273-AUDIT.md`, `scripts/test-tmpimage273.py`, `STOCKSESS50-AUDIT.md` (4 lane files; 3 lanes present at STEP0). Present lane tokens tree-scoped (`HANGSYNTH185`, `TMPIMAGE273`, `STOCKSESS50`). `STATUS200-AUDIT.md`, `scripts/test-status200.py`, `RELEASE235-AUDIT.md`, `scripts/test-release235.py`, `ASSETS260-AUDIT.md`, `scripts/test-assets260.py` absent at STEP0, diff-scoped only (`STATUS200`, `RELEASE235`, `ASSETS260` in all hard lanes); `scripts/test-hangsynth185.py`, `scripts/test-stocksess50.py` absent at STEP0. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 250566 B; `logs/phase-push298-stagecheck.log`).
- Commit: `78804753edcc5090b748c4ad85ee2f88d1893a62`
  - Subject: `work: push297 record, status199, release198, health224, assets211, tmpimage199`
  - Parent: `1da7ca692e6807399931b205906b8fea4625cb73`
  - Diff: exactly 12 files, 250566 B, 2511 insertions.
- Push: no-force, `1da7ca6..7880475 main -> main`. `git ls-remote origin HEAD` == `78804753edcc5090b748c4ad85ee2f88d1893a62` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push298.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 250566 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push298.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push298-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push298-harness.log`.
- Scratch `tmp/phase-push298/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push298-cleanup.log`, `logs/phase-push298-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH298-AUDIT.md` (this file)
- `scripts/test-push298.py`
- `logs/phase-push298-probe.log`, `logs/phase-push298-stagecheck.log`, `logs/phase-push298-seed.log`, `logs/phase-push298-harness.log`, `logs/phase-push298-cleanup.log`, `logs/phase-push298-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
