# PUSH203 — commit+push since PUSH202

## STEP0
- HEAD (expected, actual): `5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH202-AUDIT.md` (4409 B, absent vs HEAD)
  - `scripts/test-push202.py` (10678 B, absent vs HEAD)
  - `STATUS109-AUDIT.md` (46411 B, absent vs HEAD)
  - `scripts/test-status109.py` (15906 B, absent vs HEAD)
  - `RELEASE103-AUDIT.md` (28334 B, absent vs HEAD)
  - `scripts/test-release103.py` (16036 B, absent vs HEAD)
  - `HEALTH129-AUDIT.md` (21874 B, absent vs HEAD)
  - `scripts/test-health129.py` (4211 B, absent vs HEAD)
  - `ASSETS116-AUDIT.md` (28846 B, absent vs HEAD)
  - `scripts/test-assets116.py` (17014 B, absent vs HEAD)
  - `TMPIMAGE104-AUDIT.md` (19700 B, absent vs HEAD)
  - `scripts/test-tmpimage104.py` (4995 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded PHONEREADY22 lane, so polled: poll0 2026-12-12T06:22:46+0200, poll1 2026-12-12T06:22:58+0200, poll2 2026-12-12T06:23:10+0200 (all 12 candidate sizes/hashes unchanged on re-derive poll0-poll2, 218414 B total), so stable list governs. Excluded-lane `scripts/test-phoneready22.py` absent poll0, present poll1-poll2 at 10563 B (see Exclusions), but candidate list stable. Actual list governs. No ambiguity.
- Total committed blobs 218414 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll2), not staged: `TMPIMAGE133-AUDIT.md` (19600 B), `scripts/test-tmpimage133.py` (4809 B), `PHONEREADY22-AUDIT.md` (9642 B), `scripts/test-phoneready22.py` (10563 B at poll2, absent poll0, present poll1+). Tree-scoped tokens are only these present lanes (`TMPIMAGE133`, `PHONEREADY22`); actual list governs.
- Absent at poll2, diff-scoped only: `STATUS111-AUDIT.md`, `scripts/test-status111.py`, `RELEASE111-AUDIT.md`, `scripts/test-release111.py`, `acpi/HANGSYNTH103-AUDIT.md`, `scripts/test-hangsynth103.py`, `ASSETS131-AUDIT.md`, `scripts/test-assets131.py`.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (18361 B, modified tracked), `scripts/test-assertscan.py` (19798 B), `ASSERTSCANFIX-AUDIT.md` (5083 B), HOLDs `scripts/fd-build-windows9.sh` (13411 B), `scripts/test-winpe-image.py` (13511 B) (modified tracked).
- Also excluded: `config/a71.env` (202 B), `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, staged blobs == disk at stable freeze, 218414 B).
- Commit: `4481fe66e71a1f7cd4d0548ef80120da930c76ce`
  - Subject: `work: push202 record, status109, release103, health129, assets116, tmpimage104`
  - Parent: `5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e`
  - Diff: exactly 12 files, 218414 B, 2929 insertions, 0 deletions.
- Push: no-force, `5fa9171..4481fe6 HEAD -> main`. `git ls-remote origin HEAD` == `4481fe66e71a1f7cd4d0548ef80120da930c76ce` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push203.py` (10665 B, stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 218414 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push203.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push203-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push203-run1.log`.
- Scratch `tmp/phase-push203/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push203-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH203-AUDIT.md` (this file)
- `scripts/test-push203.py`
- `logs/phase-push203-seed.log`, `logs/phase-push203-run1.log`, `logs/phase-push203-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
