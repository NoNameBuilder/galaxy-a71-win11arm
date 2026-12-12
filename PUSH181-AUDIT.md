# PUSH181 — commit+push since PUSH180

## STEP0
- HEAD (expected, actual): `8f7c5182865b59b64c8642c014e6b6817e86bc23` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH180-AUDIT.md` (3896 B, absent vs HEAD)
  - `scripts/test-push180.py` (10077 B, absent vs HEAD)
  - `STATUS87-AUDIT.md` (52461 B, absent vs HEAD)
  - `scripts/test-status87.py` (17648 B, absent vs HEAD)
  - `RELEASE81-AUDIT.md` (28360 B, absent vs HEAD)
  - `scripts/test-release81.py` (15420 B, absent vs HEAD)
  - `HEALTH107-AUDIT.md` (18405 B, absent vs HEAD)
  - `scripts/test-health107.py` (3174 B, absent vs HEAD)
  - `ASSETS94-AUDIT.md` (16253 B, absent vs HEAD)
  - `scripts/test-assets94.py` (10345 B, absent vs HEAD)
  - `TMPIMAGE82-AUDIT.md` (19737 B, absent vs HEAD)
  - `scripts/test-tmpimage82.py` (4704 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen: `scripts/test-status87.py` absent on first probe, present at poll1 (12s); `STATUS87-AUDIT.md` 52229->52461 B between first probe and stable freeze; polled ≤5×12s, stable sizes/hashes unchanged (snap1==snap2), so stable list governs. Actual list governs. No ambiguity.
- Total committed blobs 200480 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze, not staged: `ASSETS100-AUDIT.md`, `scripts/test-assets100.py`, `PHONEREADY15-AUDIT.md`, `scripts/test-phoneready15.py`, `RELEASE82-AUDIT.md`, `scripts/test-release82.py`, `TMPIMAGE100-AUDIT.md`, `scripts/test-tmpimage100.py`, `acpi/HANGSYNTH78-AUDIT.md`, `scripts/test-hangsynth78.py`. Absent at STEP0 probe: `STATUS88` lane files. All excluded lane tokens (`STATUS88`, `RELEASE82`, `HANGSYNTH78`, `ASSETS100`, `TMPIMAGE100`, `PHONEREADY15`) token-checked in tree/diff as scoped. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, staged blobs == disk at stable freeze, 200480 B).
- Commit: `de3948362bd730439c2c831342b6714c22606d04`
  - Subject: `work: push180 record, status87, release81, health107, assets94, tmpimage82`
  - Parent: `8f7c5182865b59b64c8642c014e6b6817e86bc23`
  - Diff: exactly 12 files, 200480 B, 2638 insertions, 0 deletions.
- Push: no-force, `8f7c518..de39483 main -> main`. `git ls-remote origin HEAD` == `de3948362bd730439c2c831342b6714c22606d04` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push181.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 200480 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push181.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push181-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push181.log`.
- Scratch `tmp/phase-push181/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push181-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH181-AUDIT.md` (this file)
- `scripts/test-push181.py`
- `logs/phase-push181-seed.log`, `logs/phase-push181.log`, `logs/phase-push181-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
