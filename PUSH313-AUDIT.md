# PUSH313 — commit+push since PUSH312

## STEP0
- HEAD (expected, actual): `62d86e9520239bfe2eca67df3c2bf5b4b7cf298c` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH312-AUDIT.md` (4611 B, absent vs HEAD)
  - `scripts/test-push312.py` (10712 B, absent vs HEAD)
  - `STATUS214-AUDIT.md` (57919 B, absent vs HEAD)
  - `scripts/test-status214.py` (18134 B, absent vs HEAD)
  - `RELEASE213-AUDIT.md` (29597 B, absent vs HEAD)
  - `scripts/test-release213.py` (14943 B, absent vs HEAD)
  - `HEALTH239-AUDIT.md` (14786 B, absent vs HEAD)
  - `scripts/test-health239.py` (4567 B, absent vs HEAD)
  - `ASSETS226-AUDIT.md` (33881 B, absent vs HEAD)
  - `scripts/test-assets226.py` (17799 B, absent vs HEAD)
  - `TMPIMAGE214-AUDIT.md` (20577 B, absent vs HEAD)
  - `scripts/test-tmpimage214.py` (4090 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen: polls0-2 (5x12s poll series polls0-5) derived 10 files 155563 B (STATUS214 pair absent polls0-2); poll3 `STATUS214-AUDIT.md` 57516 B present (script absent), derived 11, total 213079 B; poll4 `scripts/test-status214.py` 18134 B appeared, derived 12, total 231213 B; poll5 `STATUS214-AUDIT.md` 57919 B (changed vs poll4), total 231616 B (`logs/phase-push313-probe-poll.log`). Immediate post-poll rechecks: recheck0 == poll5, recheck1 after 12s identical size+sha256 all 12, stable recheck0==recheck1 over 12s. Polled 5x12s stability re-derive plus immediate recheck; re-derived total governs. Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 231616 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at final STEP0 freeze recheck1, not staged: `RELEASE261-AUDIT.md`, `scripts/test-release261.py`, `acpi/HANGSYNTH201-AUDIT.md`, `ASSETS284-AUDIT.md`, `scripts/test-assets284.py`, `TMPIMAGE300-AUDIT.md`, `PHOTOREC52-AUDIT.md`, `scripts/test-photorec52.py` (8 lane files; 5 lanes present at freeze recheck1 — `scripts/test-hangsynth201.py` and `scripts/test-tmpimage300.py` absent at freeze). Present lane tokens tree-scoped (`RELEASE261`, `HANGSYNTH201`, `ASSETS284`, `TMPIMAGE300`, `PHOTOREC52`). `STATUS214` is a whitelist candidate present at final recheck in PUSH313, not an excluded lane. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (set verified before commit; staged blob sizes == recheck1, disk==staged, no excluded, <1 MiB, 231616 B; `logs/phase-push313-stagecheck.log`).
- Commit: `2dd786ee093cd00cbae83662243f9d1343ab0442`
  - Subject: `work: push312 record, status214, release213, health239, assets226, tmpimage214`
  - Parent: `62d86e9520239bfe2eca67df3c2bf5b4b7cf298c`
  - Diff: exactly 12 files, 231616 B, 2302 insertions.
- Push: no-force, `62d86e9..2dd786e main -> main`. `git ls-remote origin HEAD` == `2dd786ee093cd00cbae83662243f9d1343ab0442` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push313.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 231616 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push313.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push313-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push313-harness.log`.
- Scratch `tmp/phase-push313/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push313-cleanup.log`, `logs/phase-push313-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH313-AUDIT.md` (this file)
- `scripts/test-push313.py`
- `logs/phase-push313-probe-poll.log`, `logs/phase-push313-stagecheck.log`, `logs/phase-push313-commit.log`, `logs/phase-push313-push.log`, `logs/phase-push313-seed.log`, `logs/phase-push313-harness.log`, `logs/phase-push313-cleanup.log`, `logs/phase-push313-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
