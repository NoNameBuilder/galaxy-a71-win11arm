# PUSH257 — commit+push since PUSH256

## STEP0
- HEAD (expected, actual): `602e99cc7348bc19f929ecffda51e51e50c3ee0b` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH256-AUDIT.md` (4043 B, absent vs HEAD)
  - `scripts/test-push256.py` (10260 B, absent vs HEAD)
  - `STATUS163-AUDIT.md` (43721 B, absent vs HEAD)
  - `scripts/test-status163.py` (15020 B, absent vs HEAD)
  - `RELEASE157-AUDIT.md` (29806 B, absent vs HEAD)
  - `scripts/test-release157.py` (15655 B, absent vs HEAD)
  - `HEALTH183-AUDIT.md` (21539 B, absent vs HEAD)
  - `scripts/test-health183.py` (4551 B, absent vs HEAD)
  - `ASSETS170-AUDIT.md` (22714 B, absent vs HEAD)
  - `scripts/test-assets170.py` (7912 B, absent vs HEAD)
  - `TMPIMAGE158-AUDIT.md` (22637 B, absent vs HEAD)
  - `scripts/test-tmpimage158.py` (6357 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen: `STATUS163-AUDIT.md` + `scripts/test-status163.py` absent initially, audit appeared, `scripts/test-status163.py` absent at poll0 (count 11), appeared poll1, polls 1-4 count 12 stable — 5×12s polls in `logs/phase-push257-probe.log`. Actual list governs. No ambiguity.
- Total committed blobs 204215 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze, not staged: `RELEASE180-AUDIT.md`, `scripts/test-release180.py` (2 lane files). Present lane token tree-scoped (`RELEASE180`). `STATUS164` audit+script absent at STEP0 (diff-scoped). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == freeze; no excluded, <1 MiB, 204215 B).
- Commit: `284f6d29fdc953532a21600ef5806147f109bac4`
  - Subject: `work: push256 record, status163, release157, health183, assets170, tmpimage158`
  - Parent: `602e99cc7348bc19f929ecffda51e51e50c3ee0b`
  - Diff: exactly 12 files, 204215 B, 2403 insertions, 0 deletions.
- Push: no-force, `602e99c..284f6d2 main -> main`. `git ls-remote origin HEAD` == `284f6d29fdc953532a21600ef5806147f109bac4` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push257.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane token in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 204215 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push257.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push257-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push257-run1.log`.
- Scratch `tmp/phase-push257/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push257-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH257-AUDIT.md` (this file)
- `scripts/test-push257.py`
- `logs/phase-push257-probe.log`, `logs/phase-push257-stagecheck.log`, `logs/phase-push257-seed.log`, `logs/phase-push257-run1.log`, `logs/phase-push257-cleanup.log`, `logs/phase-push257-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
