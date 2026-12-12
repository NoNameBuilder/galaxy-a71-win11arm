# PUSH220 — commit+push since PUSH219

## STEP0
- HEAD (expected, actual): `2a64f82874cc876a5285328833c4f2f6d7e3f73a` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH219-AUDIT.md` (4260 B, absent vs HEAD)
  - `scripts/test-push219.py` (10724 B, absent vs HEAD)
  - `STATUS126-AUDIT.md` (47073 B, absent vs HEAD)
  - `scripts/test-status126.py` (16183 B, absent vs HEAD)
  - `RELEASE120-AUDIT.md` (28540 B, absent vs HEAD)
  - `scripts/test-release120.py` (15663 B, absent vs HEAD)
  - `HEALTH146-AUDIT.md` (19573 B, absent vs HEAD)
  - `scripts/test-health146.py` (4048 B, absent vs HEAD)
  - `ASSETS133-AUDIT.md` (41479 B, absent vs HEAD)
  - `scripts/test-assets133.py` (28136 B, absent vs HEAD)
  - `TMPIMAGE121-AUDIT.md` (19884 B, absent vs HEAD)
  - `scripts/test-tmpimage121.py` (4888 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes (poll0 2026-12-12T07:09:05+0200 ASSETS155 + PHONEREADY27-audit present, PHONEREADY27 script absent, STATUS130/RELEASE135/TMPIMAGE162 absent; poll1 2026-12-12T07:09:17+0200 RELEASE135-audit, TMPIMAGE162-audit and PHONEREADY27 script appeared; poll2 2026-12-12T07:09:29+0200 STATUS130-audit, RELEASE135 script and TMPIMAGE162 script appeared, `scripts/test-status130.py` absent; poll3 2026-12-12T07:09:41+0200 same as poll2), so stable freeze poll3 2026-12-12T07:09:41+0200 governs (all 12 candidate sizes/hashes unchanged across all polls, 240451 B total). Actual list governs. No ambiguity.
- Total committed blobs 240451 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll3 2026-12-12T07:09:41+0200), not staged: `STATUS130-AUDIT.md` (47815 B), `RELEASE135-AUDIT.md` (27009 B), `TMPIMAGE162-AUDIT.md` (22727 B), `PHONEREADY27-AUDIT.md` (10139 B), `ASSETS155-AUDIT.md` (52665 B), `scripts/test-release135.py` (14849 B), `scripts/test-assets155.py` (41965 B), `scripts/test-tmpimage162.py` (6771 B), `scripts/test-phoneready27.py` (10860 B) (9 files; `scripts/test-status130.py` absent at poll3; HANGSYNTH119 files absent at poll3). Present lane tokens tree-scoped (`STATUS130`, `RELEASE135`, `ASSETS155`, `TMPIMAGE162`, `PHONEREADY27`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 240451 B).
- Commit: `ef72667ca6c1926331402b69b3ece30be2c56a0f`
  - Subject: `work: push219 record, status126, release120, health146, assets133, tmpimage121`
  - Parent: `2a64f82874cc876a5285328833c4f2f6d7e3f73a`
  - Diff: exactly 12 files, 240451 B, 2749 insertions, 0 deletions.
- Push: no-force, `2a64f82..ef72667 main`. `git ls-remote origin HEAD` == `ef72667ca6c1926331402b69b3ece30be2c56a0f` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push220.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 240451 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push220.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push220-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push220-run1.log`.
- Scratch `tmp/phase-push220/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push220-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH220-AUDIT.md` (this file)
- `scripts/test-push220.py`
- `logs/phase-push220-step0.log`, `logs/phase-push220-seed.log`, `logs/phase-push220-run1.log`, `logs/phase-push220-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
