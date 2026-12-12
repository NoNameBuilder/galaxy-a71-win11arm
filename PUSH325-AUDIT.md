# PUSH325 — commit+push since PUSH324

## STEP0
- HEAD (expected, actual): `ae218326a120ab0f988219b8033d9b9945cfd6e2` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 13 files (12 absent vs HEAD, 1 modified vs HEAD):
  - `PUSH324-AUDIT.md` (4577 B, absent vs HEAD)
  - `scripts/test-push324.py` (10558 B, absent vs HEAD)
  - `STATUS224-AUDIT.md` (61818 B, absent vs HEAD)
  - `scripts/test-status224.py` (17463 B, absent vs HEAD)
  - `RELEASE225-AUDIT.md` (31120 B, absent vs HEAD)
  - `scripts/test-release225.py` (14473 B, absent vs HEAD)
  - `HEALTH251-AUDIT.md` (15475 B, absent vs HEAD)
  - `scripts/test-health251.py` (4671 B, absent vs HEAD)
  - `ASSETS238-AUDIT.md` (36517 B, absent vs HEAD)
  - `scripts/test-assets238.py` (24517 B, absent vs HEAD)
  - `TMPIMAGE226-AUDIT.md` (21161 B, absent vs HEAD)
  - `scripts/test-tmpimage226.py` (4202 B, absent vs HEAD)
  - `scripts/check-acpi.py` (59858 B, modified vs HEAD; FUZZFIX1 lane, includable per STEP0 rule — actual list governs)
- Candidates checked: 13 expected (12 named + `scripts/check-acpi.py`), 13 derived. Transient probe seen: `STATUS224-AUDIT.md` changed 61787 B -> 61818 B between early probes, `scripts/check-acpi.py` changed 58891 B (sha256 old pin `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`) -> 59858 B (sha256 `6d9324b99e205fc409ffd11a3069036d73afcfbfae326755e674e4143f57c057`) during polling, and excluded lanes `RELEASE281`/`ASSETS302`/`TMPIMAGE321`/`HANGSYNTH213`/`FUZZFIX1` appeared during polling; polled ≤5×12 s (candidate hashes/sizes identical across POLL1-POLL5, HEAD unchanged), then re-derived (`logs/phase-push325-step0.log`, `logs/phase-push325-poll.log`, `logs/phase-push325-step0-final.log`). Candidates stable after poll; disk==staged sha256 all 13 at freeze (`logs/phase-push325-stagecheck.log`). Actual list governs; no ambiguity.
- Total committed blobs 306410 B < 1 MiB (246552 B absent files + 59858 B `scripts/check-acpi.py`).

## Exclusions (re-derived STEP0 actual)
- Present on disk at re-derived STEP0, not staged: `RELEASE281-AUDIT.md`, `scripts/test-release281.py`, `ASSETS302-AUDIT.md`, `scripts/test-assets302.py`, `TMPIMAGE321-AUDIT.md`, `scripts/test-tmpimage321.py`, `acpi/HANGSYNTH213-AUDIT.md`, `scripts/test-hangsynth213.py`, `FUZZFIX1-AUDIT.md` (`scripts/test-fuzzfix1.py` absent at STEP0) (9 lane files; 5 lanes present at re-derived STEP0). Present lane tokens tree-scoped (`RELEASE281`, `ASSETS302`, `TMPIMAGE321`, `HANGSYNTH213`, `FUZZFIX1`). All 5 hard lanes diff-scoped. `STATUS224` pair is a whitelist candidate in this commit (actual list governs), not an excluded lane. FUZZFIX1 lane files themselves not staged; its `scripts/check-acpi.py` modification is STEP0-derived and included (actual list governs). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <13 derived whitelist>` only. Staged set == STEP0 whitelist (set verified before commit; staged blob sizes+sha256 == disk, no excluded, <1 MiB, 306410 B; `logs/phase-push325-stagecheck.log`).
- Commit: `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2`
  - Subject: `work: push324 record, status224, release225, health251, assets238, tmpimage226`
  - Parent: `ae218326a120ab0f988219b8033d9b9945cfd6e2`
  - Diff: exactly 13 files, 306410 B, 2319 insertions, 10 deletions.
- Push: no-force, `ae21832..a0f01ec main -> main`. `git ls-remote origin HEAD` == `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `6d9324b99e205fc409ffd11a3069036d73afcfbfae326755e674e4143f57c057` (FUZZFIX1 supersession of old pin `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`; new live sha at STEP0)
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push325.py` (stdlib only): whitelist in commit/HEAD tree 13/13, show/diff == whitelist, pinned sha256 (HEAD+commit, checker = FUZZFIX1-superseding live sha), exclusions absent (present-lane tokens in COMMIT tree, excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 306410 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push325.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push325-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push325-harness.log`.
- Scratch `tmp/phase-push325/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push325-cleanup.log`, `logs/phase-push325-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH325-AUDIT.md` (this file)
- `scripts/test-push325.py`
- `logs/phase-push325-step0.log`, `logs/phase-push325-poll.log`, `logs/phase-push325-step0-final.log`, `logs/phase-push325-stagecheck.log`, `logs/phase-push325-commit.log`, `logs/phase-push325-push.log`, `logs/phase-push325-seed.log`, `logs/phase-push325-harness.log`, `logs/phase-push325-cleanup.log`, `logs/phase-push325-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
