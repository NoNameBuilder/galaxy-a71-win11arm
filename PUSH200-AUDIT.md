# PUSH200 — commit+push since PUSH199

## STEP0
- HEAD (expected, actual): `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH199-AUDIT.md` (4541 B, absent vs HEAD)
  - `scripts/test-push199.py` (10265 B, absent vs HEAD)
  - `STATUS106-AUDIT.md` (52540 B, absent vs HEAD)
  - `scripts/test-status106.py` (19271 B, absent vs HEAD)
  - `RELEASE100-AUDIT.md` (28594 B, absent vs HEAD)
  - `scripts/test-release100.py` (16599 B, absent vs HEAD)
  - `HEALTH126-AUDIT.md` (16628 B, absent vs HEAD)
  - `scripts/test-health126.py` (3077 B, absent vs HEAD)
  - `ASSETS113-AUDIT.md` (25932 B, absent vs HEAD)
  - `scripts/test-assets113.py` (14906 B, absent vs HEAD)
  - `TMPIMAGE101-AUDIT.md` (19331 B, absent vs HEAD)
  - `scripts/test-tmpimage101.py` (4944 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes, so polled: poll0 2026-12-12T06:16:12+0200, poll1 2026-12-12T06:16:24+0200, poll2 2026-12-12T06:16:36+0200 (all 12 candidate sizes/hashes unchanged on re-derive poll0-poll2, 216628 B total), so stable list governs. Excluded-lane files changed between polls (STATUS108 grew 43926→43943→43976 B before poll0; HANGSYNTH100 script 12877→12775 B poll0→poll1; HANGSYNTH100 audit 54829→54921 B poll1→poll2; see Exclusions), but candidate list stable. Actual list governs. No ambiguity.
- Total committed blobs 216628 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll2), not staged: `STATUS108-AUDIT.md` (43976 B), `scripts/test-status108.py` (15848 B), `RELEASE107-AUDIT.md` (26744 B), `scripts/test-release107.py` (14994 B), `acpi/HANGSYNTH100-AUDIT.md` (54921 B at poll2), `scripts/test-hangsynth100.py` (12775 B at poll2), `ASSETS127-AUDIT.md` (36431 B), `scripts/test-assets127.py` (19593 B), `TMPIMAGE130-AUDIT.md` (21382 B), `scripts/test-tmpimage130.py` (6091 B), `STOCKSESS21-AUDIT.md` (13906 B), `scripts/test-stocksess21.py` (10862 B). All excluded lane tokens (`STATUS108`, `RELEASE107`, `HANGSYNTH100`, `ASSETS127`, `TMPIMAGE130`, `STOCKSESS21`) token-checked in tree/diff as scoped. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (18361 B, modified tracked), `scripts/test-assertscan.py` (19798 B), `ASSERTSCANFIX-AUDIT.md` (5083 B), HOLDs `scripts/fd-build-windows9.sh` (13411 B), `scripts/test-winpe-image.py` (13511 B) (modified tracked).
- Also excluded: `config/a71.env` (202 B), `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, staged blobs == disk at stable freeze, 216628 B).
- Commit: `7239865004e928306c729bdf495ce47e1eb37e12`
  - Subject: `work: push199 record, status106, release100, health126, assets113, tmpimage101`
  - Parent: `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2`
  - Diff: exactly 12 files, 216628 B, 2847 insertions, 0 deletions.
- Push: no-force, `96d31c0..7239865 HEAD -> main`. `git ls-remote origin HEAD` == `7239865004e928306c729bdf495ce47e1eb37e12` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push200.py` (10284 B, stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 216628 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push200.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push200-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push200-run1.log`.
- Scratch `tmp/phase-push200/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push200-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH200-AUDIT.md` (this file)
- `scripts/test-push200.py`
- `logs/phase-push200-probe.log`, `logs/phase-push200-step0.log`, `logs/phase-push200-seed.log`, `logs/phase-push200-run1.log`, `logs/phase-push200-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
