# PUSH270 — commit+push since PUSH269

## STEP0
- HEAD (expected, actual): `45a46e7e0153881456d57857bda42b5ddef50dfe` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 11 files (10 absent vs HEAD, 1 modified tracked):
  - `PUSH269-AUDIT.md` (4636 B, absent vs HEAD)
  - `scripts/test-push269.py` (10859 B, absent vs HEAD)
  - `scripts/test-status174.py` (18593 B, modified vs HEAD)
  - `RELEASE170-AUDIT.md` (30328 B, absent vs HEAD)
  - `scripts/test-release170.py` (15912 B, absent vs HEAD)
  - `HEALTH196-AUDIT.md` (23861 B, absent vs HEAD)
  - `scripts/test-health196.py` (5856 B, absent vs HEAD)
  - `ASSETS183-AUDIT.md` (22253 B, absent vs HEAD)
  - `scripts/test-assets183.py` (7471 B, absent vs HEAD)
  - `TMPIMAGE171-AUDIT.md` (20731 B, absent vs HEAD)
  - `scripts/test-tmpimage171.py` (4903 B, absent vs HEAD)
- Not derived: `STATUS174-AUDIT.md` (52059 B, present on disk but identical to HEAD).
- Candidates checked: 12 expected candidates, 11 derived. Transient probe seen (first check excluded lanes absent, then `STATUS175`/`HANGSYNTH159`/`ASSETS218`/`PITGATE37` present on disk; poll4 `TMPIMAGE230-AUDIT.md` appeared as excluded lane). Re-derive polls1-5 (5×12s): derived 11 stable at poll sizes, hashes stable. Actual list governs; no ambiguity at freeze/stagecheck — `logs/phase-push270-probe.log`.
- Total committed blobs 165403 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze (poll5), not staged: `STATUS175-AUDIT.md`, `scripts/test-status175.py`, `acpi/HANGSYNTH159-AUDIT.md`, `scripts/test-hangsynth159.py`, `ASSETS218-AUDIT.md`, `scripts/test-assets218.py`, `TMPIMAGE230-AUDIT.md`, `PITGATE37-AUDIT.md`, `scripts/test-pitgate37.py` (9 lane files; 5 lanes present at freeze; `scripts/test-tmpimage230.py` and `RELEASE196` pair absent poll5). Present lane tokens tree-scoped (`STATUS175`, `HANGSYNTH159`, `ASSETS218`, `TMPIMAGE230`, `PITGATE37`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <11 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == freeze/stagecheck, disk==staged, no excluded, <1 MiB, 165403 B — `logs/phase-push270-stagecheck.log`).
- Commit: `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502`
  - Subject: `work: push269 record, status174, release170, health196, assets183, tmpimage171`
  - Parent: `45a46e7e0153881456d57857bda42b5ddef50dfe`
  - Diff: exactly 11 files, 165403 B, 1824 insertions, 2 deletions.
- Push: no-force, `45a46e7..cc7d3b7 main -> main`. `git ls-remote origin HEAD` == `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push270.py` (stdlib only): whitelist in commit/HEAD tree 11/11, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 165403 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push270.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push270-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push270-run1.log`.
- Scratch `tmp/phase-push270/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push270-cleanup.log`, `logs/phase-push270-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH270-AUDIT.md` (this file)
- `scripts/test-push270.py`
- `logs/phase-push270-probe.log`, `logs/phase-push270-stagecheck.log`, `logs/phase-push270-seed.log`, `logs/phase-push270-run1.log`, `logs/phase-push270-cleanup.log`, `logs/phase-push270-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
