# PUSH210 — commit+push since PUSH209

## STEP0
- HEAD (expected, actual): `a978ebad7b1bcfffa6ca84c35cf84f5949951e99` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH209-AUDIT.md` (4480 B, absent vs HEAD)
  - `scripts/test-push209.py` (10670 B, absent vs HEAD)
  - `STATUS116-AUDIT.md` (47664 B, absent vs HEAD)
  - `scripts/test-status116.py` (18556 B, absent vs HEAD)
  - `RELEASE110-AUDIT.md` (27730 B, absent vs HEAD)
  - `scripts/test-release110.py` (15298 B, absent vs HEAD)
  - `HEALTH136-AUDIT.md` (24142 B, absent vs HEAD)
  - `scripts/test-health136.py` (6719 B, absent vs HEAD)
  - `ASSETS123-AUDIT.md` (37155 B, absent vs HEAD)
  - `scripts/test-assets123.py` (17615 B, absent vs HEAD)
  - `TMPIMAGE111-AUDIT.md` (19058 B, absent vs HEAD)
  - `scripts/test-tmpimage111.py` (4651 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes (`scripts/test-hangsynth109.py`, `ASSETS141-AUDIT.md` and `scripts/test-assets141.py` absent on first probes then present, `TMPIMAGE144-AUDIT.md` absent poll0-poll1 then present poll2, `scripts/test-tmpimage144.py` absent poll0-poll2 then present poll3), so polled: poll0 2026-12-12T06:41:11+0200, poll1 2026-12-12T06:41:23+0200, poll2 2026-12-12T06:41:35+0200, poll3 2026-12-12T06:41:47+0200, poll4 2026-12-12T06:41:59+0200 (all 12 candidate sizes/hashes unchanged on re-derive poll0-poll4, 233738 B total), so stable freeze poll4 governs. Actual list governs. No ambiguity.
- Total committed blobs 233738 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll4), not staged: `STATUS118-AUDIT.md` (43891 B), `scripts/test-status118.py` (15955 B), `RELEASE119-AUDIT.md` (27975 B), `scripts/test-release119.py` (15558 B), `acpi/HANGSYNTH109-AUDIT.md` (53276 B), `scripts/test-hangsynth109.py` (10166 B), `ASSETS141-AUDIT.md` (49383 B), `scripts/test-assets141.py` (33480 B), `TMPIMAGE144-AUDIT.md` (19815 B), `scripts/test-tmpimage144.py` (5092 B), `DEVSESS24-AUDIT.md` (18622 B), `scripts/test-devsess24.py` (3915 B). Tree-scoped tokens are only these present lanes (`STATUS118`, `RELEASE119`, `HANGSYNTH109`, `ASSETS141`, `TMPIMAGE144`, `DEVSESS24`); actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 233738 B).
- Commit: `253b0e49796818e2684e4449d04b18ab2a030281`
  - Subject: `work: push209 record, status116, release110, health136, assets123, tmpimage111`
  - Parent: `a978ebad7b1bcfffa6ca84c35cf84f5949951e99`
  - Diff: exactly 12 files, 233738 B, 2992 insertions, 0 deletions.
- Push: no-force, `a978eba..253b0e4 main`. `git ls-remote origin HEAD` == `253b0e49796818e2684e4449d04b18ab2a030281` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push210.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 233738 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push210.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push210-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push210-run1.log`.
- Scratch `tmp/phase-push210/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push210-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH210-AUDIT.md` (this file)
- `scripts/test-push210.py`
- `logs/phase-push210-seed.log`, `logs/phase-push210-run1.log`, `logs/phase-push210-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
