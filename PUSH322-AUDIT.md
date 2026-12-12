# PUSH322 — commit+push since PUSH321

## STEP0
- HEAD (expected, actual): `2093a462536e7c0b38b2ed21b71738c9fe4962f7` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH321-AUDIT.md` (4509 B, absent vs HEAD)
  - `scripts/test-push321.py` (10514 B, absent vs HEAD)
  - `STATUS221-AUDIT.md` (66300 B, absent vs HEAD)
  - `scripts/test-status221.py` (19944 B, absent vs HEAD)
  - `RELEASE222-AUDIT.md` (29640 B, absent vs HEAD)
  - `scripts/test-release222.py` (14348 B, absent vs HEAD)
  - `HEALTH248-AUDIT.md` (16307 B, absent vs HEAD)
  - `scripts/test-health248.py` (4930 B, absent vs HEAD)
  - `ASSETS235-AUDIT.md` (39498 B, absent vs HEAD)
  - `scripts/test-assets235.py` (21558 B, absent vs HEAD)
  - `TMPIMAGE223-AUDIT.md` (21219 B, absent vs HEAD)
  - `scripts/test-tmpimage223.py` (4156 B, absent vs HEAD)
- Candidates checked: 12 expected, 12 derived. Transient probe seen: none; candidates stable across initial probe and re-derive before staging (sizes/sha256 unchanged; disk==staged sha256 all 12 at freeze; `logs/phase-push322-stagecheck.log`). Actual list governs; no ambiguity.
- Total committed blobs 252923 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged: `RELEASE276-AUDIT.md`, `acpi/HANGSYNTH210-AUDIT.md`, `TMPIMAGE314-AUDIT.md`, `scripts/test-tmpimage314.py`, `DEVSESS57-AUDIT.md`, `scripts/test-devsess57.py` (6 lane files; 4 lanes present at STEP0). Present lane tokens tree-scoped (`RELEASE276`, `HANGSYNTH210`, `TMPIMAGE314`, `DEVSESS57`). `STATUS222` and `ASSETS298` absent at STEP0; all 6 hard lanes diff-scoped. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (set verified before commit; staged blob sizes+sha256 == disk, no excluded, <1 MiB, 252923 B; `logs/phase-push322-stagecheck.log`).
- Commit: `6c13e0a8b84fbf0df949b245a05cc0a40f798135`
  - Subject: `work: push321 record, status221, release222, health248, assets235, tmpimage223`
  - Parent: `2093a462536e7c0b38b2ed21b71738c9fe4962f7`
  - Diff: exactly 12 files, 252923 B, 2317 insertions, 0 deletions.
- Push: no-force, `2093a46..6c13e0a main -> main`. `git ls-remote origin HEAD` == `6c13e0a8b84fbf0df949b245a05cc0a40f798135` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push322.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 252923 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push322.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push322-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push322-harness.log`.
- Scratch `tmp/phase-push322/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push322-cleanup.log`, `logs/phase-push322-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH322-AUDIT.md` (this file)
- `scripts/test-push322.py`
- `logs/phase-push322-stagecheck.log`, `logs/phase-push322-commit.log`, `logs/phase-push322-push.log`, `logs/phase-push322-seed.log`, `logs/phase-push322-harness.log`, `logs/phase-push322-cleanup.log`, `logs/phase-push322-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
