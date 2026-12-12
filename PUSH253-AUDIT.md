# PUSH253 — commit+push since PUSH252

## STEP0
- HEAD (expected, actual): `8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH252-AUDIT.md` (4170 B, absent vs HEAD)
  - `scripts/test-push252.py` (10463 B, absent vs HEAD)
  - `STATUS159-AUDIT.md` (51102 B, absent vs HEAD)
  - `scripts/test-status159.py` (16205 B, absent vs HEAD)
  - `RELEASE153-AUDIT.md` (29620 B, absent vs HEAD)
  - `scripts/test-release153.py` (15254 B, absent vs HEAD)
  - `HEALTH179-AUDIT.md` (20183 B, absent vs HEAD)
  - `scripts/test-health179.py` (4142 B, absent vs HEAD)
  - `ASSETS166-AUDIT.md` (19013 B, absent vs HEAD)
  - `scripts/test-assets166.py` (6239 B, absent vs HEAD)
  - `TMPIMAGE154-AUDIT.md` (22399 B, absent vs HEAD)
  - `scripts/test-tmpimage154.py` (5854 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen: none, no polls needed. Actual list governs. No ambiguity.
- Total committed blobs 204644 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged: `RELEASE176-AUDIT.md`, `scripts/test-release176.py`, `ASSETS200-AUDIT.md`, `scripts/test-assets200.py`, `TMPIMAGE206-AUDIT.md`, `scripts/test-tmpimage206.py`, `STOCKREADY38-AUDIT.md`, `scripts/test-stockready38.py` (8 lane files). Present lane tokens tree-scoped (`RELEASE176`, `ASSETS200`, `TMPIMAGE206`, `STOCKREADY38`). `STATUS160`/`HANGSYNTH146` audit+script absent at STEP0 (only logs hits). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == freeze; no excluded, <1 MiB, 204644 B).
- Commit: `8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4`
  - Subject: `work: push252 record, status159, release153, health179, assets166, tmpimage154`
  - Parent: `8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e`
  - Diff: exactly 12 files, 204644 B, 2368 insertions, 0 deletions.
- Push: no-force, `8cedc7c..8c4651f main -> main`. `git ls-remote origin HEAD` == `8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push253.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 204644 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push253.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push253-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push253-run1.log`.
- Scratch `tmp/phase-push253/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push253-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH253-AUDIT.md` (this file)
- `scripts/test-push253.py`
- `logs/phase-push253-probe.log`, `logs/phase-push253-stagecheck.log`, `logs/phase-push253-seed.log`, `logs/phase-push253-run1.log`, `logs/phase-push253-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
