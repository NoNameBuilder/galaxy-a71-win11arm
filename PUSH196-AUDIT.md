# PUSH196 — commit+push since PUSH195

## STEP0
- HEAD (expected, actual): `2833b38d51106d1894d5cb548f5fa50b9e0f9c24` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH195-AUDIT.md` (4271 B, absent vs HEAD)
  - `scripts/test-push195.py` (10274 B, absent vs HEAD)
  - `STATUS102-AUDIT.md` (46064 B, absent vs HEAD)
  - `scripts/test-status102.py` (16676 B, absent vs HEAD)
  - `RELEASE96-AUDIT.md` (28462 B, absent vs HEAD)
  - `scripts/test-release96.py` (15573 B, absent vs HEAD)
  - `HEALTH122-AUDIT.md` (16358 B, absent vs HEAD)
  - `scripts/test-health122.py` (3063 B, absent vs HEAD)
  - `ASSETS109-AUDIT.md` (20802 B, absent vs HEAD)
  - `scripts/test-assets109.py` (12581 B, absent vs HEAD)
  - `TMPIMAGE97-AUDIT.md` (19356 B, absent vs HEAD)
  - `scripts/test-tmpimage97.py` (5003 B, absent vs HEAD)
- Candidates checked: 12 expected. No transient probe seen: polled 2×12s (poll0 2026-12-12T06:06:37+02:00 through poll1 2026-12-12T06:06:49+02:00, all 12 candidate sizes/hashes unchanged on re-derive poll0-poll1, 198483 B total), so stable list governs. Actual list governs. No ambiguity.
- Total committed blobs 198483 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll1), not staged: `STATUS105-AUDIT.md` (49557 B), `acpi/HANGSYNTH96-AUDIT.md` (38270 B), `scripts/test-hangsynth96.py` (9210 B), `ASSETS121-AUDIT.md` (35177 B), `scripts/test-assets121.py` (22988 B), `TMPIMAGE124-AUDIT.md` (19844 B), `scripts/test-tmpimage124.py` (5112 B), `STOCKREADY19-AUDIT.md` (9759 B), `scripts/test-stockready19.py` (9523 B). `scripts/test-status105.py` and RELEASE103 pair absent on disk at freeze. All excluded lane tokens (`STATUS105`, `RELEASE103`, `HANGSYNTH96`, `ASSETS121`, `TMPIMAGE124`, `STOCKREADY19`) token-checked in tree/diff as scoped. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (18361 B, modified tracked), `scripts/test-assertscan.py` (19798 B), `ASSERTSCANFIX-AUDIT.md` (5083 B), HOLDs `scripts/fd-build-windows9.sh` (13411 B), `scripts/test-winpe-image.py` (13511 B) (modified tracked).
- Also excluded: `config/a71.env` (202 B), `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, staged blobs == disk at stable freeze, 198483 B).
- Commit: `329b31ec857478b29510eb0e336f76d547dc5f0b`
  - Subject: `work: push195 record, status102, release96, health122, assets109, tmpimage97`
  - Parent: `2833b38d51106d1894d5cb548f5fa50b9e0f9c24`
  - Diff: exactly 12 files, 198483 B, 2671 insertions, 0 deletions.
- Push: no-force, `2833b38..329b31e main -> main`. `git ls-remote origin HEAD` == `329b31ec857478b29510eb0e336f76d547dc5f0b` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push196.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 198483 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push196.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push196-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push196-run1.log`.
- Scratch `tmp/phase-push196/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push196-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH196-AUDIT.md` (this file)
- `scripts/test-push196.py`
- `logs/phase-push196-probe.log`, `logs/phase-push196-seed.log`, `logs/phase-push196-run1.log`, `logs/phase-push196-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
