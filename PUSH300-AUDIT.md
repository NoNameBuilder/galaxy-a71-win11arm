# PUSH300 — commit+push since PUSH299

## STEP0
- HEAD (expected, actual): `5a9f9a653b970576cb4b732a6039686bdcc1090d` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH299-AUDIT.md` (4650 B, absent vs HEAD)
  - `scripts/test-push299.py` (10600 B, absent vs HEAD)
  - `STATUS201-AUDIT.md` (60023 B, absent vs HEAD)
  - `scripts/test-status201.py` (16672 B, absent vs HEAD)
  - `RELEASE200-AUDIT.md` (29675 B, absent vs HEAD)
  - `scripts/test-release200.py` (15119 B, absent vs HEAD)
  - `HEALTH226-AUDIT.md` (20241 B, absent vs HEAD)
  - `scripts/test-health226.py` (3777 B, absent vs HEAD)
  - `ASSETS213-AUDIT.md` (28624 B, absent vs HEAD)
  - `scripts/test-assets213.py` (13414 B, absent vs HEAD)
  - `TMPIMAGE201-AUDIT.md` (23100 B, absent vs HEAD)
  - `scripts/test-tmpimage201.py` (5587 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen: `STATUS201-AUDIT.md` 59705 B at first STEP0 probe, 60023 B thereafter. Polled 5x12s stability re-derive — 12 candidates stable size+sha all polls (total 231482 B stable; `logs/phase-push300-probe.log`, `logs/phase-push300-probe-poll.log`) and stagecheck (disk==staged==probe; `logs/phase-push300-stagecheck.log`). Actual list governs; no ambiguity at freeze/stagecheck. Post-STEP0 transient in excluded lanes only: `ASSETS263-AUDIT.md`, `scripts/test-assets263.py`, `acpi/HANGSYNTH187-AUDIT.md`, `scripts/test-hangsynth187.py` appeared after STEP0; STEP0 actual governs tree scoping.
- Total committed blobs 231482 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged: `RELEASE238-AUDIT.md`, `scripts/test-release238.py`, `TMPIMAGE276-AUDIT.md`, `scripts/test-tmpimage276.py`, `PHONEREADY49-AUDIT.md`, `scripts/test-phoneready49.py` (6 lane files; 3 lanes present at STEP0). Present lane tokens tree-scoped (`RELEASE238`, `TMPIMAGE276`, `PHONEREADY49`). `acpi/HANGSYNTH187-AUDIT.md`, `scripts/test-hangsynth187.py`, `ASSETS263-AUDIT.md`, `scripts/test-assets263.py` absent at STEP0, diff-scoped only (`HANGSYNTH187`, `ASSETS263` in all hard lanes). `STATUS201` is a whitelist candidate in PUSH300, not an excluded lane. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 231482 B; `logs/phase-push300-stagecheck.log`).
- Commit: `22f5a8287764be60913a0e1199ef5286bfdf9cb9`
  - Subject: `work: push299 record, status201, release200, health226, assets213, tmpimage201`
  - Parent: `5a9f9a653b970576cb4b732a6039686bdcc1090d`
  - Diff: exactly 12 files, 231482 B, 2349 insertions.
- Push: no-force, `5a9f9a6..22f5a82 main -> main`. `git ls-remote origin HEAD` == `22f5a8287764be60913a0e1199ef5286bfdf9cb9` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push300.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 231482 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push300.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push300-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push300-harness.log`.
- Scratch `tmp/phase-push300/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push300-cleanup.log`, `logs/phase-push300-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH300-AUDIT.md` (this file)
- `scripts/test-push300.py`
- `logs/phase-push300-probe.log`, `logs/phase-push300-probe-poll.log`, `logs/phase-push300-stagecheck.log`, `logs/phase-push300-seed.log`, `logs/phase-push300-harness.log`, `logs/phase-push300-cleanup.log`, `logs/phase-push300-rerun.log`, `logs/phase-push300-commit.log`, `logs/phase-push300-push.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
