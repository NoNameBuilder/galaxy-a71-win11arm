# PUSH215 — commit+push since PUSH214

## STEP0
- HEAD (expected, actual): `9f1a63bbc616fb0cc4f5dc882052480826226c56` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH214-AUDIT.md` (4505 B, absent vs HEAD)
  - `scripts/test-push214.py` (10770 B, absent vs HEAD)
  - `STATUS121-AUDIT.md` (50866 B, absent vs HEAD)
  - `scripts/test-status121.py` (18233 B, absent vs HEAD)
  - `RELEASE115-AUDIT.md` (28320 B, absent vs HEAD)
  - `scripts/test-release115.py` (15099 B, absent vs HEAD)
  - `HEALTH141-AUDIT.md` (14969 B, absent vs HEAD)
  - `scripts/test-health141.py` (3742 B, absent vs HEAD)
  - `ASSETS128-AUDIT.md` (38347 B, absent vs HEAD)
  - `scripts/test-assets128.py` (20434 B, absent vs HEAD)
  - `TMPIMAGE116-AUDIT.md` (20512 B, absent vs HEAD)
  - `scripts/test-tmpimage116.py` (5227 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes (`scripts/test-hangsynth113.py` absent poll0, 9845 B poll1-poll4; `scripts/test-release126.py` absent poll0, 15458 B poll1-poll4; `ASSETS148-AUDIT.md` absent poll0-poll2, 45513 B poll3-poll4; `TMPIMAGE153-AUDIT.md` absent poll0-poll2, 22632 B poll3-poll4; `scripts/test-assets148.py` absent poll0-poll2, 35575 B poll3, 35520 B poll4; `scripts/test-tmpimage153.py` absent poll0-poll3, 5899 B poll4), so polled: poll0 2026-12-12T06:54:13+0200, poll1 2026-12-12T06:54:26+0200, poll2 2026-12-12T06:54:40+0200, poll3 2026-12-12T06:54:53+0200, poll4 2026-12-12T06:55:07+0200 (all 12 candidate sizes/hashes unchanged on re-derive poll0-poll4, 231024 B total), so stable freeze poll4 governs. Actual list governs. No ambiguity.
- Total committed blobs 231024 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll4), not staged: `ASSETS148-AUDIT.md` (45513 B), `RELEASE126-AUDIT.md` (28794 B), `STATUS124-AUDIT.md` (54135 B), `STOCKREADY28-AUDIT.md` (9163 B), `TMPIMAGE153-AUDIT.md` (22632 B), `acpi/HANGSYNTH113-AUDIT.md` (50109 B), `scripts/test-assets148.py` (35520 B), `scripts/test-hangsynth113.py` (9845 B), `scripts/test-release126.py` (15458 B), `scripts/test-status124.py` (18788 B), `scripts/test-stockready28.py` (9206 B), `scripts/test-tmpimage153.py` (5899 B). Tree-scoped tokens are only these present lanes (`STATUS124`, `RELEASE126`, `HANGSYNTH113`, `ASSETS148`, `TMPIMAGE153`, `STOCKREADY28`); root `HANGSYNTH113-AUDIT.md` absent at freeze poll4, `acpi/HANGSYNTH113-AUDIT.md` present, so lane token tree-scoped. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 231024 B).
- Commit: `21075aadaf61351bb5a35ae4a086986483411e1b`
  - Subject: `work: push214 record, status121, release115, health141, assets128, tmpimage116`
  - Parent: `9f1a63bbc616fb0cc4f5dc882052480826226c56`
  - Diff: exactly 12 files, 231024 B, 2883 insertions, 0 deletions.
- Push: no-force, `9f1a63b..21075aa main`. `git ls-remote origin HEAD` == `21075aadaf61351bb5a35ae4a086986483411e1b` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push215.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes incl. `HANGSYNTH113` + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 231024 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push215.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push215-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push215-run1.log`.
- Scratch `tmp/phase-push215/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push215-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH215-AUDIT.md` (this file)
- `scripts/test-push215.py`
- `logs/phase-push215-step0.log`, `logs/phase-push215-seed.log`, `logs/phase-push215-run1.log`, `logs/phase-push215-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
