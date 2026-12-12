# PUSH316 — commit+push since PUSH315

## STEP0
- HEAD (expected, actual): `7564aa7ec437ca04f751583c3fcf84a77c224c98` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH315-AUDIT.md` (4165 B, absent vs HEAD)
  - `scripts/test-push315.py` (10140 B, absent vs HEAD)
  - `STATUS217-AUDIT.md` (56260 B, absent vs HEAD)
  - `scripts/test-status217.py` (17672 B, absent vs HEAD)
  - `RELEASE216-AUDIT.md` (30602 B, absent vs HEAD)
  - `scripts/test-release216.py` (15113 B, absent vs HEAD)
  - `HEALTH242-AUDIT.md` (14994 B, absent vs HEAD)
  - `scripts/test-health242.py` (4889 B, absent vs HEAD)
  - `ASSETS229-AUDIT.md` (33898 B, absent vs HEAD)
  - `scripts/test-assets229.py` (17645 B, absent vs HEAD)
  - `TMPIMAGE217-AUDIT.md` (21244 B, absent vs HEAD)
  - `scripts/test-tmpimage217.py` (4114 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen: `STATUS217-AUDIT.md` (53931→56260 B) and `scripts/test-status217.py` (17300→17672 B) changed during initial stagecheck; polled 5×12s stability (`logs/phase-push316-transient-poll.log`), stable, re-derived 12/12 (disk==staged sha256 all 12 at freeze; `logs/phase-push316-stagecheck.log`). Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 230736 B < 1 MiB.

## Exclusions (re-derived STEP0 actual)
- Present on disk at re-derived STEP0, not staged: `RELEASE266-AUDIT.md`, `scripts/test-release266.py`, `acpi/HANGSYNTH204-AUDIT.md`, `scripts/test-hangsynth204.py`, `ASSETS289-AUDIT.md`, `scripts/test-assets289.py`, `TMPIMAGE304-AUDIT.md`, `scripts/test-tmpimage304.py`, `PHONEREADY55-AUDIT.md`, `scripts/test-phoneready55.py` (10 lane files; 5 lanes present at re-derived STEP0). Present lane tokens tree-scoped (`RELEASE266`, `HANGSYNTH204`, `ASSETS289`, `TMPIMAGE304`, `PHONEREADY55`). `STATUS217` is a whitelist candidate present at STEP0 in PUSH316, not an excluded lane. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only (re-staged the 2 transient-changed STATUS217 files after stability poll). Staged set == STEP0 whitelist (set verified before commit; staged blob sizes+sha256 == disk, no excluded, <1 MiB, 230736 B; `logs/phase-push316-stagecheck.log`).
- Commit: `7dade916729b866e0e002ee50d21e131d666a44c`
  - Subject: `work: push315 record, status217, release216, health242, assets229, tmpimage217`
  - Parent: `7564aa7ec437ca04f751583c3fcf84a77c224c98`
  - Diff: exactly 12 files, 230736 B, 2246 insertions.
- Push: no-force, `7564aa7..7dade91 main -> main`. `git ls-remote origin HEAD` == `7dade916729b866e0e002ee50d21e131d666a44c` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push316.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 230736 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push316.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push316-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push316-harness.log`.
- Scratch `tmp/phase-push316/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push316-cleanup.log`, `logs/phase-push316-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH316-AUDIT.md` (this file)
- `scripts/test-push316.py`
- `logs/phase-push316-probe.log`, `logs/phase-push316-probe2.log`, `logs/phase-push316-transient-poll.log`, `logs/phase-push316-stagecheck.log`, `logs/phase-push316-commit.log`, `logs/phase-push316-push.log`, `logs/phase-push316-seed.log`, `logs/phase-push316-harness.log`, `logs/phase-push316-cleanup.log`, `logs/phase-push316-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
