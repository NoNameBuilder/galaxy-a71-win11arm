# PUSH205 — commit+push since PUSH204

## STEP0
- HEAD (expected, actual): `ae81de85c30e2a5265484745f43c100df4dfb82a` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH204-AUDIT.md` (4581 B, absent vs HEAD)
  - `scripts/test-push204.py` (10737 B, absent vs HEAD)
  - `STATUS111-AUDIT.md` (43666 B, absent vs HEAD)
  - `scripts/test-status111.py` (16274 B, absent vs HEAD)
  - `RELEASE105-AUDIT.md` (27107 B, absent vs HEAD)
  - `scripts/test-release105.py` (14904 B, absent vs HEAD)
  - `HEALTH131-AUDIT.md` (22600 B, absent vs HEAD)
  - `scripts/test-health131.py` (4998 B, absent vs HEAD)
  - `ASSETS118-AUDIT.md` (30870 B, absent vs HEAD)
  - `scripts/test-assets118.py` (19915 B, absent vs HEAD)
  - `TMPIMAGE106-AUDIT.md` (20309 B, absent vs HEAD)
  - `scripts/test-tmpimage106.py` (5262 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes, so polled: poll0 2026-12-12T06:27:35+0200, poll1 2026-12-12T06:27:47+0200, poll2 2026-12-12T06:27:59+0200 (all 12 candidate sizes/hashes unchanged on re-derive poll0-poll2, 221223 B total), so stable list governs. Actual list governs. No ambiguity.
- Total committed blobs 221223 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll2), not staged: `STATUS112-AUDIT.md` (44443 B), `scripts/test-status112.py` (15826 B), `RELEASE113-AUDIT.md` (27991 B), `scripts/test-release113.py` (15710 B), `ASSETS133-AUDIT.md` (41479 B), `scripts/test-assets133.py` (28136 B), `TMPIMAGE136-AUDIT.md` (19988 B), `scripts/test-tmpimage136.py` (4971 B), `STOCKSESS23-AUDIT.md` (14605 B), `scripts/test-stocksess23.py` (12870 B). Tree-scoped tokens are only these present lanes (`STATUS112`, `RELEASE113`, `ASSETS133`, `TMPIMAGE136`, `STOCKSESS23`); actual list governs.
- Absent at poll2, diff-scoped only: `HANGSYNTH105` lane audit/script (logs only).
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 221223 B).
- Commit: `455ac0a32fe78e7f2d379f28f5c4575b286f9230`
  - Subject: `work: push204 record, status111, release105, health131, assets118, tmpimage106`
  - Parent: `ae81de85c30e2a5265484745f43c100df4dfb82a`
  - Diff: exactly 12 files, 221223 B, 3081 insertions, 0 deletions.
- Push: no-force, `ae81de8..455ac0a main`. `git ls-remote origin HEAD` == `455ac0a32fe78e7f2d379f28f5c4575b286f9230` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push205.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 221223 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push205.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push205-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push205-run1.log`.
- Scratch `tmp/phase-push205/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push205-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH205-AUDIT.md` (this file)
- `scripts/test-push205.py`
- `logs/phase-push205-seed.log`, `logs/phase-push205-run1.log`, `logs/phase-push205-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
