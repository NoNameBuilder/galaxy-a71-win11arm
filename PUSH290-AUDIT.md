# PUSH290 — commit+push since PUSH289

## STEP0
- HEAD (expected, actual): `efb36023bb45727d245b83479d39736c3a5250cd` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH289-AUDIT.md` (4213 B, absent vs HEAD)
  - `scripts/test-push289.py` (10619 B, absent vs HEAD)
  - `STATUS191-AUDIT.md` (56268 B, absent vs HEAD)
  - `scripts/test-status191.py` (17109 B, absent vs HEAD)
  - `RELEASE190-AUDIT.md` (30370 B, absent vs HEAD)
  - `scripts/test-release190.py` (16023 B, absent vs HEAD)
  - `HEALTH216-AUDIT.md` (20683 B, absent vs HEAD)
  - `scripts/test-health216.py` (4347 B, absent vs HEAD)
  - `ASSETS203-AUDIT.md` (27669 B, absent vs HEAD)
  - `scripts/test-assets203.py` (10780 B, absent vs HEAD)
  - `TMPIMAGE191-AUDIT.md` (21409 B, absent vs HEAD)
  - `scripts/test-tmpimage191.py` (4794 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen: `RELEASE221-AUDIT.md` and `scripts/test-release221.py` absent at initial probe, present poll1 onward; `acpi/HANGSYNTH178-AUDIT.md` size changed polls1-3, `scripts/test-hangsynth178.py` appeared poll4; `STATUS192-AUDIT.md` and `scripts/test-status192.py` absent all polls; 12 candidates stable size+sha all polls1-5; polled 5×12s stability; re-derived final list governs (`logs/phase-push290-poll.log`); stagecheck disk==staged==probe. Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 224284 B < 1 MiB.

## Exclusions (STEP0 final actual)
- Present on disk at STEP0 final, not staged: `RELEASE221-AUDIT.md`, `scripts/test-release221.py`, `acpi/HANGSYNTH178-AUDIT.md`, `scripts/test-hangsynth178.py`, `ASSETS247-AUDIT.md`, `scripts/test-assets247.py`, `TMPIMAGE258-AUDIT.md`, `scripts/test-tmpimage258.py`, `STOCKSESS47-AUDIT.md`, `scripts/test-stocksess47.py` (10 lane files; 5 lanes present at STEP0 final; STATUS192 absent at STEP0 final). Present lane tokens tree-scoped (`RELEASE221`, `HANGSYNTH178`, `ASSETS247`, `TMPIMAGE258`, `STOCKSESS47`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 224284 B).
- Commit: `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`
  - Subject: `work: push289 record, status191, release190, health216, assets203, tmpimage191`
  - Parent: `efb36023bb45727d245b83479d39736c3a5250cd`
  - Diff: exactly 12 files, 224284 B, 2339 insertions.
- Push: no-force, `efb3602..c4c2eed main -> main`. `git ls-remote origin HEAD` == `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push290.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 224284 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push290.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push290-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push290-harness.log`.
- Scratch `tmp/phase-push290/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push290-cleanup.log`, `logs/phase-push290-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH290-AUDIT.md` (this file)
- `scripts/test-push290.py`
- `logs/phase-push290-poll.log`, `logs/phase-push290-seed.log`, `logs/phase-push290-harness.log`, `logs/phase-push290-cleanup.log`, `logs/phase-push290-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
