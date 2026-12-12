# PUSH302 — commit+push since PUSH301

## STEP0
- HEAD (expected, actual): `31625b10a5c3c1c4945df1c90d28f764ba30c9ce` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH301-AUDIT.md` (4718 B, absent vs HEAD)
  - `scripts/test-push301.py` (10659 B, absent vs HEAD)
  - `STATUS203-AUDIT.md` (54409 B, absent vs HEAD)
  - `scripts/test-status203.py` (16565 B, absent vs HEAD)
  - `RELEASE202-AUDIT.md` (30034 B, absent vs HEAD)
  - `scripts/test-release202.py` (15267 B, absent vs HEAD)
  - `HEALTH228-AUDIT.md` (20500 B, absent vs HEAD)
  - `scripts/test-health228.py` (4102 B, absent vs HEAD)
  - `ASSETS215-AUDIT.md` (31244 B, absent vs HEAD)
  - `scripts/test-assets215.py` (14773 B, absent vs HEAD)
  - `TMPIMAGE203-AUDIT.md` (22789 B, absent vs HEAD)
  - `scripts/test-tmpimage203.py` (5644 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen: `STATUS203-AUDIT.md` + `scripts/test-status203.py` both missing at poll 1 (whitelist 10, 159730 B); poll 2 audit appeared 54311 B, test missing (11, 214041 B); poll 3 audit 54311 B new sha, test missing; poll 4 both present 54311/16588 B (12, 230629 B); poll 5 final 54409/16565 B (12, 230704 B); post-poll stability samples 3x12s unchanged (mtime 12:18:44/12:18:40) and stagecheck (disk==staged==probe; `logs/phase-push302-stagecheck.log`). Polled 5x12s stability re-derive; re-derived total governs. Actual list governs; no ambiguity at freeze/stagecheck. Post-STEP0 transient in excluded lanes only: `ASSETS266-AUDIT.md`, `scripts/test-assets266.py` absent polls 1–2, audit appeared poll 3, test after poll 5; STEP0 actual governs tree scoping.
- Total committed blobs 230704 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 poll 1, not staged: `RELEASE241-AUDIT.md`, `scripts/test-release241.py`, `acpi/HANGSYNTH189-AUDIT.md`, `scripts/test-hangsynth189.py`, `TMPIMAGE279-AUDIT.md`, `scripts/test-tmpimage279.py`, `PHOTOREC48-AUDIT.md`, `scripts/test-photorec48.py` (8 lane files; 4 lanes present at STEP0 poll 1). Present lane tokens tree-scoped (`RELEASE241`, `HANGSYNTH189`, `TMPIMAGE279`, `PHOTOREC48`). `ASSETS266-AUDIT.md`, `scripts/test-assets266.py` absent at STEP0 poll 1, diff-scoped only (`ASSETS266` in all hard lanes). `STATUS203` absent at STEP0 poll 1 and a whitelist candidate after re-derive in PUSH302, not an excluded lane. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (set verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 230704 B; `logs/phase-push302-stagecheck.log`).
- Commit: `954e2cfba64019f82c70ec0ead31e60fdf25ffc0`
  - Subject: `work: push301 record, status203, release202, health228, assets215, tmpimage203`
  - Parent: `31625b10a5c3c1c4945df1c90d28f764ba30c9ce`
  - Diff: exactly 12 files, 230704 B, 2367 insertions.
- Push: no-force, `31625b1..954e2cf main -> main`. `git ls-remote origin HEAD` == `954e2cfba64019f82c70ec0ead31e60fdf25ffc0` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push302.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 230704 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push302.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push302-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push302-harness.log`.
- Scratch `tmp/phase-push302/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push302-cleanup.log`, `logs/phase-push302-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH302-AUDIT.md` (this file)
- `scripts/test-push302.py`
- `logs/phase-push302-probe-poll.log`, `logs/phase-push302-stagecheck.log`, `logs/phase-push302-commit.log`, `logs/phase-push302-push.log`, `logs/phase-push302-seed.log`, `logs/phase-push302-harness.log`, `logs/phase-push302-cleanup.log`, `logs/phase-push302-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
