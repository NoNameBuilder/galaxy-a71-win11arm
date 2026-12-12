# PUSH315 — commit+push since PUSH314

## STEP0
- HEAD (expected, actual): `451ba728982b6820e2fc14e4eb093ed23d8ac89c` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH314-AUDIT.md` (4620 B, absent vs HEAD)
  - `scripts/test-push314.py` (10720 B, absent vs HEAD)
  - `STATUS216-AUDIT.md` (61049 B, absent vs HEAD)
  - `scripts/test-status216.py` (18895 B, absent vs HEAD)
  - `RELEASE215-AUDIT.md` (29834 B, absent vs HEAD)
  - `scripts/test-release215.py` (14869 B, absent vs HEAD)
  - `HEALTH241-AUDIT.md` (15189 B, absent vs HEAD)
  - `scripts/test-health241.py` (4818 B, absent vs HEAD)
  - `ASSETS228-AUDIT.md` (33747 B, absent vs HEAD)
  - `scripts/test-assets228.py` (17387 B, absent vs HEAD)
  - `TMPIMAGE216-AUDIT.md` (21024 B, absent vs HEAD)
  - `scripts/test-tmpimage216.py` (4046 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. No transient probe seen (first derive already 12/12, disk==staged sha256 all 12). Actual list governs; no ambiguity at freeze/stagecheck (`logs/phase-push315-stagecheck.log`).
- Total committed blobs 236198 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged: `RELEASE264-AUDIT.md`, `scripts/test-release264.py`, `acpi/HANGSYNTH203-AUDIT.md` (`scripts/test-hangsynth203.py` absent), `TMPIMAGE303-AUDIT.md`, `scripts/test-tmpimage303.py`, `DEVSESS55-AUDIT.md`, `scripts/test-devsess55.py` (7 lane files; 4 lanes present at STEP0 — `ASSETS288` absent at STEP0, both audit paths and script). Present lane tokens tree-scoped (`RELEASE264`, `HANGSYNTH203`, `TMPIMAGE303`, `DEVSESS55`). `STATUS216` is a whitelist candidate present at STEP0 in PUSH315, not an excluded lane. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (set verified before commit; staged blob sizes+sha256 == disk, no excluded, <1 MiB, 236198 B; `logs/phase-push315-stagecheck.log`).
- Commit: `7564aa7ec437ca04f751583c3fcf84a77c224c98`
  - Subject: `work: push314 record, status216, release215, health241, assets228, tmpimage216`
  - Parent: `451ba728982b6820e2fc14e4eb093ed23d8ac89c`
  - Diff: exactly 12 files, 236198 B, 2268 insertions.
- Push: no-force, `451ba72..7564aa7 main -> main`. `git ls-remote origin HEAD` == `7564aa7ec437ca04f751583c3fcf84a77c224c98` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push315.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 236198 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push315.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push315-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push315-harness.log`.
- Scratch `tmp/phase-push315/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push315-cleanup.log`, `logs/phase-push315-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH315-AUDIT.md` (this file)
- `scripts/test-push315.py`
- `logs/phase-push315-stagecheck.log`, `logs/phase-push315-commit.log`, `logs/phase-push315-push.log`, `logs/phase-push315-seed.log`, `logs/phase-push315-harness.log`, `logs/phase-push315-cleanup.log`, `logs/phase-push315-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
