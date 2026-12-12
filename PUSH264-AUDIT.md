# PUSH264 — commit+push since PUSH263

## STEP0
- HEAD (expected, actual): `9e99e450a89a692f4df4c74cdd0f9071b978b7bf` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH263-AUDIT.md` (4163 B, absent vs HEAD)
  - `scripts/test-push263.py` (10514 B, absent vs HEAD)
  - `STATUS170-AUDIT.md` (48231 B, absent vs HEAD)
  - `scripts/test-status170.py` (17245 B, absent vs HEAD)
  - `RELEASE164-AUDIT.md` (29170 B, absent vs HEAD)
  - `scripts/test-release164.py` (15692 B, absent vs HEAD)
  - `HEALTH190-AUDIT.md` (22757 B, absent vs HEAD)
  - `scripts/test-health190.py` (5055 B, absent vs HEAD)
  - `ASSETS177-AUDIT.md` (20712 B, absent vs HEAD)
  - `scripts/test-assets177.py` (6440 B, absent vs HEAD)
  - `TMPIMAGE165-AUDIT.md` (20449 B, absent vs HEAD)
  - `scripts/test-tmpimage165.py` (4903 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes during probe (`PHONEREADY38` script appeared poll2, `STATUS171` audit grew poll1→poll2); candidates count 12 and total 205331 B stable all polls — 5×12s polls in `logs/phase-push264-probe.log`. Actual list governs. No ambiguity.
- Total committed blobs 205331 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze (poll5), not staged: `STATUS171-AUDIT.md`, `scripts/test-status171.py`, `RELEASE190-AUDIT.md`, `scripts/test-release190.py`, `ASSETS213-AUDIT.md`, `scripts/test-assets213.py`, `TMPIMAGE222-AUDIT.md`, `scripts/test-tmpimage222.py`, `PHONEREADY38-AUDIT.md`, `scripts/test-phoneready38.py` (10 lane files; 5 lanes present at freeze; `HANGSYNTH155` absent all polls). Present lane tokens tree-scoped (`STATUS171`, `RELEASE190`, `ASSETS213`, `TMPIMAGE222`, `PHONEREADY38`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == freeze; no excluded, <1 MiB, 205331 B — `logs/phase-push264-stagecheck.log`).
- Commit: `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`
  - Subject: `work: push263 record, status170, release164, health190, assets177, tmpimage165`
  - Parent: `9e99e450a89a692f4df4c74cdd0f9071b978b7bf`
  - Diff: exactly 12 files, 205331 B, 2402 insertions, 0 deletions.
- Push: no-force, `9e99e45..f84f38c main -> main`. `git ls-remote origin HEAD` == `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push264.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 205331 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push264.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push264-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push264-run1.log`.
- Scratch `tmp/phase-push264/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push264-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH264-AUDIT.md` (this file)
- `scripts/test-push264.py`
- `logs/phase-push264-probe.log`, `logs/phase-push264-stagecheck.log`, `logs/phase-push264-seed.log`, `logs/phase-push264-run1.log`, `logs/phase-push264-cleanup.log`, `logs/phase-push264-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
