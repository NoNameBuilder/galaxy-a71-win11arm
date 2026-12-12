# PUSH281 — commit+push since PUSH280

## STEP0
- HEAD (expected, actual): `48c0dff12bbf47398384741b8a6b48fd0dbf271b` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH280-AUDIT.md` (4394 B, absent vs HEAD)
  - `scripts/test-push280.py` (10553 B, absent vs HEAD)
  - `STATUS183-AUDIT.md` (64232 B, absent vs HEAD)
  - `scripts/test-status183.py` (19391 B, absent vs HEAD)
  - `RELEASE181-AUDIT.md` (30166 B, absent vs HEAD)
  - `scripts/test-release181.py` (15711 B, absent vs HEAD)
  - `HEALTH207-AUDIT.md` (20657 B, absent vs HEAD)
  - `scripts/test-health207.py` (4342 B, absent vs HEAD)
  - `ASSETS194-AUDIT.md` (21055 B, absent vs HEAD)
  - `scripts/test-assets194.py` (6936 B, absent vs HEAD)
  - `TMPIMAGE182-AUDIT.md` (20894 B, absent vs HEAD)
  - `scripts/test-tmpimage182.py` (4483 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen in excluded lanes: polled 5×12s, candidates stable all polls, excluded lanes changed during polls (TMPIMAGE245 audit appeared poll2, TMPIMAGE245 script poll5); re-derived final list governs (`logs/phase-push281-probe.log`). Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 222814 B < 1 MiB.

## Exclusions (STEP0 final actual)
- Present on disk at STEP0 final, not staged: `ASSETS235-AUDIT.md`, `scripts/test-assets235.py`, `PITGATE40-AUDIT.md`, `scripts/test-pitgate40.py`, `RELEASE208-AUDIT.md`, `TMPIMAGE245-AUDIT.md`, `scripts/test-tmpimage245.py`, `acpi/HANGSYNTH168-AUDIT.md`, `scripts/test-hangsynth168.py` (9 lane files; 5 lanes present at STEP0 final; STATUS184 absent at STEP0 final). Present lane tokens tree-scoped (`RELEASE208`, `HANGSYNTH168`, `ASSETS235`, `TMPIMAGE245`, `PITGATE40`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 222814 B — `logs/phase-push281-stagecheck.log`, `logs/phase-push281-stagecheck2.log`).
- Commit: `b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a`
  - Subject: `work: push280 record, status183, release181, health207, assets194, tmpimage182`
  - Parent: `48c0dff12bbf47398384741b8a6b48fd0dbf271b`
  - Diff: exactly 12 files, 222814 B, 2276 insertions.
- Push: no-force, `48c0dff..b8ef0e6 main -> main`. `git ls-remote origin HEAD` == `b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a` == HEAD — `logs/phase-push281-push.log`.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push281.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 222814 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push281.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push281-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push281-run1.log`.
- Scratch `tmp/phase-push281/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push281-cleanup.log`, `logs/phase-push281-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH281-AUDIT.md` (this file)
- `scripts/test-push281.py`
- `logs/phase-push281-probe.log`, `logs/phase-push281-stagecheck.log`, `logs/phase-push281-stagecheck2.log`, `logs/phase-push281-commit.log`, `logs/phase-push281-push.log`, `logs/phase-push281-seed.log`, `logs/phase-push281-run1.log`, `logs/phase-push281-cleanup.log`, `logs/phase-push281-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
