# PUSH286 — commit+push since PUSH285

## STEP0
- HEAD (expected, actual): `cf409d2e149c0891a872f258aa3ba640863dab27` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH285-AUDIT.md` (4605 B, absent vs HEAD)
  - `scripts/test-push285.py` (10667 B, absent vs HEAD)
  - `STATUS188-AUDIT.md` (54442 B, absent vs HEAD)
  - `scripts/test-status188.py` (16225 B, absent vs HEAD)
  - `RELEASE186-AUDIT.md` (30057 B, absent vs HEAD)
  - `scripts/test-release186.py` (15797 B, absent vs HEAD)
  - `HEALTH212-AUDIT.md` (20294 B, absent vs HEAD)
  - `scripts/test-health212.py` (4443 B, absent vs HEAD)
  - `ASSETS199-AUDIT.md` (23508 B, absent vs HEAD)
  - `scripts/test-assets199.py` (8869 B, absent vs HEAD)
  - `TMPIMAGE187-AUDIT.md` (20540 B, absent vs HEAD)
  - `scripts/test-tmpimage187.py` (4518 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen: `STATUS188-AUDIT.md` absent polls1-3, appeared poll4 (54282 B), `scripts/test-status188.py` absent polls1-5, appeared freeze1 (16225 B; audit then 54442 B, stable freeze2-4); `RELEASE215-AUDIT.md` appeared poll2 (script present poll1); `ASSETS242` appeared poll2; `TMPIMAGE253-AUDIT.md` appeared poll3 (script absent through freeze4); `HANGSYNTH174` acpi audit absent polls1-3, appeared poll4, script appeared freeze3 (71560 B audit at freeze4); other 10 candidates stable all polls; polled 5×12s + freeze1-4 stability checks; re-derived final list governs (`logs/phase-push286-probe.log`); stagecheck disk==staged==probe. Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 213965 B < 1 MiB.

## Exclusions (STEP0 final actual)
- Present on disk at STEP0 final, not staged: `RELEASE215-AUDIT.md`, `scripts/test-release215.py`, `acpi/HANGSYNTH174-AUDIT.md`, `scripts/test-hangsynth174.py`, `ASSETS242-AUDIT.md`, `scripts/test-assets242.py`, `TMPIMAGE253-AUDIT.md`, `PHONEREADY44-AUDIT.md`, `scripts/test-phoneready44.py`, `RELEASE213-AUDIT.md`, `scripts/test-release213.py`, `acpi/HANGSYNTH173-AUDIT.md`, `scripts/test-hangsynth173.py`, `ASSETS240-AUDIT.md`, `scripts/test-assets240.py`, `TMPIMAGE251-AUDIT.md`, `scripts/test-tmpimage251.py`, `DEVSESS44-AUDIT.md`, `scripts/test-devsess44.py` (19 lane files; 10 lanes present at STEP0 final; STATUS189 absent at STEP0 final, `scripts/test-tmpimage253.py` absent at STEP0 final). Present lane tokens tree-scoped (`RELEASE215`, `HANGSYNTH174`, `ASSETS242`, `TMPIMAGE253`, `PHONEREADY44`, `RELEASE213`, `HANGSYNTH173`, `ASSETS240`, `TMPIMAGE251`, `DEVSESS44`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 213965 B — `logs/phase-push286-stagecheck.log`).
- Commit: `168450908fcc009dd38e9354535186e448ae90c5`
  - Subject: `work: push285 record, status188, release186, health212, assets199, tmpimage187`
  - Parent: `cf409d2e149c0891a872f258aa3ba640863dab27`
  - Diff: exactly 12 files, 213965 B, 2267 insertions.
- Push: no-force, `cf409d2..1684509 main -> main`. `git ls-remote origin HEAD` == `168450908fcc009dd38e9354535186e448ae90c5` == HEAD — `logs/phase-push286-push.log`.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push286.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 213965 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push286.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push286-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push286-run1.log`.
- Scratch `tmp/phase-push286/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push286-cleanup.log`, `logs/phase-push286-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH286-AUDIT.md` (this file)
- `scripts/test-push286.py`
- `logs/phase-push286-probe.log`, `logs/phase-push286-stagecheck.log`, `logs/phase-push286-commit.log`, `logs/phase-push286-push.log`, `logs/phase-push286-seed.log`, `logs/phase-push286-run1.log`, `logs/phase-push286-cleanup.log`, `logs/phase-push286-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
