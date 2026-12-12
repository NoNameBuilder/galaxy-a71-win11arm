# PUSH222 — commit+push since PUSH221

## STEP0
- HEAD (expected, actual): `e4a84422b318396791844ca5145c050a64f6d06d` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH221-AUDIT.md` (4617 B, absent vs HEAD)
  - `scripts/test-push221.py` (10835 B, absent vs HEAD)
  - `STATUS128-AUDIT.md` (48774 B, absent vs HEAD)
  - `scripts/test-status128.py` (16649 B, absent vs HEAD)
  - `RELEASE122-AUDIT.md` (27929 B, absent vs HEAD)
  - `scripts/test-release122.py` (15594 B, absent vs HEAD)
  - `HEALTH148-AUDIT.md` (17660 B, absent vs HEAD)
  - `scripts/test-health148.py` (4471 B, absent vs HEAD)
  - `ASSETS135-AUDIT.md` (44040 B, absent vs HEAD)
  - `scripts/test-assets135.py` (29785 B, absent vs HEAD)
  - `TMPIMAGE123-AUDIT.md` (19650 B, absent vs HEAD)
  - `scripts/test-tmpimage123.py` (4968 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes (poll0 2026-12-12T07:14:14+0200 `STATUS132`/`TMPIMAGE165` absent, `RELEASE137`/`ASSETS158`/`STOCKSESS28` both present, `acpi/HANGSYNTH120-AUDIT.md`+script present; poll1 2026-12-12T07:14:16+0200 same except `scripts/test-hangsynth120.py` 14285->14382 B; poll2 2026-12-12T07:14:28+0200 `TMPIMAGE165-AUDIT.md` appeared, script absent; poll3 2026-12-12T07:14:40+0200 identical to poll2; poll4 2026-12-12T07:14:52+0200 `scripts/test-tmpimage165.py` appeared, hangsynth script 14296 B; poll5 2026-12-12T07:15:04+0200 candidates identical, hangsynth script 14852 B), so stable freeze poll5 2026-12-12T07:15:04+0200 governs (all 12 candidate sizes/hashes unchanged across all polls, 244972 B total). Actual list governs. No ambiguity.
- Total committed blobs 244972 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll5 2026-12-12T07:15:04+0200), not staged: `RELEASE137-AUDIT.md` (27027 B), `scripts/test-release137.py` (14900 B), `acpi/HANGSYNTH120-AUDIT.md` (74780 B), `scripts/test-hangsynth120.py` (14852 B), `ASSETS158-AUDIT.md` (53110 B), `scripts/test-assets158.py` (4606 B), `TMPIMAGE165-AUDIT.md` (20449 B), `scripts/test-tmpimage165.py` (4903 B), `STOCKSESS28-AUDIT.md` (13664 B), `scripts/test-stocksess28.py` (10064 B) (10 files; `STATUS132-AUDIT.md`, `scripts/test-status132.py`, root `HANGSYNTH120-AUDIT.md` absent at poll5). Present lane tokens tree-scoped (`RELEASE137`, `HANGSYNTH120`, `ASSETS158`, `TMPIMAGE165`, `STOCKSESS28`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 244972 B).
- Commit: `48d610439d81755b8c3f5e5fc09e04e59b72aecb`
  - Subject: `work: push221 record, status128, release122, health148, assets135, tmpimage123`
  - Parent: `e4a84422b318396791844ca5145c050a64f6d06d`
  - Diff: exactly 12 files, 244972 B, 2778 insertions, 0 deletions.
- Push: no-force, `e4a8442..48d6104 main`. `git ls-remote origin HEAD` == `48d610439d81755b8c3f5e5fc09e04e59b72aecb` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push222.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 244972 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push222.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push222-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push222-run1.log`.
- Scratch `tmp/phase-push222/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push222-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH222-AUDIT.md` (this file)
- `scripts/test-push222.py`
- `logs/phase-push222-step0.log`, `logs/phase-push222-seed.log`, `logs/phase-push222-run1.log`, `logs/phase-push222-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
