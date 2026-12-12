# PUSH207 — commit+push since PUSH206

## STEP0
- HEAD (expected, actual): `8418d2bc6359b623c503d46559228c1565f6ea1f` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH206-AUDIT.md` (4281 B, absent vs HEAD)
  - `scripts/test-push206.py` (10489 B, absent vs HEAD)
  - `STATUS113-AUDIT.md` (44723 B, absent vs HEAD)
  - `scripts/test-status113.py` (16407 B, absent vs HEAD)
  - `RELEASE107-AUDIT.md` (26744 B, absent vs HEAD)
  - `scripts/test-release107.py` (14994 B, absent vs HEAD)
  - `HEALTH133-AUDIT.md` (24468 B, absent vs HEAD)
  - `scripts/test-health133.py` (5917 B, absent vs HEAD)
  - `ASSETS120-AUDIT.md` (34031 B, absent vs HEAD)
  - `scripts/test-assets120.py` (21628 B, absent vs HEAD)
  - `TMPIMAGE108-AUDIT.md` (19312 B, absent vs HEAD)
  - `scripts/test-tmpimage108.py` (4555 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes, so polled: poll0 2026-12-12T06:34:14+0200, poll1 2026-12-12T06:34:26+0200, poll2 2026-12-12T06:34:38+0200, poll3 2026-12-12T06:34:50+0200, poll4 2026-12-12T06:35:02+0200 (all 12 candidate sizes/hashes unchanged on re-derive poll0-poll4, 227549 B total; RELEASE116 audit absent poll0-poll1 then present poll2-poll4, TMPIMAGE140 script absent poll0-poll1 then present poll2-poll4, HANGSYNTH107 audit absent poll0-poll3 then present poll4), so stable freeze poll4 governs. Actual list governs. No ambiguity.
- Total committed blobs 227549 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll4), not staged: `STATUS115-AUDIT.md` (45045 B), `scripts/test-status115.py` (17358 B), `RELEASE116-AUDIT.md` (28417 B), `scripts/test-release116.py` (15118 B), `acpi/HANGSYNTH107-AUDIT.md` (5170 B; `scripts/test-hangsynth107.py` absent at freeze), `ASSETS137-AUDIT.md` (45194 B), `scripts/test-assets137.py` (31316 B), `TMPIMAGE140-AUDIT.md` (20704 B), `scripts/test-tmpimage140.py` (5456 B), `STOCKREADY24-AUDIT.md` (11562 B), `scripts/test-stockready24.py` (10065 B). Tree-scoped tokens are only these present lanes (`STATUS115`, `RELEASE116`, `HANGSYNTH107`, `ASSETS137`, `TMPIMAGE140`, `STOCKREADY24`); actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 227549 B).
- Commit: `ee6509f2b4ad563c4187b2c5ebf3a6d566f79510`
  - Subject: `work: push206 record, status113, release107, health133, assets120, tmpimage108`
  - Parent: `8418d2bc6359b623c503d46559228c1565f6ea1f`
  - Diff: exactly 12 files, 227549 B, 3030 insertions, 0 deletions.
- Push: no-force, `8418d2b..ee6509f main`. `git ls-remote origin HEAD` == `ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push207.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 227549 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push207.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push207-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push207-run1.log`.
- Scratch `tmp/phase-push207/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push207-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH207-AUDIT.md` (this file)
- `scripts/test-push207.py`
- `logs/phase-push207-seed.log`, `logs/phase-push207-run1.log`, `logs/phase-push207-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
