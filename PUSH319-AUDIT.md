# PUSH319 — commit+push since PUSH318

## STEP0
- HEAD (expected, actual): `897e79cd00d160359fec77611728cadb8a8714a5` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 10 files (10 absent vs HEAD):
  - `PUSH318-AUDIT.md` (4390 B, absent vs HEAD)
  - `scripts/test-push318.py` (10363 B, absent vs HEAD)
  - `RELEASE219-AUDIT.md` (29094 B, absent vs HEAD)
  - `scripts/test-release219.py` (14756 B, absent vs HEAD)
  - `HEALTH245-AUDIT.md` (16984 B, absent vs HEAD)
  - `scripts/test-health245.py` (5365 B, absent vs HEAD)
  - `ASSETS232-AUDIT.md` (34986 B, absent vs HEAD)
  - `scripts/test-assets232.py` (18753 B, absent vs HEAD)
  - `TMPIMAGE220-AUDIT.md` (20349 B, absent vs HEAD)
  - `scripts/test-tmpimage220.py` (3910 B, absent vs HEAD)
- Candidates checked: 12 expected, 10 derived. `STATUS220-AUDIT.md` + `scripts/test-status220.py` missing at all probes, not derived. Transient probe seen: excluded lanes appeared/changed during initial probe (RELEASE271 script at probe1, TMPIMAGE309 audit at probe2, HANGSYNTH206 audit 70089→65702→65635 B, ASSETS293 at probe3, ASSETS293/TMPIMAGE309 scripts at probe4, tracked `STATUS219-AUDIT.md` 60487→57674 B at probe5); polled 5×12s stability (`logs/phase-push319-transient-poll.log`), candidates stable 6/6 probes, re-derived 10/10 (disk==staged sha256 all 10 at freeze; `logs/phase-push319-stagecheck.log`). Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 158950 B < 1 MiB.

## Exclusions (re-derived STEP0 actual)
- Present on disk at re-derived STEP0, not staged: `RELEASE271-AUDIT.md`, `scripts/test-release271.py`, `acpi/HANGSYNTH206-AUDIT.md`, `scripts/test-hangsynth206.py`, `ASSETS293-AUDIT.md`, `scripts/test-assets293.py`, `TMPIMAGE309-AUDIT.md`, `scripts/test-tmpimage309.py`, `DEVSESS56-AUDIT.md`, `scripts/test-devsess56.py` (10 lane files; 5 lanes present at re-derived STEP0). Present lane tokens tree-scoped (`RELEASE271`, `HANGSYNTH206`, `ASSETS293`, `TMPIMAGE309`, `DEVSESS56`). `STATUS219` already in HEAD tree via PUSH318, so diff-scoped only, not tree-scoped. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <10 derived whitelist>` only. Staged set == STEP0 whitelist (set verified before commit; staged blob sizes+sha256 == disk, no excluded, <1 MiB, 158950 B; `logs/phase-push319-stagecheck.log`).
- Commit: `48c32e66559a0783056b7e75e84bec406b473792`
  - Subject: `work: push318 record, status220, release219, health245, assets232, tmpimage220`
  - Parent: `897e79cd00d160359fec77611728cadb8a8714a5`
  - Diff: exactly 10 files, 158950 B, 1598 insertions.
- Push: no-force, `897e79c..48c32e6 main -> main`. `git ls-remote origin HEAD` == `48c32e66559a0783056b7e75e84bec406b473792` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push319.py` (stdlib only): whitelist in commit/HEAD tree 10/10, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 158950 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push319.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push319-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push319-harness.log`.
- Scratch `tmp/phase-push319/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push319-cleanup.log`, `logs/phase-push319-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH319-AUDIT.md` (this file)
- `scripts/test-push319.py`
- `logs/phase-push319-transient-poll.log`, `logs/phase-push319-stagecheck.log`, `logs/phase-push319-commit.log`, `logs/phase-push319-push.log`, `logs/phase-push319-seed.log`, `logs/phase-push319-harness.log`, `logs/phase-push319-cleanup.log`, `logs/phase-push319-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
