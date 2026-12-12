# PUSH258 — commit+push since PUSH257

## STEP0
- HEAD (expected, actual): `284f6d29fdc953532a21600ef5806147f109bac4` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH257-AUDIT.md` (3848 B, absent vs HEAD)
  - `scripts/test-push257.py` (10025 B, absent vs HEAD)
  - `STATUS164-AUDIT.md` (43410 B, absent vs HEAD)
  - `scripts/test-status164.py` (15508 B, absent vs HEAD)
  - `RELEASE158-AUDIT.md` (29112 B, absent vs HEAD)
  - `scripts/test-release158.py` (15430 B, absent vs HEAD)
  - `HEALTH184-AUDIT.md` (21358 B, absent vs HEAD)
  - `scripts/test-health184.py` (4500 B, absent vs HEAD)
  - `ASSETS171-AUDIT.md` (24043 B, absent vs HEAD)
  - `scripts/test-assets171.py` (8497 B, absent vs HEAD)
  - `TMPIMAGE159-AUDIT.md` (22682 B, absent vs HEAD)
  - `scripts/test-tmpimage159.py` (6512 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probes seen in excluded lanes (initially partial `HANGSYNTH149`/`ASSETS205`/`PITGATE34`, then `RELEASE182`/`TMPIMAGE214`/`PITGATE34` script, `STATUS165` audit at poll3); candidates count 12 and total 204925 B stable all polls — 5×12s polls in `logs/phase-push258-probe.log`. Actual list governs. No ambiguity.
- Total committed blobs 204925 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze, not staged: `STATUS165-AUDIT.md`, `RELEASE182-AUDIT.md`, `scripts/test-release182.py`, `scripts/test-hangsynth149.py`, `ASSETS205-AUDIT.md`, `scripts/test-assets205.py`, `TMPIMAGE214-AUDIT.md`, `scripts/test-tmpimage214.py`, `PITGATE34-AUDIT.md`, `scripts/test-pitgate34.py` (10 lane files; `STATUS165` script and `HANGSYNTH149` audit absent at freeze). Present lane tokens tree-scoped (`STATUS165`, `RELEASE182`, `HANGSYNTH149`, `ASSETS205`, `TMPIMAGE214`, `PITGATE34`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == freeze; no excluded, <1 MiB, 204925 B).
- Commit: `15b63f7062dd51c688103bc94a31935d64574298`
  - Subject: `work: push257 record, status164, release158, health184, assets171, tmpimage159`
  - Parent: `284f6d29fdc953532a21600ef5806147f109bac4`
  - Diff: exactly 12 files, 204925 B, 2427 insertions, 0 deletions.
- Push: no-force, `284f6d2..15b63f7 main -> main`. `git ls-remote origin HEAD` == `15b63f7062dd51c688103bc94a31935d64574298` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push258.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 204925 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push258.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push258-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push258-run1.log`.
- Scratch `tmp/phase-push258/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push258-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH258-AUDIT.md` (this file)
- `scripts/test-push258.py`
- `logs/phase-push258-probe.log`, `logs/phase-push258-stagecheck.log`, `logs/phase-push258-seed.log`, `logs/phase-push258-run1.log`, `logs/phase-push258-cleanup.log`, `logs/phase-push258-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
