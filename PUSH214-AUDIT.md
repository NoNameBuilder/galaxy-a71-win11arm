# PUSH214 — commit+push since PUSH213

## STEP0
- HEAD (expected, actual): `009c477a449a1fbaadc9e71482cc885f16ab98ff` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH213-AUDIT.md` (4878 B, absent vs HEAD)
  - `scripts/test-push213.py` (10988 B, absent vs HEAD)
  - `STATUS120-AUDIT.md` (48714 B, absent vs HEAD)
  - `scripts/test-status120.py` (17293 B, absent vs HEAD)
  - `RELEASE114-AUDIT.md` (27151 B, absent vs HEAD)
  - `scripts/test-release114.py` (14910 B, absent vs HEAD)
  - `HEALTH140-AUDIT.md` (26587 B, absent vs HEAD)
  - `scripts/test-health140.py` (6552 B, absent vs HEAD)
  - `ASSETS127-AUDIT.md` (36431 B, absent vs HEAD)
  - `scripts/test-assets127.py` (19593 B, absent vs HEAD)
  - `TMPIMAGE115-AUDIT.md` (20364 B, absent vs HEAD)
  - `scripts/test-tmpimage115.py` (5143 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes (`acpi/HANGSYNTH112-AUDIT.md` 45627 B poll0 then 45793 B poll1-poll4, `TMPIMAGE151-AUDIT.md` absent poll0, 20892 B poll1, 20910 B poll2-poll4), so polled: poll0 2026-12-12T06:51:46+0200, poll1 2026-12-12T06:51:58+0200, poll2 2026-12-12T06:52:11+0200, poll3 2026-12-12T06:52:23+0200, poll4 2026-12-12T06:52:35+0200 (all 12 candidate sizes/hashes unchanged on re-derive poll0-poll4, 238604 B total), so stable freeze poll4 governs. Actual list governs. No ambiguity.
- Total committed blobs 238604 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll4), not staged: `STATUS123-AUDIT.md` (50612 B), `scripts/test-status123.py` (17904 B), `RELEASE124-AUDIT.md` (28617 B), `scripts/test-release124.py` (15983 B), `acpi/HANGSYNTH112-AUDIT.md` (45793 B), `scripts/test-hangsynth112.py` (9735 B), `ASSETS146-AUDIT.md` (41071 B), `scripts/test-assets146.py` (33507 B), `TMPIMAGE151-AUDIT.md` (20910 B), `scripts/test-tmpimage151.py` (5604 B), `DEVSESS25-AUDIT.md` (18638 B), `scripts/test-devsess25.py` (4025 B). Tree-scoped tokens are only these present lanes (`STATUS123`, `RELEASE124`, `HANGSYNTH112`, `ASSETS146`, `TMPIMAGE151`, `DEVSESS25`); root `HANGSYNTH112-AUDIT.md` absent at freeze poll4, `acpi/HANGSYNTH112-AUDIT.md` present, so lane token tree-scoped. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 238604 B).
- Commit: `9f1a63bbc616fb0cc4f5dc882052480826226c56`
  - Subject: `work: push213 record, status120, release114, health140, assets127, tmpimage115`
  - Parent: `009c477a449a1fbaadc9e71482cc885f16ab98ff`
  - Diff: exactly 12 files, 238604 B, 2982 insertions, 0 deletions.
- Push: no-force, `009c477..9f1a63b main`. `git ls-remote origin HEAD` == `9f1a63bbc616fb0cc4f5dc882052480826226c56` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push214.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes incl. `HANGSYNTH112` + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 238604 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push214.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push214-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push214-run1.log`.
- Scratch `tmp/phase-push214/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push214-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH214-AUDIT.md` (this file)
- `scripts/test-push214.py`
- `logs/phase-push214-step0.log`, `logs/phase-push214-seed.log`, `logs/phase-push214-run1.log`, `logs/phase-push214-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
