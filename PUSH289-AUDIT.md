# PUSH289 — commit+push since PUSH288

## STEP0
- HEAD (expected, actual): `90108f5aabf8acbd276bb27956e3c9510a58f085` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 10 files (10 absent vs HEAD):
  - `PUSH288-AUDIT.md` (4435 B, absent vs HEAD)
  - `scripts/test-push288.py` (10752 B, absent vs HEAD)
  - `RELEASE189-AUDIT.md` (30344 B, absent vs HEAD)
  - `scripts/test-release189.py` (16023 B, absent vs HEAD)
  - `HEALTH215-AUDIT.md` (19866 B, absent vs HEAD)
  - `scripts/test-health215.py` (4166 B, absent vs HEAD)
  - `ASSETS202-AUDIT.md` (26807 B, absent vs HEAD)
  - `scripts/test-assets202.py` (10760 B, absent vs HEAD)
  - `TMPIMAGE190-AUDIT.md` (20964 B, absent vs HEAD)
  - `scripts/test-tmpimage190.py` (4669 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 10 derived (`STATUS191-AUDIT.md` and `scripts/test-status191.py` absent at STEP0 final, not included). Transient probe seen: `STATUS191-AUDIT.md` and `scripts/test-status191.py` absent polls1-6; `PHONEREADY45-AUDIT.md` and `RELEASE219-AUDIT.md` present poll1, `ASSETS246-AUDIT.md`, `TMPIMAGE257-AUDIT.md`, `acpi/HANGSYNTH177-AUDIT.md` appeared poll3; other 10 candidates stable size+sha all polls1-6; polled 5×12s + freeze polls5-6 stability checks; re-derived final list governs (`logs/phase-push289-poll.log`); stagecheck disk==staged==probe. Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 148786 B < 1 MiB.

## Exclusions (STEP0 final actual)
- Present on disk at STEP0 final, not staged: `RELEASE219-AUDIT.md`, `acpi/HANGSYNTH177-AUDIT.md`, `ASSETS246-AUDIT.md`, `TMPIMAGE257-AUDIT.md`, `PHONEREADY45-AUDIT.md` (5 lane files; 5 lanes present at STEP0 final; STATUS192 absent at STEP0 final, STATUS191 absent at STEP0 final). Present lane tokens tree-scoped (`RELEASE219`, `HANGSYNTH177`, `ASSETS246`, `TMPIMAGE257`, `PHONEREADY45`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <10 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 148786 B).
- Commit: `efb36023bb45727d245b83479d39736c3a5250cd`
  - Subject: `work: push288 record, status191, release189, health215, assets202, tmpimage190`
  - Parent: `90108f5aabf8acbd276bb27956e3c9510a58f085`
  - Diff: exactly 10 files, 148786 B, 1695 insertions.
- Push: no-force, `90108f5..efb3602 main -> main`. `git ls-remote origin HEAD` == `efb36023bb45727d245b83479d39736c3a5250cd` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push289.py` (stdlib only): whitelist in commit/HEAD tree 10/10, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 148786 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push289.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push289-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push289-harness.log`.
- Scratch `tmp/phase-push289/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push289-cleanup.log`, `logs/phase-push289-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH289-AUDIT.md` (this file)
- `scripts/test-push289.py`
- `logs/phase-push289-poll.log`, `logs/phase-push289-seed.log`, `logs/phase-push289-harness.log`, `logs/phase-push289-cleanup.log`, `logs/phase-push289-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
