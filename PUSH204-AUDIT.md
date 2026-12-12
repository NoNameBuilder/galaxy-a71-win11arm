# PUSH204 — commit+push since PUSH203

## STEP0
- HEAD (expected, actual): `4481fe66e71a1f7cd4d0548ef80120da930c76ce` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH203-AUDIT.md` (4366 B, absent vs HEAD)
  - `scripts/test-push203.py` (10665 B, absent vs HEAD)
  - `STATUS110-AUDIT.md` (45658 B, absent vs HEAD)
  - `scripts/test-status110.py` (16430 B, absent vs HEAD)
  - `RELEASE104-AUDIT.md` (26530 B, absent vs HEAD)
  - `scripts/test-release104.py` (14763 B, absent vs HEAD)
  - `HEALTH130-AUDIT.md` (21829 B, absent vs HEAD)
  - `scripts/test-health130.py` (4266 B, absent vs HEAD)
  - `ASSETS117-AUDIT.md` (29795 B, absent vs HEAD)
  - `scripts/test-assets117.py` (17699 B, absent vs HEAD)
  - `TMPIMAGE105-AUDIT.md` (20330 B, absent vs HEAD)
  - `scripts/test-tmpimage105.py` (5214 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes, so polled: poll0 2026-12-12T06:24:55+0200, poll1 2026-12-12T06:25:12+0200, poll2 2026-12-12T06:25:24+0200 (all 12 candidate sizes/hashes unchanged on re-derive poll0-poll2, 217545 B total), so stable list governs. Excluded lanes changed during polls (`HANGSYNTH104` absent poll0, present poll1-poll2; `TMPIMAGE135` absent poll0, present poll1-poll2; `ASSETS132` absent poll0-poll1, present poll2; `STOCKSESS23-AUDIT.md` present poll0-poll2 at 14491 B with its script absent all polls; see Exclusions), but candidate list stable. Actual list governs. No ambiguity.
- Total committed blobs 217545 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll2), not staged: `STATUS111-AUDIT.md` (43666 B), `scripts/test-status111.py` (16274 B), `acpi/HANGSYNTH104-AUDIT.md` (58643 B), `scripts/test-hangsynth104.py` (10651 B), `ASSETS132-AUDIT.md` (41093 B), `scripts/test-assets132.py` (27310 B), `TMPIMAGE135-AUDIT.md` (19442 B), `scripts/test-tmpimage135.py` (4829 B), `STOCKSESS23-AUDIT.md` (14491 B, script absent poll0-poll2). Tree-scoped tokens are only these present lanes (`STATUS111`, `HANGSYNTH104`, `ASSETS132`, `TMPIMAGE135`, `STOCKSESS23`); actual list governs.
- Absent at poll2, diff-scoped only: `RELEASE112-AUDIT.md`, `scripts/test-release112.py`.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (18361 B, modified tracked), `scripts/test-assertscan.py` (19798 B), `ASSERTSCANFIX-AUDIT.md` (5083 B), HOLDs `scripts/fd-build-windows9.sh` (13411 B), `scripts/test-winpe-image.py` (13511 B) (modified tracked).
- Also excluded: `config/a71.env` (202 B), `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, staged blobs == disk at stable freeze, 217545 B).
- Commit: `ae81de85c30e2a5265484745f43c100df4dfb82a`
  - Subject: `work: push203 record, status110, release104, health130, assets117, tmpimage105`
  - Parent: `4481fe66e71a1f7cd4d0548ef80120da930c76ce`
  - Diff: exactly 12 files, 217545 B, 2975 insertions, 0 deletions.
- Push: no-force, `4481fe6..ae81de8 HEAD -> main`. `git ls-remote origin HEAD` == `ae81de85c30e2a5265484745f43c100df4dfb82a` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push204.py` (10737 B, stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 217545 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push204.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push204-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push204-run1.log`.
- Scratch `tmp/phase-push204/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push204-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH204-AUDIT.md` (this file)
- `scripts/test-push204.py`
- `logs/phase-push204-seed.log`, `logs/phase-push204-run1.log`, `logs/phase-push204-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
