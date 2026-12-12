# PUSH211 — commit+push since PUSH210

## STEP0
- HEAD (expected, actual): `253b0e49796818e2684e4449d04b18ab2a030281` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH210-AUDIT.md` (4446 B, absent vs HEAD)
  - `scripts/test-push210.py` (10638 B, absent vs HEAD)
  - `STATUS117-AUDIT.md` (49481 B, absent vs HEAD)
  - `scripts/test-status117.py` (19282 B, absent vs HEAD)
  - `RELEASE111-AUDIT.md` (27646 B, absent vs HEAD)
  - `scripts/test-release111.py` (15371 B, absent vs HEAD)
  - `HEALTH137-AUDIT.md` (26569 B, absent vs HEAD)
  - `scripts/test-health137.py` (7581 B, absent vs HEAD)
  - `ASSETS124-AUDIT.md` (39033 B, absent vs HEAD)
  - `scripts/test-assets124.py` (18169 B, absent vs HEAD)
  - `TMPIMAGE112-AUDIT.md` (19555 B, absent vs HEAD)
  - `scripts/test-tmpimage112.py` (4895 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes (pre-poll `PHONEREADY24-AUDIT.md` / `scripts/test-phoneready24.py` absent then present, `TMPIMAGE146-AUDIT.md` absent poll0 then present poll1, `STATUS120-AUDIT.md` absent poll0-poll1 then present poll2 with size change poll4, `scripts/test-tmpimage146.py` absent poll0-poll1 then present poll2, `scripts/test-status120.py` absent poll0-poll3 then present poll4, `scripts/test-phoneready24.py` hash changed poll3), so polled: poll0 2026-12-12T06:44:16+0200, poll1 2026-12-12T06:44:28+0200, poll2 2026-12-12T06:44:40+0200, poll3 2026-12-12T06:44:52+0200, poll4 2026-12-12T06:45:04+0200 (all 12 candidate sizes/hashes unchanged on re-derive poll0-poll4, 242666 B total), so stable freeze poll4 governs. Actual list governs. No ambiguity.
- Total committed blobs 242666 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll4), not staged: `STATUS120-AUDIT.md` (48714 B), `scripts/test-status120.py` (17293 B), `RELEASE120-AUDIT.md` (28540 B), `scripts/test-release120.py` (15663 B), `acpi/HANGSYNTH110-AUDIT.md` (53118 B), `scripts/test-hangsynth110.py` (10436 B), `TMPIMAGE146-AUDIT.md` (20597 B), `scripts/test-tmpimage146.py` (5187 B), `PHONEREADY24-AUDIT.md` (10027 B), `scripts/test-phoneready24.py` (10848 B). Tree-scoped tokens are only these present lanes (`STATUS120`, `RELEASE120`, `HANGSYNTH110`, `TMPIMAGE146`, `PHONEREADY24`); `ASSETS143` pair absent at freeze poll4, so diff-scoped only. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 242666 B).
- Commit: `9b82943028066302ccad63b343d586807c9932da`
  - Subject: `work: push210 record, status117, release111, health137, assets124, tmpimage112`
  - Parent: `253b0e49796818e2684e4449d04b18ab2a030281`
  - Diff: exactly 12 files, 242666 B, 3086 insertions, 0 deletions.
- Push: no-force, `253b0e4..9b82943 main`. `git ls-remote origin HEAD` == `9b82943028066302ccad63b343d586807c9932da` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push211.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes incl. `ASSETS143` + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 242666 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push211.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push211-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push211-run1.log`.
- Scratch `tmp/phase-push211/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push211-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH211-AUDIT.md` (this file)
- `scripts/test-push211.py`
- `logs/phase-push211-seed.log`, `logs/phase-push211-run1.log`, `logs/phase-push211-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
