# PUSH273 — commit+push since PUSH272

## STEP0
- HEAD (expected, actual): `665422da681519d4ce2d3dd39496efdf21e08213` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH272-AUDIT.md` (4492 B, absent vs HEAD)
  - `scripts/test-push272.py` (10636 B, absent vs HEAD)
  - `STATUS177-AUDIT.md` (50440 B, absent vs HEAD)
  - `scripts/test-status177.py` (16732 B, absent vs HEAD)
  - `RELEASE173-AUDIT.md` (30378 B, absent vs HEAD)
  - `scripts/test-release173.py` (16166 B, absent vs HEAD)
  - `HEALTH199-AUDIT.md` (22729 B, absent vs HEAD)
  - `scripts/test-health199.py` (5607 B, absent vs HEAD)
  - `ASSETS186-AUDIT.md` (24125 B, absent vs HEAD)
  - `scripts/test-assets186.py` (8532 B, absent vs HEAD)
  - `TMPIMAGE174-AUDIT.md` (21589 B, absent vs HEAD)
  - `scripts/test-tmpimage174.py` (5302 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen (polls1-5, 12s each: derived12 hashes/sizes stable, total 216728 B; excluded lanes appeared progressively — initial `ASSETS221` pair + `STOCKREADY43-AUDIT.md`, poll1 `RELEASE198-AUDIT.md` + `scripts/test-stockready43.py`, poll2 `scripts/test-release198.py`, poll5 `acpi/HANGSYNTH161-AUDIT.md` + `TMPIMAGE234-AUDIT.md`; by stagecheck also `STATUS178-AUDIT.md` and `scripts/test-tmpimage234.py` present). Re-derive polls1-5: derived 12 stable. Actual list governs; no ambiguity at freeze/stagecheck — `logs/phase-push273-probe.log`.
- Total committed blobs 216728 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 stagecheck freeze, not staged: `STATUS178-AUDIT.md`, `RELEASE198-AUDIT.md`, `scripts/test-release198.py`, `acpi/HANGSYNTH161-AUDIT.md`, `ASSETS221-AUDIT.md`, `scripts/test-assets221.py`, `TMPIMAGE234-AUDIT.md`, `scripts/test-tmpimage234.py`, `STOCKREADY43-AUDIT.md`, `scripts/test-stockready43.py` (10 lane files; 6 lanes present at stagecheck). Present lane tokens tree-scoped (`STATUS178`, `RELEASE198`, `HANGSYNTH161`, `ASSETS221`, `TMPIMAGE234`, `STOCKREADY43`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == freeze/stagecheck, disk==staged, no excluded, <1 MiB, 216728 B — `logs/phase-push273-stagecheck.log`).
- Commit: `6fcbe888d16a76a77953317f0918697dbc47a608`
  - Subject: `work: push272 record, status177, release173, health199, assets186, tmpimage174`
  - Parent: `665422da681519d4ce2d3dd39496efdf21e08213`
  - Diff: exactly 12 files, 216728 B, 2479 insertions.
- Push: no-force, `665422d..6fcbe88 main -> main`. `git ls-remote origin HEAD` == `6fcbe888d16a76a77953317f0918697dbc47a608` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push273.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 216728 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push273.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push273-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push273-run1.log`.
- Scratch `tmp/phase-push273/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push273-cleanup.log`, `logs/phase-push273-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH273-AUDIT.md` (this file)
- `scripts/test-push273.py`
- `logs/phase-push273-probe.log`, `logs/phase-push273-stagecheck.log`, `logs/phase-push273-push.log`, `logs/phase-push273-seed.log`, `logs/phase-push273-run1.log`, `logs/phase-push273-cleanup.log`, `logs/phase-push273-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
