# PUSH231 — commit+push since PUSH230

## STEP0
- HEAD (expected, actual): `fb043f043a1b461c2142c02deaaffe4ab57be320` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH230-AUDIT.md` (4405 B, absent vs HEAD)
  - `scripts/test-push230.py` (10628 B, absent vs HEAD)
  - `STATUS137-AUDIT.md` (49684 B, absent vs HEAD)
  - `scripts/test-status137.py` (15252 B, absent vs HEAD)
  - `RELEASE131-AUDIT.md` (30343 B, absent vs HEAD)
  - `scripts/test-release131.py` (15919 B, absent vs HEAD)
  - `HEALTH157-AUDIT.md` (17738 B, absent vs HEAD)
  - `scripts/test-health157.py` (4098 B, absent vs HEAD)
  - `ASSETS144-AUDIT.md` (37523 B, absent vs HEAD)
  - `scripts/test-assets144.py` (31598 B, absent vs HEAD)
  - `TMPIMAGE132-AUDIT.md` (21852 B, absent vs HEAD)
  - `scripts/test-tmpimage132.py` (6255 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes (initial probe `ASSETS170`/`STATUS139` absent from early root/script glob; poll0 2026-12-12T07:35:23+02:00 `STATUS139`, `RELEASE147`, `ASSETS170`, `TMPIMAGE177` audit+script present (8 files); poll1 2026-12-12T07:35:35+02:00 same present list; poll2 2026-12-12T07:35:47+02:00 same present list), so freeze poll2 2026-12-12T07:35:47+02:00 governs (all 12 candidate sizes/hashes unchanged across initial probe + all polls poll0-poll2, 245295 B total). Actual list governs. No ambiguity.
- Total committed blobs 245295 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll2 2026-12-12T07:35:47+02:00), not staged: `STATUS139-AUDIT.md`, `scripts/test-status139.py`, `RELEASE147-AUDIT.md`, `scripts/test-release147.py`, `ASSETS170-AUDIT.md`, `scripts/test-assets170.py`, `TMPIMAGE177-AUDIT.md`, `scripts/test-tmpimage177.py` (8 files). Present lane tokens tree-scoped (`STATUS139`, `RELEASE147`, `ASSETS170`, `TMPIMAGE177`). `HANGSYNTH128`, `PITGATE27` lanes absent at freeze (diff-scoped only). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 245295 B).
- Commit: `0c07af97866a1133a8acaa23a5c8ae37c56579ac`
  - Subject: `work: push230 record, status137, release131, health157, assets144, tmpimage132`
  - Parent: `fb043f043a1b461c2142c02deaaffe4ab57be320`
  - Diff: exactly 12 files, 245295 B, 2755 insertions, 0 deletions.
- Push: no-force, `fb043f0..0c07af9 main`. `git ls-remote origin HEAD` == `0c07af97866a1133a8acaa23a5c8ae37c56579ac` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push231.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 245295 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push231.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push231-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push231-run1.log`.
- Scratch `tmp/phase-push231/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push231-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH231-AUDIT.md` (this file)
- `scripts/test-push231.py`
- `logs/phase-push231-seed.log`, `logs/phase-push231-run1.log`, `logs/phase-push231-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
