# PUSH262 — commit+push since PUSH261

## STEP0
- HEAD (expected, actual): `0a1a50d0490fe816f3232a587f84af70e4927d56` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH261-AUDIT.md` (4210 B, absent vs HEAD)
  - `scripts/test-push261.py` (10577 B, absent vs HEAD)
  - `STATUS168-AUDIT.md` (44903 B, absent vs HEAD)
  - `scripts/test-status168.py` (15693 B, absent vs HEAD)
  - `RELEASE162-AUDIT.md` (29802 B, absent vs HEAD)
  - `scripts/test-release162.py` (15811 B, absent vs HEAD)
  - `HEALTH188-AUDIT.md` (22955 B, absent vs HEAD)
  - `scripts/test-health188.py` (5301 B, absent vs HEAD)
  - `ASSETS175-AUDIT.md` (19258 B, absent vs HEAD)
  - `scripts/test-assets175.py` (5916 B, absent vs HEAD)
  - `TMPIMAGE163-AUDIT.md` (23246 B, absent vs HEAD)
  - `scripts/test-tmpimage163.py` (7036 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probes seen in excluded lanes before probe (`TMPIMAGE220` audit appeared poll2, script poll5); candidates count 12 and total 204708 B stable all polls — 5×12s polls in `logs/phase-push262-probe.log`. Actual list governs. No ambiguity.
- Total committed blobs 204708 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze, not staged: `STATUS169-AUDIT.md`, `scripts/test-status169.py`, `RELEASE187-AUDIT.md`, `scripts/test-release187.py`, `acpi/HANGSYNTH153-AUDIT.md`, `scripts/test-hangsynth153.py`, `TMPIMAGE220-AUDIT.md`, `scripts/test-tmpimage220.py`, `PITGATE35-AUDIT.md`, `scripts/test-pitgate35.py` (10 lane files; 5 lanes present at freeze; `ASSETS211` absent audit+script at freeze). Present lane tokens tree-scoped (`STATUS169`, `RELEASE187`, `HANGSYNTH153`, `TMPIMAGE220`, `PITGATE35`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == freeze; no excluded, <1 MiB, 204708 B — `logs/phase-push262-stagecheck.log`).
- Commit: `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1`
  - Subject: `work: push261 record, status168, release162, health188, assets175, tmpimage163`
  - Parent: `0a1a50d0490fe816f3232a587f84af70e4927d56`
  - Diff: exactly 12 files, 204708 B, 2497 insertions, 0 deletions.
- Push: no-force, `0a1a50d..c2f0b33 main -> main`. `git ls-remote origin HEAD` == `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push262.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 204708 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push262.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push262-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push262-run1.log`.
- Scratch `tmp/phase-push262/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push262-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH262-AUDIT.md` (this file)
- `scripts/test-push262.py`
- `logs/phase-push262-probe.log`, `logs/phase-push262-stagecheck.log`, `logs/phase-push262-seed.log`, `logs/phase-push262-run1.log`, `logs/phase-push262-cleanup.log`, `logs/phase-push262-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
