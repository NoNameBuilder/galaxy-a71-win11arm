# PUSH201 — commit+push since PUSH200

## STEP0
- HEAD (expected, actual): `7239865004e928306c729bdf495ce47e1eb37e12` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH200-AUDIT.md` (4605 B, absent vs HEAD)
  - `scripts/test-push200.py` (10284 B, absent vs HEAD)
  - `STATUS107-AUDIT.md` (47117 B, absent vs HEAD)
  - `scripts/test-status107.py` (16595 B, absent vs HEAD)
  - `RELEASE101-AUDIT.md` (28275 B, absent vs HEAD)
  - `scripts/test-release101.py` (16274 B, absent vs HEAD)
  - `HEALTH127-AUDIT.md` (16779 B, absent vs HEAD)
  - `scripts/test-health127.py` (3140 B, absent vs HEAD)
  - `ASSETS114-AUDIT.md` (26824 B, absent vs HEAD)
  - `scripts/test-assets114.py` (15439 B, absent vs HEAD)
  - `TMPIMAGE102-AUDIT.md` (19828 B, absent vs HEAD)
  - `scripts/test-tmpimage102.py` (5058 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes, so polled: poll0 2026-12-12T06:18:46+0200, poll1 2026-12-12T06:18:58+0200, poll2 2026-12-12T06:19:10+0200, poll3 2026-12-12T06:19:38+0200 (all 12 candidate sizes/hashes unchanged on re-derive poll0-poll3, 210218 B total), so stable list governs. Excluded-lane files changed between polls (`RELEASE109` script 15286→15285→15340→15587 B poll0-poll3; `ASSETS129` audit/script and `STATUS109` script absent poll0-poll2, present poll3; see Exclusions), but candidate list stable. Actual list governs. No ambiguity.
- Total committed blobs 210218 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll3), not staged: `STATUS109-AUDIT.md` (46177 B), `scripts/test-status109.py` (15906 B at poll3, absent poll0-poll2), `RELEASE109-AUDIT.md` (27745 B), `scripts/test-release109.py` (15587 B at poll3), `acpi/HANGSYNTH101-AUDIT.md` (65945 B), `scripts/test-hangsynth101.py` (14651 B), `ASSETS129-AUDIT.md` (38396 B at poll3, absent poll0-poll2), `scripts/test-assets129.py` (21046 B at poll3, absent poll0-poll2), `TMPIMAGE131-AUDIT.md` (21927 B), `scripts/test-tmpimage131.py` (6194 B), `STOCKSESS22-AUDIT.md` (14218 B), `scripts/test-stocksess22.py` (11799 B). All excluded lane tokens (`STATUS109`, `RELEASE109`, `HANGSYNTH101`, `ASSETS129`, `TMPIMAGE131`, `STOCKSESS22`) token-checked in tree/diff as scoped. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (18361 B, modified tracked), `scripts/test-assertscan.py` (19798 B), `ASSERTSCANFIX-AUDIT.md` (5083 B), HOLDs `scripts/fd-build-windows9.sh` (13411 B), `scripts/test-winpe-image.py` (13511 B) (modified tracked).
- Also excluded: `config/a71.env` (202 B), `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, staged blobs == disk at stable freeze, 210218 B).
- Commit: `6231dd3d31c28a9bc84118d822d6ab51a1738b3c`
  - Subject: `work: push200 record, status107, release101, health127, assets114, tmpimage102`
  - Parent: `7239865004e928306c729bdf495ce47e1eb37e12`
  - Diff: exactly 12 files, 210218 B, 2817 insertions, 0 deletions.
- Push: no-force, `7239865..6231dd3 HEAD -> main`. `git ls-remote origin HEAD` == `6231dd3d31c28a9bc84118d822d6ab51a1738b3c` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push201.py` (10462 B, stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 210218 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push201.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push201-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push201-run1.log`.
- Scratch `tmp/phase-push201/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push201-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH201-AUDIT.md` (this file)
- `scripts/test-push201.py`
- `logs/phase-push201-probe.log`, `logs/phase-push201-seed.log`, `logs/phase-push201-run1.log`, `logs/phase-push201-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
