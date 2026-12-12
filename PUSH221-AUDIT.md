# PUSH221 — commit+push since PUSH220

## STEP0
- HEAD (expected, actual): `ef72667ca6c1926331402b69b3ece30be2c56a0f` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH220-AUDIT.md` (4466 B, absent vs HEAD)
  - `scripts/test-push220.py` (10811 B, absent vs HEAD)
  - `STATUS127-AUDIT.md` (50861 B, absent vs HEAD)
  - `scripts/test-status127.py` (16628 B, absent vs HEAD)
  - `RELEASE121-AUDIT.md` (28826 B, absent vs HEAD)
  - `scripts/test-release121.py` (15784 B, absent vs HEAD)
  - `HEALTH147-AUDIT.md` (18102 B, absent vs HEAD)
  - `scripts/test-health147.py` (4676 B, absent vs HEAD)
  - `ASSETS134-AUDIT.md` (42573 B, absent vs HEAD)
  - `scripts/test-assets134.py` (28936 B, absent vs HEAD)
  - `TMPIMAGE122-AUDIT.md` (19651 B, absent vs HEAD)
  - `scripts/test-tmpimage122.py` (4839 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes (poll0 2026-12-12T07:11:44+0200 `STATUS131-AUDIT.md` present, `scripts/test-status131.py` absent, `ASSETS157` absent, `RELEASE136`/`TMPIMAGE163`/`STOCKREADY30` both present, `scripts/test-hangsynth119.py` present; poll1 2026-12-12T07:11:46+0200 same as poll0; poll2 2026-12-12T07:11:58+0200 `ASSETS157-AUDIT.md`+script appeared; poll3 2026-12-12T07:12:10+0200 `scripts/test-status131.py` appeared; poll4 2026-12-12T07:12:22+0200 `STATUS131-AUDIT.md` 48476->48587 B; poll5 2026-12-12T07:12:34+0200 identical to poll4), so stable freeze poll5 2026-12-12T07:12:34+0200 governs (all 12 candidate sizes/hashes unchanged across all polls, 246153 B total). Actual list governs. No ambiguity.
- Total committed blobs 246153 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll5 2026-12-12T07:12:34+0200), not staged: `STATUS131-AUDIT.md` (48587 B), `scripts/test-status131.py` (16610 B), `RELEASE136-AUDIT.md` (27084 B), `scripts/test-release136.py` (14956 B), `scripts/test-hangsynth119.py` (14159 B), `ASSETS157-AUDIT.md` (55169 B), `scripts/test-assets157.py` (43899 B), `TMPIMAGE163-AUDIT.md` (23246 B), `scripts/test-tmpimage163.py` (7036 B), `STOCKREADY30-AUDIT.md` (10160 B), `scripts/test-stockready30.py` (9648 B) (11 files; `HANGSYNTH119-AUDIT.md` absent at poll5). Present lane tokens tree-scoped (`STATUS131`, `RELEASE136`, `HANGSYNTH119`, `ASSETS157`, `TMPIMAGE163`, `STOCKREADY30`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 246153 B).
- Commit: `e4a84422b318396791844ca5145c050a64f6d06d`
  - Subject: `work: push220 record, status127, release121, health147, assets134, tmpimage122`
  - Parent: `ef72667ca6c1926331402b69b3ece30be2c56a0f`
  - Diff: exactly 12 files, 246153 B, 2803 insertions, 0 deletions.
- Push: no-force, `ef72667..e4a8442 main`. `git ls-remote origin HEAD` == `e4a84422b318396791844ca5145c050a64f6d06d` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push221.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 246153 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push221.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push221-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push221-run1.log`.
- Scratch `tmp/phase-push221/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push221-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH221-AUDIT.md` (this file)
- `scripts/test-push221.py`
- `logs/phase-push221-step0.log`, `logs/phase-push221-seed.log`, `logs/phase-push221-run1.log`, `logs/phase-push221-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
