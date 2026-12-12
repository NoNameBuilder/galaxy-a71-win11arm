# PUSH299 — commit+push since PUSH298

## STEP0
- HEAD (expected, actual): `78804753edcc5090b748c4ad85ee2f88d1893a62` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH298-AUDIT.md` (4514 B, absent vs HEAD)
  - `scripts/test-push298.py` (10577 B, absent vs HEAD)
  - `STATUS200-AUDIT.md` (71491 B, absent vs HEAD)
  - `scripts/test-status200.py` (18675 B, absent vs HEAD)
  - `RELEASE199-AUDIT.md` (31414 B, absent vs HEAD)
  - `scripts/test-release199.py` (15868 B, absent vs HEAD)
  - `HEALTH225-AUDIT.md` (20240 B, absent vs HEAD)
  - `scripts/test-health225.py` (3978 B, absent vs HEAD)
  - `ASSETS212-AUDIT.md` (31551 B, absent vs HEAD)
  - `scripts/test-assets212.py` (12984 B, absent vs HEAD)
  - `TMPIMAGE200-AUDIT.md` (23003 B, absent vs HEAD)
  - `scripts/test-tmpimage200.py` (5441 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. 12 candidates stable size+sha across probe polls (5x12s) and stagecheck (disk==staged==probe; `logs/phase-push299-probe.log`, `logs/phase-push299-stagecheck.log`). Actual list governs; no ambiguity at freeze/stagecheck. Post-STEP0 transient in excluded lanes only: poll 5x12s re-derive — 12 candidates stable all polls, excluded lanes active (`scripts/test-release237.py`, `acpi/HANGSYNTH186-AUDIT.md`, `scripts/test-hangsynth186.py`, `scripts/test-assets261.py`, `TMPIMAGE275-AUDIT.md`, `scripts/test-tmpimage275.py` appeared after STEP0); STEP0 actual governs tree scoping.
- Total committed blobs 249736 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged: `RELEASE237-AUDIT.md`, `ASSETS261-AUDIT.md`, `DEVSESS49-AUDIT.md`, `scripts/test-devsess49.py` (4 lane files; 3 lanes present at STEP0). Present lane tokens tree-scoped (`RELEASE237`, `ASSETS261`, `DEVSESS49`). `acpi/HANGSYNTH186-AUDIT.md`, `scripts/test-hangsynth186.py`, `TMPIMAGE275-AUDIT.md`, `scripts/test-tmpimage275.py` absent at STEP0, diff-scoped only (`HANGSYNTH186`, `TMPIMAGE275` in all hard lanes); `scripts/test-release237.py`, `scripts/test-assets261.py` absent at STEP0. `STATUS200` is a whitelist candidate in PUSH299, not an excluded lane. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 249736 B; `logs/phase-push299-stagecheck.log`).
- Commit: `5a9f9a653b970576cb4b732a6039686bdcc1090d`
  - Subject: `work: push298 record, status200, release199, health225, assets212, tmpimage200`
  - Parent: `78804753edcc5090b748c4ad85ee2f88d1893a62`
  - Diff: exactly 12 files, 249736 B, 2453 insertions.
- Push: no-force, `7880475..5a9f9a6 main -> main`. `git ls-remote origin HEAD` == `5a9f9a653b970576cb4b732a6039686bdcc1090d` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push299.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 249736 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push299.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push299-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push299-harness.log`.
- Scratch `tmp/phase-push299/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push299-cleanup.log`, `logs/phase-push299-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH299-AUDIT.md` (this file)
- `scripts/test-push299.py`
- `logs/phase-push299-probe.log`, `logs/phase-push299-stagecheck.log`, `logs/phase-push299-seed.log`, `logs/phase-push299-harness.log`, `logs/phase-push299-cleanup.log`, `logs/phase-push299-rerun.log`, `logs/phase-push299-commit.log`, `logs/phase-push299-push.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
