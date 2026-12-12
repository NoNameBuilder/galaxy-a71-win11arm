# PUSH208 — commit+push since PUSH207

## STEP0
- HEAD (expected, actual): `ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH207-AUDIT.md` (4392 B, absent vs HEAD)
  - `scripts/test-push207.py` (10593 B, absent vs HEAD)
  - `STATUS114-AUDIT.md` (45274 B, absent vs HEAD)
  - `scripts/test-status114.py` (17080 B, absent vs HEAD)
  - `RELEASE108-AUDIT.md` (27718 B, absent vs HEAD)
  - `scripts/test-release108.py` (15286 B, absent vs HEAD)
  - `HEALTH134-AUDIT.md` (24112 B, absent vs HEAD)
  - `scripts/test-health134.py` (5497 B, absent vs HEAD)
  - `ASSETS121-AUDIT.md` (35177 B, absent vs HEAD)
  - `scripts/test-assets121.py` (22988 B, absent vs HEAD)
  - `TMPIMAGE109-AUDIT.md` (19353 B, absent vs HEAD)
  - `scripts/test-tmpimage109.py` (4602 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes before poll0 (`STATUS116-AUDIT.md` absent then present, `scripts/test-hangsynth107.py` and `scripts/test-tmpimage141.py` absent then present), so polled: poll0 2026-12-12T06:36:08+0200, poll1 2026-12-12T06:36:20+0200, poll2 2026-12-12T06:36:32+0200, poll3 2026-12-12T06:36:44+0200, poll4 2026-12-12T06:36:56+0200 (all 12 candidate sizes/hashes unchanged on re-derive poll0-poll4, 232072 B total; `STATUS116-AUDIT.md` 47560 B poll0-poll1 then 47664 B poll2-poll4, `scripts/test-status116.py` absent poll0-poll1 then 18556 B poll2-poll4, `acpi/HANGSYNTH107-AUDIT.md` 68821 B poll0-poll2 then 68840 B poll3-poll4), so stable freeze poll4 governs. Actual list governs. No ambiguity.
- Total committed blobs 232072 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll4), not staged: `STATUS116-AUDIT.md` (47664 B), `scripts/test-status116.py` (18556 B), `RELEASE117-AUDIT.md` (27918 B), `scripts/test-release117.py` (15066 B), `acpi/HANGSYNTH107-AUDIT.md` (68840 B), `scripts/test-hangsynth107.py` (11159 B), `ASSETS138-AUDIT.md` (46511 B), `scripts/test-assets138.py` (32098 B), `TMPIMAGE141-AUDIT.md` (21021 B), `scripts/test-tmpimage141.py` (5568 B), `STOCKSESS24-AUDIT.md` (15293 B), `scripts/test-stocksess24.py` (13916 B). Tree-scoped tokens are only these present lanes (`STATUS116`, `RELEASE117`, `HANGSYNTH107`, `ASSETS138`, `TMPIMAGE141`, `STOCKSESS24`); actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 232072 B).
- Commit: `fba9b95da71113e90fa38c6813ecdde2b51949cd`
  - Subject: `work: push207 record, status114, release108, health134, assets121, tmpimage109`
  - Parent: `ee6509f2b4ad563c4187b2c5ebf3a6d566f79510`
  - Diff: exactly 12 files, 232072 B, 3120 insertions, 0 deletions.
- Push: no-force, `ee6509f..fba9b95 main`. `git ls-remote origin HEAD` == `fba9b95da71113e90fa38c6813ecdde2b51949cd` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push208.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 232072 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push208.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push208-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push208-run1.log`.
- Scratch `tmp/phase-push208/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push208-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH208-AUDIT.md` (this file)
- `scripts/test-push208.py`
- `logs/phase-push208-seed.log`, `logs/phase-push208-run1.log`, `logs/phase-push208-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
