# PUSH324 — commit+push since PUSH323

## STEP0
- HEAD (expected, actual): `7e180a82417c24bff539a6f5d1c60d70e83d09c8` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH323-AUDIT.md` (4464 B, absent vs HEAD)
  - `scripts/test-push323.py` (10471 B, absent vs HEAD)
  - `STATUS223-AUDIT.md` (61671 B, absent vs HEAD)
  - `scripts/test-status223.py` (17362 B, absent vs HEAD)
  - `RELEASE224-AUDIT.md` (29609 B, absent vs HEAD)
  - `scripts/test-release224.py` (14375 B, absent vs HEAD)
  - `HEALTH250-AUDIT.md` (15899 B, absent vs HEAD)
  - `scripts/test-health250.py` (4741 B, absent vs HEAD)
  - `ASSETS237-AUDIT.md` (41507 B, absent vs HEAD)
  - `scripts/test-assets237.py` (26427 B, absent vs HEAD)
  - `TMPIMAGE225-AUDIT.md` (21207 B, absent vs HEAD)
  - `scripts/test-tmpimage225.py` (4075 B, absent vs HEAD)
- Candidates checked: 12 expected, 12 derived. Transient probe seen: `STATUS223-AUDIT.md` changed 57043 B -> 60831 B -> 61671 B (`scripts/test-status223.py` 16764 B -> 17362 B) between early probes, and excluded lanes `HANGSYNTH212`/`FUZZ1` appeared during polling; polled ≤5×12 s (candidate hashes/sizes identical across POLL1-POLL5, HEAD unchanged), then re-derived (`logs/phase-push324-poll.log`). Candidates stable after poll; disk==staged sha256 all 12 at freeze (`logs/phase-push324-stagecheck.log`). Actual list governs; no ambiguity.
- Total committed blobs 251808 B < 1 MiB.

## Exclusions (re-derived STEP0 actual)
- Present on disk at re-derived STEP0, not staged: `RELEASE278-AUDIT.md`, `scripts/test-release278.py`, `ASSETS300-AUDIT.md`, `scripts/test-assets300.py`, `TMPIMAGE318-AUDIT.md`, `scripts/test-tmpimage318.py`, `acpi/HANGSYNTH212-AUDIT.md`, `scripts/test-hangsynth212.py`, `FUZZ1-AUDIT.md`, `scripts/test-fuzz1.py` (10 lane files; 5 lanes present at re-derived STEP0). Present lane tokens tree-scoped (`RELEASE278`, `ASSETS300`, `TMPIMAGE318`, `HANGSYNTH212`, `FUZZ1`). All 5 hard lanes diff-scoped. `STATUS223` pair is a whitelist candidate in this commit (actual list governs), not an excluded lane. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (set verified before commit; staged blob sizes+sha256 == disk, no excluded, <1 MiB, 251808 B; `logs/phase-push324-stagecheck.log`).
- Commit: `ae218326a120ab0f988219b8033d9b9945cfd6e2`
  - Subject: `work: push323 record, status223, release224, health250, assets237, tmpimage225`
  - Parent: `7e180a82417c24bff539a6f5d1c60d70e83d09c8`
  - Diff: exactly 12 files, 251808 B, 2318 insertions, 0 deletions.
- Push: no-force, `7e180a8..ae21832 main -> main`. `git ls-remote origin HEAD` == `ae218326a120ab0f988219b8033d9b9945cfd6e2` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push324.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 251808 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push324.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push324-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push324-harness.log`.
- Scratch `tmp/phase-push324/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push324-cleanup.log`, `logs/phase-push324-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH324-AUDIT.md` (this file)
- `scripts/test-push324.py`
- `logs/phase-push324-poll.log`, `logs/phase-push324-stagecheck.log`, `logs/phase-push324-commit.log`, `logs/phase-push324-push.log`, `logs/phase-push324-seed.log`, `logs/phase-push324-harness.log`, `logs/phase-push324-cleanup.log`, `logs/phase-push324-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
