# PUSH217 — commit+push since PUSH216

## STEP0
- HEAD (expected, actual): `15978e1ad645d28ea456b66d77dfd1746214739e` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH216-AUDIT.md` (4977 B, absent vs HEAD)
  - `scripts/test-push216.py` (11194 B, absent vs HEAD)
  - `STATUS123-AUDIT.md` (50612 B, absent vs HEAD)
  - `scripts/test-status123.py` (17904 B, absent vs HEAD)
  - `RELEASE117-AUDIT.md` (27918 B, absent vs HEAD)
  - `scripts/test-release117.py` (15066 B, absent vs HEAD)
  - `HEALTH143-AUDIT.md` (14893 B, absent vs HEAD)
  - `scripts/test-health143.py` (3545 B, absent vs HEAD)
  - `ASSETS130-AUDIT.md` (39668 B, absent vs HEAD)
  - `scripts/test-assets130.py` (21798 B, absent vs HEAD)
  - `TMPIMAGE118-AUDIT.md` (19018 B, absent vs HEAD)
  - `scripts/test-tmpimage118.py` (4602 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes (poll0 2026-12-12T07:01:07+0200 TMPIMAGE157 absent, 8 excluded files present; poll1 2026-12-12T07:01:19+0200 `TMPIMAGE157-AUDIT.md` 22285 B and `scripts/test-tmpimage157.py` 6150 B appeared, STATUS127 still absent; poll2 2026-12-12T07:01:31+0200 same; poll3 2026-12-12T07:01:44+0200 same; poll4 2026-12-12T07:01:56+0200 identical candidates+excluded), so stable freeze poll4 2026-12-12T07:01:56+0200 governs (all 12 candidate sizes unchanged across all polls, hashes unchanged poll0–poll2, 231195 B total). Actual list governs. No ambiguity.
- Total committed blobs 231195 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll4 2026-12-12T07:01:56+0200), not staged: `ASSETS151-AUDIT.md` (47899 B), `PHONEREADY26-AUDIT.md` (10101 B), `RELEASE130-AUDIT.md` (30623 B), `TMPIMAGE157-AUDIT.md` (22285 B), `acpi/HANGSYNTH115-AUDIT.md` (67930 B), `scripts/test-assets151.py` (38543 B), `scripts/test-hangsynth115.py` (12040 B), `scripts/test-phoneready26.py` (10742 B), `scripts/test-release130.py` (18583 B), `scripts/test-tmpimage157.py` (6150 B). Tree-scoped tokens are only these present lanes (`RELEASE130`, `HANGSYNTH115`, `ASSETS151`, `TMPIMAGE157`, `PHONEREADY26`); `STATUS127` absent at freeze, so diff-scoped only. Root `HANGSYNTH115-AUDIT.md` absent at freeze, `acpi/HANGSYNTH115-AUDIT.md` present, so lane token tree-scoped. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 231195 B).
- Commit: `e276c21e949809d542cccb3b30e7c306f558fbc9`
  - Subject: `work: push216 record, status123, release117, health143, assets130, tmpimage118`
  - Parent: `15978e1ad645d28ea456b66d77dfd1746214739e`
  - Diff: exactly 12 files, 231195 B, 2836 insertions, 0 deletions.
- Push: no-force, `15978e1..e276c21 main`. `git ls-remote origin HEAD` == `e276c21e949809d542cccb3b30e7c306f558fbc9` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push217.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes incl. `STATUS127`/`HANGSYNTH115` + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 231195 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push217.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push217-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push217-run1.log`.
- Scratch `tmp/phase-push217/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push217-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH217-AUDIT.md` (this file)
- `scripts/test-push217.py`
- `logs/phase-push217-step0.log`, `logs/phase-push217-seed.log`, `logs/phase-push217-run1.log`, `logs/phase-push217-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
