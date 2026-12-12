# PUSH209 — commit+push since PUSH208

## STEP0
- HEAD (expected, actual): `fba9b95da71113e90fa38c6813ecdde2b51949cd` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH208-AUDIT.md` (4556 B, absent vs HEAD)
  - `scripts/test-push208.py` (10744 B, absent vs HEAD)
  - `STATUS115-AUDIT.md` (45045 B, absent vs HEAD)
  - `scripts/test-status115.py` (17358 B, absent vs HEAD)
  - `RELEASE109-AUDIT.md` (27745 B, absent vs HEAD)
  - `scripts/test-release109.py` (15587 B, absent vs HEAD)
  - `HEALTH135-AUDIT.md` (23193 B, absent vs HEAD)
  - `scripts/test-health135.py` (5928 B, absent vs HEAD)
  - `ASSETS122-AUDIT.md` (35888 B, absent vs HEAD)
  - `scripts/test-assets122.py` (23815 B, absent vs HEAD)
  - `TMPIMAGE110-AUDIT.md` (19572 B, absent vs HEAD)
  - `scripts/test-tmpimage110.py` (4697 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes (`PITGATE21-AUDIT.md` and `scripts/test-pitgate21.py` absent poll0 then present poll1, `ASSETS140-AUDIT.md` absent poll0-poll1 then present poll2, `scripts/test-assets140.py` absent poll0-poll2 then present poll3, `acpi/HANGSYNTH109-AUDIT.md` absent poll0-poll3 then present poll4), so polled: poll0 2026-12-12T06:38:57+0200, poll1 2026-12-12T06:39:09+0200, poll2 2026-12-12T06:39:24+0200, poll3 2026-12-12T06:39:36+0200, poll4 2026-12-12T06:39:48+0200 (all 12 candidate sizes/hashes unchanged on re-derive poll0-poll4, 234128 B total), so stable freeze poll4 governs. Actual list governs. No ambiguity.
- Total committed blobs 234128 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll4), not staged: `STATUS117-AUDIT.md` (49481 B), `scripts/test-status117.py` (19282 B), `RELEASE118-AUDIT.md` (26208 B), `scripts/test-release118.py` (14940 B), `acpi/HANGSYNTH109-AUDIT.md` (49106 B; `scripts/test-hangsynth109.py` absent at freeze), `ASSETS140-AUDIT.md` (48248 B), `scripts/test-assets140.py` (33099 B), `TMPIMAGE142-AUDIT.md` (21643 B), `scripts/test-tmpimage142.py` (5828 B), `PITGATE21-AUDIT.md` (8601 B), `scripts/test-pitgate21.py` (7574 B). Tree-scoped tokens are only these present lanes (`STATUS117`, `RELEASE118`, `HANGSYNTH109`, `ASSETS140`, `TMPIMAGE142`, `PITGATE21`); actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 234128 B).
- Commit: `a978ebad7b1bcfffa6ca84c35cf84f5949951e99`
  - Subject: `work: push208 record, status115, release109, health135, assets122, tmpimage110`
  - Parent: `fba9b95da71113e90fa38c6813ecdde2b51949cd`
  - Diff: exactly 12 files, 234128 B, 3163 insertions, 0 deletions.
- Push: no-force, `fba9b95..a978eba main`. `git ls-remote origin HEAD` == `a978ebad7b1bcfffa6ca84c35cf84f5949951e99` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push209.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 234128 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push209.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push209-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push209-run1.log`.
- Scratch `tmp/phase-push209/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push209-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH209-AUDIT.md` (this file)
- `scripts/test-push209.py`
- `logs/phase-push209-seed.log`, `logs/phase-push209-run1.log`, `logs/phase-push209-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
