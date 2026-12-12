# PUSH312 — commit+push since PUSH311

## STEP0
- HEAD (expected, actual): `51b5981fc18f32f29436e2dc46e14815040d69a4` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH311-AUDIT.md` (4669 B, absent vs HEAD)
  - `scripts/test-push311.py` (10762 B, absent vs HEAD)
  - `STATUS213-AUDIT.md` (58998 B, absent vs HEAD)
  - `scripts/test-status213.py` (17728 B, absent vs HEAD)
  - `RELEASE212-AUDIT.md` (29838 B, absent vs HEAD)
  - `scripts/test-release212.py` (15099 B, absent vs HEAD)
  - `HEALTH238-AUDIT.md` (15646 B, absent vs HEAD)
  - `scripts/test-health238.py` (4745 B, absent vs HEAD)
  - `ASSETS225-AUDIT.md` (32994 B, absent vs HEAD)
  - `scripts/test-assets225.py` (17375 B, absent vs HEAD)
  - `TMPIMAGE213-AUDIT.md` (20777 B, absent vs HEAD)
  - `scripts/test-tmpimage213.py` (3967 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen: polls0-4 (poll/5x12s) derived 10 files 155872 B (STATUS213 pair absent polls0-4); poll5 `STATUS213-AUDIT.md` 58704 B present (script absent), derived 11, total 214576 B (`logs/phase-push312-probe-poll.log`). Immediate post-poll rechecks: audit 58998 B, `scripts/test-status213.py` 17728 B appeared, derived 12, total 232598 B, stable recheck0==recheck1 over 12s (size+sha256 all 12). Polled 5x12s stability re-derive plus immediate recheck; re-derived total governs. Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 232598 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at final STEP0 freeze poll5, not staged: `RELEASE258-AUDIT.md`, `scripts/test-release258.py`, `acpi/HANGSYNTH199-AUDIT.md`, `scripts/test-hangsynth199.py`, `ASSETS282-AUDIT.md`, `scripts/test-assets282.py`, `TMPIMAGE297-AUDIT.md`, `scripts/test-tmpimage297.py`, `PITGATE51-AUDIT.md`, `scripts/test-pitgate51.py` (10 lane files; 5 lanes present at freeze poll5). Present lane tokens tree-scoped (`RELEASE258`, `HANGSYNTH199`, `ASSETS282`, `TMPIMAGE297`, `PITGATE51`). `STATUS213` is a whitelist candidate present at final recheck in PUSH312, not an excluded lane. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (set verified before commit; staged blob sizes == recheck, disk==staged, no excluded, <1 MiB, 232598 B; `logs/phase-push312-stagecheck.log`).
- Commit: `62d86e9520239bfe2eca67df3c2bf5b4b7cf298c`
  - Subject: `work: push311 record, status213, release212, health238, assets225, tmpimage213`
  - Parent: `51b5981fc18f32f29436e2dc46e14815040d69a4`
  - Diff: exactly 12 files, 232598 B, 2292 insertions.
- Push: no-force, `51b5981..62d86e9 main -> main`. `git ls-remote origin HEAD` == `62d86e9520239bfe2eca67df3c2bf5b4b7cf298c` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push312.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 232598 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push312.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push312-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push312-harness.log`.
- Scratch `tmp/phase-push312/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push312-cleanup.log`, `logs/phase-push312-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH312-AUDIT.md` (this file)
- `scripts/test-push312.py`
- `logs/phase-push312-probe-poll.log`, `logs/phase-push312-stagecheck.log`, `logs/phase-push312-commit.log`, `logs/phase-push312-push.log`, `logs/phase-push312-seed.log`, `logs/phase-push312-harness.log`, `logs/phase-push312-cleanup.log`, `logs/phase-push312-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
