# PUSH261 — commit+push since PUSH260

## STEP0
- HEAD (expected, actual): `fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH260-AUDIT.md` (4200 B, absent vs HEAD)
  - `scripts/test-push260.py` (10563 B, absent vs HEAD)
  - `STATUS167-AUDIT.md` (43436 B, absent vs HEAD)
  - `scripts/test-status167.py` (15500 B, absent vs HEAD)
  - `RELEASE161-AUDIT.md` (30462 B, absent vs HEAD)
  - `scripts/test-release161.py` (15980 B, absent vs HEAD)
  - `HEALTH187-AUDIT.md` (22665 B, absent vs HEAD)
  - `scripts/test-health187.py` (5026 B, absent vs HEAD)
  - `ASSETS174-AUDIT.md` (19283 B, absent vs HEAD)
  - `scripts/test-assets174.py` (5831 B, absent vs HEAD)
  - `TMPIMAGE162-AUDIT.md` (22727 B, absent vs HEAD)
  - `scripts/test-tmpimage162.py` (6771 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probes seen in excluded lanes before probe (`STATUS168` script, `TMPIMAGE218` audit+script appeared between initial check and poll1); candidates count 12 and total 202444 B stable all polls — 5×12s polls in `logs/phase-push261-probe.log`. Actual list governs. No ambiguity.
- Total committed blobs 202444 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze, not staged: `STATUS168-AUDIT.md`, `scripts/test-status168.py`, `RELEASE186-AUDIT.md`, `scripts/test-release186.py`, `acpi/HANGSYNTH152-AUDIT.md`, `scripts/test-hangsynth152.py`, `ASSETS209-AUDIT.md`, `scripts/test-assets209.py`, `TMPIMAGE218-AUDIT.md`, `scripts/test-tmpimage218.py`, `STOCKREADY40-AUDIT.md`, `scripts/test-stockready40.py` (12 lane files; all 6 lanes present at freeze). Present lane tokens tree-scoped (`STATUS168`, `RELEASE186`, `HANGSYNTH152`, `ASSETS209`, `TMPIMAGE218`, `STOCKREADY40`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == freeze; no excluded, <1 MiB, 202444 B — `logs/phase-push261-stagecheck.log`).
- Commit: `0a1a50d0490fe816f3232a587f84af70e4927d56`
  - Subject: `work: push260 record, status167, release161, health187, assets174, tmpimage162`
  - Parent: `fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466`
  - Diff: exactly 12 files, 202444 B, 2464 insertions, 0 deletions.
- Push: no-force, `fc7953c..0a1a50d main -> main`. `git ls-remote origin HEAD` == `0a1a50d0490fe816f3232a587f84af70e4927d56` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push261.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 202444 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push261.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push261-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push261-run1.log`.
- Scratch `tmp/phase-push261/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push261-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH261-AUDIT.md` (this file)
- `scripts/test-push261.py`
- `logs/phase-push261-probe.log`, `logs/phase-push261-stagecheck.log`, `logs/phase-push261-seed.log`, `logs/phase-push261-run1.log`, `logs/phase-push261-cleanup.log`, `logs/phase-push261-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
