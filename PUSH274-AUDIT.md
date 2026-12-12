# PUSH274 — commit+push since PUSH273

## STEP0
- HEAD (expected, actual): `6fcbe888d16a76a77953317f0918697dbc47a608` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH273-AUDIT.md` (4499 B, absent vs HEAD)
  - `scripts/test-push273.py` (10650 B, absent vs HEAD)
  - `STATUS178-AUDIT.md` (53482 B, absent vs HEAD)
  - `scripts/test-status178.py` (17922 B, absent vs HEAD)
  - `RELEASE174-AUDIT.md` (32132 B, absent vs HEAD)
  - `scripts/test-release174.py` (16568 B, absent vs HEAD)
  - `HEALTH200-AUDIT.md` (19451 B, absent vs HEAD)
  - `scripts/test-health200.py` (4490 B, absent vs HEAD)
  - `ASSETS187-AUDIT.md` (24829 B, absent vs HEAD)
  - `scripts/test-assets187.py` (8903 B, absent vs HEAD)
  - `TMPIMAGE175-AUDIT.md` (21650 B, absent vs HEAD)
  - `scripts/test-tmpimage175.py` (5336 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen (polls0-5, 12s each, `logs/phase-push274-probe.log`: derived12 hashes/sizes stable, total 219912 B; 10 excluded lane files on disk from poll0). Re-derive polls0-5: derived 12 stable. Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 219912 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 stagecheck freeze, not staged: `ASSETS223-AUDIT.md`, `scripts/test-assets223.py`, `PITGATE38-AUDIT.md`, `scripts/test-pitgate38.py`, `RELEASE199-AUDIT.md`, `scripts/test-release199.py`, `TMPIMAGE235-AUDIT.md`, `scripts/test-tmpimage235.py`, `acpi/HANGSYNTH161-AUDIT.md`, `scripts/test-hangsynth161.py` (10 lane files; 5 lanes present at stagecheck; STATUS179 absent at freeze). Present lane tokens tree-scoped (`RELEASE199`, `HANGSYNTH161`, `ASSETS223`, `TMPIMAGE235`, `PITGATE38`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == freeze/stagecheck, disk==staged, no excluded, <1 MiB, 219912 B — `logs/phase-push274-stagecheck.log`).
- Commit: `303e82028936ecff8c1f0aa0588822cfece1d4ce`
  - Subject: `work: push273 record, status178, release174, health200, assets187, tmpimage175`
  - Parent: `6fcbe888d16a76a77953317f0918697dbc47a608`
  - Diff: exactly 12 files, 219912 B, 2474 insertions.
- Push: no-force, `6fcbe88..303e820 HEAD -> main`. `git ls-remote origin HEAD` == `303e82028936ecff8c1f0aa0588822cfece1d4ce` == HEAD — `logs/phase-push274-push.log`.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push274.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 219912 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push274.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push274-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push274-run1.log`.
- Scratch `tmp/phase-push274/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push274-cleanup.log`, `logs/phase-push274-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH274-AUDIT.md` (this file)
- `scripts/test-push274.py`
- `logs/phase-push274-probe.log`, `logs/phase-push274-stagecheck.log`, `logs/phase-push274-push.log`, `logs/phase-push274-seed.log`, `logs/phase-push274-run1.log`, `logs/phase-push274-cleanup.log`, `logs/phase-push274-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
