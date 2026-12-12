# PUSH260 — commit+push since PUSH259

## STEP0
- HEAD (expected, actual): `45cb09838371c3630578f654411dc52fe5c5a62e` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH259-AUDIT.md` (4124 B, absent vs HEAD)
  - `scripts/test-push259.py` (10470 B, absent vs HEAD)
  - `STATUS166-AUDIT.md` (43548 B, absent vs HEAD)
  - `scripts/test-status166.py` (15299 B, absent vs HEAD)
  - `RELEASE160-AUDIT.md` (28028 B, absent vs HEAD)
  - `scripts/test-release160.py` (15318 B, absent vs HEAD)
  - `HEALTH186-AUDIT.md` (22523 B, absent vs HEAD)
  - `scripts/test-health186.py` (4770 B, absent vs HEAD)
  - `ASSETS173-AUDIT.md` (19334 B, absent vs HEAD)
  - `scripts/test-assets173.py` (5748 B, absent vs HEAD)
  - `TMPIMAGE161-AUDIT.md` (23050 B, absent vs HEAD)
  - `scripts/test-tmpimage161.py` (6893 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probes seen in excluded lanes (poll1 `ASSETS208` script + `HANGSYNTH151` script, poll2 `STATUS167` audit, poll3 its script, poll4 `TMPIMAGE217` audit); candidates count 12 and total 199105 B stable all polls — 5×12s polls in `logs/phase-push260-probe.log`. Actual list governs. No ambiguity.
- Total committed blobs 199105 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze, not staged: `STATUS167-AUDIT.md`, `scripts/test-status167.py`, `RELEASE184-AUDIT.md`, `scripts/test-release184.py`, `scripts/test-hangsynth151.py`, `ASSETS208-AUDIT.md`, `scripts/test-assets208.py`, `TMPIMAGE217-AUDIT.md`, `PHONEREADY37-AUDIT.md`, `scripts/test-phoneready37.py` (10 lane files; `HANGSYNTH151` audit and `TMPIMAGE217` script absent at freeze). Present lane tokens tree-scoped (`STATUS167`, `RELEASE184`, `HANGSYNTH151`, `ASSETS208`, `TMPIMAGE217`, `PHONEREADY37`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == freeze; no excluded, <1 MiB, 199105 B — `logs/phase-push260-stagecheck.log`).
- Commit: `fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466`
  - Subject: `work: push259 record, status166, release160, health186, assets173, tmpimage161`
  - Parent: `45cb09838371c3630578f654411dc52fe5c5a62e`
  - Diff: exactly 12 files, 199105 B, 2447 insertions, 0 deletions.
- Push: no-force, `45cb098..fc7953c main -> main`. `git ls-remote origin HEAD` == `fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push260.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 199105 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push260.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push260-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push260-run1.log`.
- Scratch `tmp/phase-push260/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push260-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH260-AUDIT.md` (this file)
- `scripts/test-push260.py`
- `logs/phase-push260-probe.log`, `logs/phase-push260-stagecheck.log`, `logs/phase-push260-seed.log`, `logs/phase-push260-run1.log`, `logs/phase-push260-cleanup.log`, `logs/phase-push260-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
